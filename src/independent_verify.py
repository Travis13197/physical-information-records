"""Independent mathematical checks for the Word v2 review. No project imports or writes.
Usage: python independent_verify.py (numpy, scipy). All probability reductions use stipulated laws.
"""
from fractions import Fraction as Q
from itertools import product
from math import comb, log, log2, sqrt
from functools import cache
import platform

import numpy as np
import scipy
from scipy.optimize import linprog, brentq
from scipy.sparse import coo_matrix


def close(x, y, eps=2e-8):
    err = float(np.max(np.abs(np.asarray(x) - np.asarray(y))))
    assert err <= eps, (err, x, y)
    return err


def entropy(x):
    return -sum(p*log2(p) for p in [x, 1-x] if p > 0)


def signs(n):
    return np.array(list(product((-1, 1), repeat=n)))


def targets(v):
    return (1 + signs(len(v))*np.asarray(v)) / 2


def one_bit_maps(N):
    return np.array([(0, *tail) for tail in product((0, 1), repeat=N-1)], dtype=int)


class Rows:
    def __init__(self, n):
        self.n = n
        self.i, self.j, self.v, self.b = [], [], [], []

    def add(self, terms, rhs):
        k = len(self.b)
        for j, v in terms:
            if v:
                self.i.append(k)
                self.j.append(j)
                self.v.append(v)
        self.b.append(rhs)

    def matrix(self):
        return coo_matrix((self.v, (self.i, self.j)), shape=(len(self.b), self.n)).tocsr()


def lp(obj, eq, ub):
    return linprog(obj, A_eq=eq.matrix(), b_eq=eq.b, A_ub=ub.matrix(), b_ub=ub.b,
                   method='highs', options={'primal_feasibility_tolerance':1e-9,
                                             'dual_feasibility_tolerance':1e-9})


def discrete_lp(q, eta, *, separate=False, grid=(0.,1.), delta=None):
    # Common writer, independent per-query lotteries over readout pairs. Enforce all input cells.
    # With separate heads the search over all hard sampling rules is exact; score a separate posterior.
    N, n = q.shape
    allowed = np.broadcast_to(eta, (n,))
    reliability = None if delta is None else np.broadcast_to(delta, (n,))
    fs, pairs = one_bit_maps(N), np.array(list(product(grid, repeat=2)))
    nf, nd = len(fs), len(pairs)
    ids = np.arange(nf, nf+nf*n*nd).reshape(nf,n,nd)
    t = nf+nf*n*nd
    eq, ub = Rows(t+1), Rows(t+1)
    eq.add(enumerate(np.ones(nf)),1)
    # Each column gives one readout pair d0,d1 for a particular writer and query.
    display = pairs.T[fs,:]  # f, input, decoder
    for j in range(n):
        for f in range(nf):
            eq.add([(f,-1), *zip(ids[f,j],np.ones(nd))],0)
        for u in range(N):
            columns = ids[:,j,:].ravel()
            means = display[:,u,:].ravel()
            ub.add(zip(columns,means),q[u,j]+allowed[j])
            ub.add(zip(columns,-means),-q[u,j]+allowed[j])
        if separate:
            costs=[]
            for f, mapping in enumerate(fs):
                err = sum(np.sum((q[mapping==k,j]-np.mean(q[mapping==k,j]))**2)
                          for k in np.unique(mapping))/N
                costs.append((f,err))
        else:
            costs = list(zip(ids[:,j,:].ravel(),np.mean((display-q[None,:,j,None])**2,axis=1).ravel()))
        ub.add([*costs, (t,-1)],0)
        if reliability is not None:
            for d in grid:
                mass = np.mean(display==d,axis=1)
                moment = np.mean((display==d)*(q[None,:,j,None]-d),axis=1)
                for orientation in (-1,1):
                    ub.add(zip(ids[:,j,:].ravel(),(orientation*moment-reliability[j]*mass).ravel()),0)
    obj=np.zeros(t+1)
    obj[t]=1
    return lp(obj,eq,ub)


def continuous_dial_bounds(q, eta, eps=2e-7):
    # A lower LP uses supporting tangents to the perspective of d^2. The same solution,
    # rescored with the actual square, supplies a continuously valued feasible upper bound.
    N,n=q.shape
    fs=one_bit_maps(N)
    nf=len(fs)
    z=np.arange(nf,nf+2*nf*n).reshape(nf,2,n)
    w=z+2*nf*n
    t=nf+4*nf*n
    eq,ub=Rows(t+1),Rows(t+1)
    eq.add(enumerate(np.ones(nf)),1)
    for j in range(n):
        for u in range(N):
            indices=z[np.arange(nf),fs[:,u],j]
            ub.add(zip(indices,np.ones(nf)),q[u,j]+eta)
            ub.add(zip(indices,-np.ones(nf)),-q[u,j]+eta)
        terms=[(t,-1)]
        for f, mapping in enumerate(fs):
            terms.append((f,float(np.mean(q[:,j]**2))))
            for k in (0,1):
                inside=mapping==k
                ub.add([(z[f,k,j],1),(f,-1)],0)
                ub.add([(w[f,k,j],1),(f,-1)],0)
                if inside.any():
                    terms.extend([(w[f,k,j],np.mean(inside)),(z[f,k,j],-2*np.mean(q[:,j]*inside))])
                    for d in np.linspace(0,1,9):
                        ub.add([(z[f,k,j],2*d),(f,-d*d),(w[f,k,j],-1)],0)
        ub.add(terms,0)
    obj=np.zeros(t+1)
    obj[t]=1
    for iteration in range(1,41):
        res=lp(obj,eq,ub)
        if res.status==2:
            return None
        assert res.success, res.message
        lam=res.x[:nf]
        report=np.divide(res.x[z],lam[:,None,None],out=np.zeros(z.shape),where=lam[:,None,None]>1e-12)
        draws=report[np.arange(nf)[:,None],fs,:]
        assert np.max(np.abs(np.einsum('f,fuj->uj',lam,draws)-q)) <= eta+2e-8
        upper=np.max(np.einsum('f,fuj->j',lam,(draws-q)**2)/N)
        if upper-res.fun <= eps:
            return res.fun,upper,iteration
        for f,k,j in np.argwhere(lam[:,None,None]*report**2-res.x[w]>1e-12):
            d=report[f,k,j]
            ub.add([(z[f,k,j],2*d),(f,-d*d),(w[f,k,j],-1)],0)
    raise AssertionError(('outer approximation gap',res.fun,upper))


def h(v,a,eta):
    x=v/2
    if a==0:
        return x*x if x<=eta else np.inf
    return x*x*(1-a)+max(0.,x*(1-a)-eta)**2/a


def classical_tests():
    half=targets([.5,.5]); skew=targets([.8,.2]); three=targets([.5]*3)
    one=np.array([[0.],[.25],[1.]])
    split_cases=[('skew forecast',skew,1,4/425),('skew F=1',skew,0,4/125),
                 ('skew kink',skew,6/85,4/425),('half F=1',half,0,1/32),
                 ('three forecast',three,1,1/24),('three F=1',three,0,3/64),
                 ('three interior',three,1/24,3/64-1/384),('single forecast',one,1,1/96),
                 ('single F=1',one,0,1/32)]
    for name,q,e,val in split_cases:
        res=discrete_lp(q,e,separate=True)
        assert res.success
        close(res.fun,val)
        print(f'split {name}: {res.fun:.12f}')
    assert discrete_lp(targets([.7,.7]),0,separate=True).status==2
    for name,q,e,val in [('skew',skew,0,1/25),('half',half,0,1/16),
                        ('three',three,0,3/16),('single',one,0,1/16),
                        ('half midpoint',half,1/16,h(.5,.5,1/16)),
                        ('half plateau',half,1/8,1/32),('half coarse',half,.18,1/32),
                        ('skew forecast',skew,1,4/425),('single forecast',one,1,1/96),
                        ('three forecast',three,1,1/24)]:
        lo,hi,steps=continuous_dial_bounds(q,e)
        assert lo-2e-8<=val<=hi+2e-8
        print(f'continuous {name}: [{lo:.12f},{hi:.12f}], {steps} LP(s)')
    assert continuous_dial_bounds(targets([.7,.7]),0) is None
    tested=0
    for e in (0,1/32,1/16,3/32,1/8,3/16):
        d=max(0,.25-2*e)
        grid=np.linspace(0,1,17)
        sol=discrete_lp(half,e,grid=grid,delta=d)
        assert sol.success
        close(sol.fun,h(.5,.5,e)); tested+=1
        if d>0:
            assert discrete_lp(half,e,grid=grid,delta=d-.001).status==2
            tested+=1
    unequal=targets([.75,.25]); grid=np.linspace(0,1,17)
    for delta, expected in [((.125,.125),0),((.124,.125),2),((.125,.124),2)]:
        out=discrete_lp(unequal,(1/16,1/32),grid=grid,delta=delta)
        assert out.status==expected
        if expected==0: close(out.fun,1/16)
        tested+=1
    # Three continuous uniform report intervals for hit-minus, miss, hit-plus. Integrate
    # their means analytically; the intervals identify the posterior event means separately.
    halfwidth=.01; centers=np.array([.1,.5,.9]); intervals=np.stack((centers-halfwidth,centers+halfwidth),axis=1)
    conditional_event=np.array([.25,.5,.75]); cell_means=np.array([[.5,.5,0],[0,.5,.5]])@intervals.mean(axis=1)
    epsilon=np.max(abs(cell_means-[.25,.75])); sup_error=np.max(abs(intervals-conditional_event[:,None]))
    close([epsilon,sup_error],[.05,.16],1e-14)
    print('finite alphabet calibration LPs',tested,'atomless counterexample eta/delta_min/actual ess sup',epsilon,.25-2*epsilon,sup_error)


@cache
def monotones(n):
    if n==0:
        return (0,1)
    small=monotones(n-1)
    return tuple(a | (b<<(1<<(n-1))) for a in small for b in small if a&b==a)


def mask_moments(mask,n,N,coords):
    k=mask.bit_count()
    if k in (0,N):
        return Q(),Q()
    b=[2*(mask&pos).bit_count()-k for pos in coords]
    return Q(2*sum(map(abs,b)),N*n), Q(sum(i*i for i in b),k*(N-k)*n)


def finite_faces():
    for n,aa,cc,bc,ba,top in [(3,Q(1,3),Q(1,2),1,2,1),
                                (4,Q(1,4),Q(3,8),1,2,Q(3,4)),
                                (5,Q(1,5),Q(3,8),19,56,15)]:
        N=1<<n
        coords=[sum(1<<i for i in range(N) if i>>(n-1-j)&1) for j in range(n)]
        maps=range(1<<(N-1)) if n<5 else monotones(n)
        values=[mask_moments(f,n,N,coords) for f in maps]
        assert max(a for c,a in values)==aa and max(c for c,a in values)==cc
        assert max(bc*c+ba*a for c,a in values)==top
        if n==3:
            # Each maximizing unsigned partition must come from a signed majority.
            s=signs(3)
            signed={sum((1<<idx) for idx,x in enumerate((s@u)>0) if x) for u in s}
            actual={f for f in range(1<<N) if mask_moments(f,n,N,coords)[0]==cc}
            assert signed==actual
            print('three-bit majority truth tables (labelled)',len(actual))
        print('exact symmetric supporting faces',n,len(maps),aa,cc,top)
    vals=[]
    N=32; coords=[sum(1<<i for i in range(N) if i>>(4-j)&1) for j in range(5)]
    for f in monotones(5):
        C,A=mask_moments(f,5,N,coords); vals.append((float(A),float(C)))
    for F in (0.,.8,.85,.88,.9,15/16,.94):
        c=max(0.,.5-2*(1-F))
        out=linprog([-a for a,c0 in vals],A_ub=[[-c0 for a,c0 in vals]],
                    b_ub=[-c],A_eq=[np.ones(len(vals))],b_eq=[1],bounds=(0,None),method='highs')
        observed=(1+out.fun)/16 if out.success else np.inf
        expected=1/20 if F<=.85+1e-12 else ((25+76*F)/1792 if F<=15/16+1e-12 else np.inf)
        if np.isfinite(expected): close(observed,expected,1e-10)
        else: assert not out.success
        print('five-bit full F frontier',F,'LP',observed if out.success else 'infeasible','formula',expected)
    for m in (3,4):
        pairs=[]
        s=signs(3)
        for seq in product(range(m),repeat=7):
            f=(0,*seq)
            if any(k>max(f[:i])+1 for i,k in enumerate(f) if i):
                continue
            A=C=Q()
            for k in set(f):
                sub=s[np.asarray(f)==k]
                sums=sub.sum(axis=0).tolist()
                A+=Q(sum(x*x for x in sums),len(sub)*8*3)
                C+=Q(sum(map(abs,sums)),8*3)
            pairs.append((A,C))
        if m==3:
            assert (max(a for a,c in pairs),max(c for a,c in pairs),max(3*a+c for a,c in pairs))==(Q(1,2),Q(7,12),2)
        else:
            assert max(a for a,c in pairs)==max(c for a,c in pairs)==Q(2,3)
        print('multimessage all unlabelled partitions',m,len(pairs))


def odd_tests():
    for n in (3,5,7,9):
        S=signs(n); N=len(S); c=Q(comb(n-1,n//2),2**(n-1))
        pub=np.arange(N)
        # For integer input u and public xor, reconstruct the actual target sign from the masked vote.
        vote=np.sign(S.sum(axis=1))
        # XOR complements the product sign for our (-1,+1) bit convention.
        hard=-vote[np.bitwise_xor.outer(pub,pub),None]*S[None,:,:]
        close(hard.mean(axis=1),float(c)*S)
        p=(1+float(c)*S)/2
        sep=(1+float(c)**2*hard)/2
        dial=(1+hard)/2
        sep_r=(c*c*(1-c*c)/4); same_r=(1-c*c)/4
        close(np.mean((sep-p[:,None,:])**2,axis=(0,1)),float(sep_r))
        close(np.mean((dial-p[:,None,:])**2,axis=(0,1)),float(same_r))
        clip=.1
        d=clip+(1-2*clip)*dial
        close(np.abs(np.mean(d,axis=1)-p),float(c)*clip)
        ce=-(p[:,None,:]*np.log2(d)+(1-p[:,None,:])*np.log2(1-d)).mean()
        expect=-((1+float(c)**2)*log2(1-clip)+(1-float(c)**2)*log2(clip))/2
        close(ce,expect)
        print('odd/all inputs & masks',n,N*N,str(c),str(sep_r),str(same_r),str(same_r/sep_r))


I=np.eye(2,dtype=complex)
X=np.array([[0,1],[1,0]],complex)
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1.,-1.])
P=np.array([X,Y,Z])


def state(r):
    return (I+np.einsum('i,ijk->jk',r,P))/2


def pure(v):
    return v[:,None]*v.conj()[None,:]


def born(effects,states):
    return np.einsum('lij,sji->sl',effects,states).real


def project(n):
    return [state(n),state(-np.asarray(n))]


def qubit_tests():
    rng=np.random.default_rng(176193)
    worst=0.; count=0
    for n in (2,3,4,6):
        s=signs(n)
        for rep in range(32):
            r=rng.normal(size=(len(s),3)); r/=np.linalg.norm(r,axis=1)[:,None]
            r*=rng.uniform(.15,1.,len(r))[:,None]
            if rep%2:
                r=.02*r+np.array([.98,0,0])
            mu=r.mean(axis=0); b=s.T@r/len(s); states=[state(row) for row in r]
            # The SLD yields the exact maximum of E posterior-sign^2 for each query.
            Qinv=np.linalg.inv(np.eye(3)-np.outer(mu,mu))
            opt=np.einsum('ij,jk,ik->i',b,Qinv,b)
            assert opt.sum()<=1+1e-12
            for j in range(n):
                axis=Qinv@b[j]; axis/=np.linalg.norm(axis)
                law=born(project(axis),states)
                den=law.mean(axis=0); num=s[:,j]@law/len(s)
                worst=max(worst,close(np.sum(num*num/den),opt[j],1e-12))
                count+=1
    for v,a in [([.8,.2],[16/17,1/17]),([.8,.2],[.8,.2]),([.5,.5],[.5,.5]),
                ([.5]*3,[1/3]*3),([.9,.4],[.81,.19])]:
        s=signs(len(v)); q=targets(v); a=np.array(a)
        r=np.zeros((len(s),3)); r[:,:len(v)]=s*np.sqrt(a)
        states=[state(x) for x in r]; split=[]; dial=[]
        for j,x in enumerate(v):
            n=np.eye(3)[j]; probs=born(project(n),states); z=np.array([1,-1])
            law=probs@(.5+x*z/(2*sqrt(a[j])))
            close(law,q[:,j])
            for dest, d in [(split,.5+x*sqrt(a[j])*z/2),(dial,.5+x*z/(2*sqrt(a[j])))]:
                dest.append(np.mean(np.sum(probs*(d-q[:,j,None])**2,axis=1)))
            close(split[-1],x*x*(1-a[j])/4)
            close(dial[-1],h(x,a[j],0))
        print('qubit direct Born',v,a.tolist(),'split/dial worst',max(split),max(dial))
    # Sharp square readout compared to attenuated sampling; four-axis construction.
    sharp=(1+1/sqrt(2))/2
    print('square raw F vs reported F, sign attenuation, independent flip rate',1-abs(sharp-.75),1/sqrt(2),(1-1/sqrt(2))/2)
    S=signs(4); axes=np.eye(3)[[0,0,1,2]]
    r=S@axes; r/=np.linalg.norm(r,axis=1)[:,None]
    corr=(S*(r@axes.T)).mean(axis=0)
    F=1-(.5-corr.mean())/2; risk=(1-np.mean(corr*corr))/16
    close(F,.75+(sqrt(6)+sqrt(2))/16); close(risk,.04757277965,1e-8)
    print('four-axis achievable F/risk and outer F',F,risk,431/432)
    print('attaining SLD axes',count,'max residual',worst)


def reduce_difference(M,dims,keep):
    # Order the kept subsystem indices explicitly; supports non-consecutive subsets.
    n=len(dims); lost=[k for k in range(n) if k not in keep]
    perm=list(keep)+lost+[n+k for k in keep]+[n+k for k in lost]
    lead=int(np.prod([dims[k] for k in keep])); tail=len(M)//lead
    return np.einsum('iaja->ij',M.reshape(tuple(dims)*2).transpose(perm).reshape(lead,tail,lead,tail))


def tvd(M):
    return np.linalg.svd(M,compute_uv=False).sum()/2


def cat_ports():
    rng=np.random.default_rng(190781); worst=0.; num=0
    for p in (0.,.13,.5,.8,1.):
        for kappa in (0.,.43,1.):
            for overlaps in ((0.,.7,1.),(.2,.7,.93),(.7,.7,.7)):
                # Cat and meter are followed by three independently marked qubits.
                a=np.kron([1,0],[1,0]); d=np.kron([0,1],[0,1])
                for g in overlaps:
                    phi,theta=rng.uniform(0,2*np.pi,2)
                    a=np.kron(a,[1,0]); d=np.kron(d,[g*np.exp(1j*phi),sqrt(1-g*g)*np.exp(1j*theta)])
                phase=rng.uniform(0,2*np.pi)
                cross=np.outer(a,d.conj())*np.exp(-1j*phase)
                D=kappa*sqrt(p*(1-p))*(cross+cross.conj().T)
                worst=max(worst,close(tvd(reduce_difference(D,[2]*5,[1])),0,1e-12))
                for bits in product((0,1),repeat=3):
                    keep=[0,1]+[2+i for i,b in enumerate(bits) if b]
                    exact=kappa*sqrt(p*(1-p))*np.prod([g for g,b in zip(overlaps,bits) if not b])
                    worst=max(worst,close(tvd(reduce_difference(D,[2]*5,keep)),exact,1e-12)); num+=1
    # Jointly orthogonal entangled marker states have identical single-marker marginals.
    a=np.array([1,0,0,1])/sqrt(2); d=np.array([1,0,0,-1])/sqrt(2)
    close(np.vdot(a,d),0); close(reduce_difference(pure(a)-pure(d),[2,2],[0]),0)
    # Same meter, opposite cat-meter agreement.
    good=np.diag([.5,0,0,.5]); bad=np.diag([0,.5,.5,0])
    close(reduce_difference(good-bad,[2,2],[1]),0); close(np.trace(good@good)*2,1)
    close(np.trace(bad@good),0)
    print('cat partial traces',num,'plus meter',45,'max error',worst)


def label_scores(conditional):
    # conditional[label,outcome] includes any publicly available tag. Direct Bayes decisions.
    p=np.asarray(conditional); close(p.sum(axis=1),[1,1],1e-12)
    m=p.mean(axis=0); good=m>1e-15; post=p[0,good]/(2*m[good]); m=m[good]
    bias=2*(m*np.maximum(post,1-post)).sum()-1
    gain=.25-np.sum(m*post*(1-post))
    info=1-sum(w*entropy(float(k)) for w,k in zip(m,post))
    return np.array([bias,gain,info])


def game(effects,g,tag='reveal',gamma=1.):
    branch=born(effects,[state([0,0,gamma]),state([0,0,-gamma])])
    history=[born(effects,[state([s*g*gamma,0,0]),I/2]) for s in (-1,1)]
    h={'reveal':np.hstack(history)/2,'hidden':np.mean(history,axis=0),'fixed':history[1]}[tag]
    return label_scores(branch),label_scores(h)


def frame_povm(rng,k):
    # Rank-one non-symmetric frames from Haar isometries, followed by a random coarse graining.
    V=np.linalg.qr(rng.normal(size=(k+2,2))+1j*rng.normal(size=(k+2,2)))[0]
    E=[np.outer(v.conj(),v) for v in V]
    E[0]=E[0]+E[-1]; E[1]=E[1]+E[-2]
    return E[:-2]


def cat_game():
    rng=np.random.default_rng(38191); nframe=narc=nlot=0; worst=0.
    for g in (0.,.03125,.28,.5,.85,1.):
        for rep in range(48):
            E=frame_povm(rng,2+rep%8)
            z,hist=game(E,g); z0,h0=game(E,g,tag='hidden')
            close(h0,0,1e-12)
            if g:
                unit=g*g/(4*(4-g*g))
                assert z[0]**2+(2*hist[0]/g)**2<=1+1e-11
                assert 4*z[1]+hist[1]/unit<=1+1e-11
            nframe+=1
        for theta in np.linspace(0,np.pi/2,45):
            E=project([np.sin(theta),0,np.cos(theta)])
            z,hist=game(E,g)
            worst=max(worst,close([z[0],hist[0]],[np.cos(theta),g*np.sin(theta)/2],1e-12)); narc+=1
        for t in np.linspace(0,1,25):
            E=[t*ef for ef in project([0,0,1])]+[(1-t)*ef for ef in project([1,0,0])]
            z,hist=game(E,g)
            worst=max(worst,close([z[1],hist[1]],[t/4,(1-t)*g*g/(4*(4-g*g))],1e-12)); nlot+=1
        if g:
            crit_hard=sqrt(1+g*g/4)/(1+g/2)
            crit_bp=sqrt(2/(2+sqrt(4-g*g)))
            crit_bm=sqrt(4/(2+g*g+sqrt(4+g**4)))
            for gamma in set([1/sqrt(2),crit_hard,crit_bp,crit_bm,.69,.77,.89,1.]):
                z=game(project([0,0,1]),g,gamma=gamma)[0]
                hist=game(project([1,0,0]),g,gamma=gamma)[1]
                hardpair=z[0]**2+(2*hist[0]/g)**2-1
                hardmean=(z[0]+hist[0]-sqrt(1+g*g/4))/4
                bpair=4*z[1]+hist[1]/unit-1
                bmean=(z[1]+hist[1])/2-1/8
                for gap,bound in zip((hardpair,hardmean,bpair,bmean),(1/sqrt(2),crit_hard,crit_bp,crit_bm)):
                    assert (gamma-bound)*gap>=-1e-13
                    if abs(gamma-bound)<1e-12: close(gap,0,5e-12)
            if g in (.5,1.): print('noise g,hard pair/mean,Brier pair/raw mean',g,1/sqrt(2),crit_hard,crit_bp,crit_bm)
    g=.5; hist=game(project([1,0,0]),g)[1]; close(hist[1],1/60)
    print('g=.5 early late H bias/Brier/log',.5+sqrt(1+g*g/4)/4,.75+g/8,hist.tolist())
    zt,ht=game(project([1/sqrt(2),0,1/sqrt(2)]),1)
    zl,hl=game([ef/2 for axis in ([1,0,0],[0,0,1]) for ef in project(axis)],1)
    close([zt[1],ht[1],zl[1],hl[1],hl[1]-ht[1]],[1/8,1/28,1/8,1/24,1/168])
    print('g=1 tilt/lottery hard biases',zt[0],ht[0],zl[0],hl[0])
    trine=[(2/3)*state(axis) for axis in ([-1,0,0],[.5,0,sqrt(3)/2],[.5,0,-sqrt(3)/2])]
    z,hs=game(trine,1,tag='reveal'); _,hp=game(trine,1,tag='fixed'); _,hh=game(trine,1,tag='hidden')
    close([4*z[1]+12*hs[1],4*z[1]+12*hp[1],hh[1]],[29/30,11/10,0])
    print('phase control trine normalized Brier sum, tagged / fixed-positive / hidden history gain',29/30,11/10,hh[1])
    print('cat game frames/arcs/lotteries',nframe,narc,nlot,'max equality error',worst)


def route_tests():
    zero=np.array([1,0]); one=np.array([0,1]); blank=np.kron(zero,zero)
    for g in (0.,.2,.5,.9,1.):
        rplus=np.array([g,sqrt(1-g*g)])
        rminus=np.array([g,-sqrt(1-g*g)])
        wrong=np.kron(rminus,rplus)
        local=0.5+(1-g*g)/4
        cases=[(np.kron(rplus,zero),np.kron(zero,rplus)),(blank,wrong),
               (np.kron(rplus,rminus),blank)]
        contrasts=[]
        for test,case in enumerate(cases):
            prob=[]
            for tag in (-1,1):
                vectors=[(np.kron(zero,blank)+tag*np.kron(one,mark))/sqrt(2) for mark in case]
                joint=[pure(vector) for vector in vectors]
                reduced=[reduce_difference(rho,[2,2,2],[0]) for rho in joint]
                prob.append(born(project([1,0,0]),reduced))
                if test==1:
                    overlap=abs(np.vdot(*vectors))
                    close(overlap,(1+g*g)/2)
                    full=0.5+sqrt(1-overlap**2)/2
                    close(full,0.5+tvd(joint[0]-joint[1])/2)
            contrasts.append(prob[1][:,0]-prob[0][:,0])
            if test==1:
                bayes=0.5+label_scores(np.hstack(prob)/2)[0]/2
                close(local,bayes)
                close(label_scores(np.mean(prob,axis=0)),0,1e-12)
        close(contrasts,[[g,g],[1,g*g],[g*g,1]])
        # Without revealing the phase tag, mark access still distinguishes the routes.
        a0=np.kron(zero,blank); a1=np.kron(one,blank)
        b1=np.kron(one,wrong)
        rhoA=(pure(a0)+pure(a1))/2
        rhoB=(pure(a0)+pure(b1))/2
        hidden=0.5+tvd(rhoA-rhoB)/2
        close(hidden,0.5+sqrt(1-g**4)/4)
        if g==.5:
            close(local,11/16)
            print('undo R at g=.5, X-only / all-register Helstrom with tag / all-register Helstrom without tag',
                  local,full,hidden)


def block_and_heat():
    d=brentq(lambda d:entropy(d)-.5,1e-15,.5,xtol=1e-15)
    c=1-2*d
    print('block r=.5,v=.5: d,c,split F=1,common F=1,common plateau eta',d,c,.25*d*(1-d),h(.5,c*c,0),.25*(1-c*c))
    s=signs(7); bits=(s+1)//2
    parity=np.array([np.bitwise_xor.reduce(np.flatnonzero(row)+1,initial=0) for row in bits])
    words=bits[parity==0]
    errors=(bits[:,None,:]!=words[None,:,:]).sum(axis=2)
    assert len(words)==16 and np.all((errors==errors.min(axis=1,keepdims=True)).sum(axis=1)==1)
    estimate=2*words[np.argmin(errors,axis=1)]-1; close((estimate!=s).mean(axis=0),1/8)
    # Independent XOR masks symmetrise every complete 7-bit input; no product-output assumption.
    idx=np.arange(128); pred=-estimate[np.bitwise_xor.outer(idx,idx)]*s[None,:,:]
    close(pred.mean(axis=1),.75*s)
    p=(1+.5*s)/2
    for eta in (0.,.025,.08,.15):
        disp=.5+max(.25*.75,(.25-eta)/.75)*pred
        assert np.max(np.abs(disp.mean(axis=1)-p))<=eta+1e-12
        close(np.mean((disp-p[:,None,:])**2,axis=(0,1)),h(.5,.75**2,eta))
    split_d=.5+.25*.75*pred
    split_exact=np.mean((split_d-p[:,None,:])**2)
    same_exact=np.mean((.5+pred/3-p[:,None,:])**2)
    close([split_exact,same_exact],[7/256,7/144],1e-12)
    print('Hamming(7,4) all 16384 input/masks e=1/8, split/common at eta=0',split_exact,same_exact)
    S=signs(2); peak=log(3)/2
    Pth=np.exp(peak*S[:,0]*S[:,1]); Pth/=Pth.sum()
    mi=np.sum(Pth*np.log2(Pth/.25))
    # Explicit coordinate lottery, event entropy with vs without source.
    P=np.zeros((2,2,2,2,2))   # input1,input2,selected coordinate,message,event
    for u1,u2,select in product((0,1),repeat=3):
        p=.25+.5*u1
        P[u1,u2,select,(u1,u2)[select],:]=np.array([1-p,p])/8
    red=P.sum(axis=(0,1))
    ent_side=-sum(p*log2(p/line.sum()) for side in red for line in side for p in line if p)
    ent_full=-sum(p*log2(p/line.sum()) for line in P.reshape(-1,2) for p in line if p)
    work=log(2)*(ent_side-ent_full)
    mismatch=.625*log(.625/.9)+.375*log(.375/.1)
    close([mi/2,work],[.09436093777043358,.0654060179706],2e-12)
    print('heat MI bits/log-excess bits/work in kBT/mismatch kBT',mi,ent_side-ent_full,work,mismatch)


if __name__=='__main__':
    print('Python',platform.python_version(),'numpy',np.__version__,'scipy',scipy.__version__,flush=True)
    classical_tests()
    finite_faces()
    odd_tests()
    qubit_tests()
    cat_ports()
    cat_game()
    route_tests()
    block_and_heat()
    print('All checks passed.')
