"""Check the cat-box protocols in the Chinese and English manuscripts.

Run python verify_cat_information.py. Add --plot to regenerate the theoretical
diagnostic figure in outputs/diagnostics/. Dependencies: numpy and (for plotting) matplotlib.
All inputs are stipulated density matrices, not measurements on an apparatus.
"""
from argparse import ArgumentParser
from itertools import product
from math import cos, log2, pi, sin, sqrt
from pathlib import Path

import numpy as np

I = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
Z = np.diag([1., -1.]).astype(complex)
ZERO, ONE = I[:,0], I[:,1]
P0, P1 = np.diag([1.,0.]), np.diag([0.,1.])
TOL = 2e-12


def dm(vector):
    return np.outer(vector, vector.conj())


def trace_distance(left, right):
    return .5*np.abs(np.linalg.eigvalsh(left-right)).sum()


def trace_tail(state, leading):
    dim = state.shape[0]//leading
    return np.trace(state.reshape(leading,dim,leading,dim), axis1=1, axis2=3)


def entropy(p):
    return -sum(x*log2(x) for x in (p,1-p) if x>0)


def results(state, effects):
    values = np.array([np.trace(state@e).real for e in effects])
    assert np.min(values) > -TOL and abs(values.sum()-1)<TOL
    return values


def bias(ensemble, effects):
    p, q = (results(rho, effects) for rho in ensemble)
    return .5*np.abs(p-q).sum()


def random_povm(rng, count):
    mats = rng.normal(size=(count,2,2))+1j*rng.normal(size=(count,2,2))
    raw = [a.conj().T@a for a in mats]
    vals, vecs = np.linalg.eigh(sum(raw))
    norm = (vecs*vals**-.5)@vecs.conj().T
    return [norm@a@norm for a in raw]


def brier_gain(ensemble, effects):
    """Bayes Brier improvement over 1/4 for an equiprobable binary label."""
    p, q = (results(rho, effects) for rho in ensemble)
    mass = (p + q)/2
    seen = mass > 0
    posterior = p[seen]/(p[seen]+q[seen])
    return np.sum(mass[seen]*(posterior-.5)**2)


def logical_ensembles(g, tag):
    return ((P0,P1), ((I+tag*g*X)/2,I/2))


def three_access_checks():
    residual = 0.
    path = np.kron(ZERO,ZERO), np.kron(ONE,ONE)
    for g in np.linspace(0,1,101):
        env = np.array([g,sqrt(max(0.,1-g*g))])
        a, b = np.kron(path[0],ZERO), np.kron(path[1],env)
        for tag in (-1,1):
            pure = dm((a+tag*b)/sqrt(2))
            mix = (dm(a)+dm(b))/2
            # Axes are cat, meter, environment. Keep the meter alone in arm 1.
            def pointer(state):
                return np.trace(trace_tail(state,4).reshape(2,2,2,2),axis1=0,axis2=2)
            distances = [trace_distance(pointer(pure),pointer(mix)),
                         trace_distance(trace_tail(pure,4),trace_tail(mix,4)),
                         trace_distance(pure,mix)]
            residual = max(residual,max(abs(np.array(distances)-[0,g/2,.5])))
    assert residual<TOL
    print(f'101 overlaps, both phase tags, three physical interfaces: max error {residual:.3g}')


def late_question_checks():
    rng = np.random.default_rng(123375)
    residual = 0.
    random_count = 0
    boundary_count = 0
    noise_count = 0
    for g in (0.,.1,.25,.5,1/sqrt(2),.9,1.):
        z_pair, h_pair = logical_ensembles(g,1)
        _, h_flip = logical_ensembles(g,-1)
        assert np.allclose(sum(z_pair)/2,(sum(h_pair)+sum(h_flip))/4)
        # Tilted projective readouts attain the boundary; phase tags are revealed late.
        for theta in np.linspace(0,pi/2,181):
            axis = cos(theta)*Z+sin(theta)*X
            effects = ((I+axis)/2,(I-axis)/2)
            z = bias(z_pair,effects)
            h = (bias(h_pair,effects)+bias(h_flip,effects))/2
            residual = max(residual,abs(z-cos(theta)),abs(h-g*sin(theta)/2))
            boundary_count += 1
        for _ in range(120):
            effects = random_povm(rng, int(rng.integers(2,8)))
            z, h = bias(z_pair,effects), bias(h_pair,effects)
            branch_gain = brier_gain(z_pair,effects)
            history_gain = (brier_gain(h_pair,effects)+brier_gain(h_flip,effects))/2
            direct = 0.
            for effect in effects:
                weight = np.trace(effect).real/2
                ux = np.trace(effect@X).real/(2*weight)
                direct += weight*g*g*ux*ux/(4*(4-g*g*ux*ux))
            residual = max(residual,abs(history_gain-direct))
            if g:
                assert z*z+(2*h/g)**2 <= 1+TOL
                assert 4*branch_gain + history_gain/(g*g/(4*(4-g*g))) <= 1+TOL
            else:
                assert max(h, history_gain) < TOL
            random_count += 1
        # Direct Born probabilities and posterior scoring for History=coherent.
        effects = ((I+X)/2,(I-X)/2)
        like = np.array([results(rho,effects) for rho in h_pair])
        mass = like.mean(axis=0)
        posterior = .5*like[0]/mass
        success = np.sum(mass*np.maximum(posterior,1-posterior))
        gain_from_phase_readout = .25-np.sum(mass*posterior*(1-posterior))
        bits = 1-sum(w*entropy(p) for w,p in zip(mass,posterior))
        residual = max(residual,abs(success-(.5+g/4)),
                       abs(gain_from_phase_readout-g*g/(4*(4-g*g))),
                       abs(bits-(entropy(.5+g/4)-.5*(entropy(.5+g/2)+1))))
        theta = np.arctan(g/2)
        axis = cos(theta)*Z+sin(theta)*X
        effects = ((I+axis)/2,(I-axis)/2)
        early = .5+(bias(z_pair,effects)+bias(h_pair,effects))/4
        late = .5+(bias(z_pair,(P0,P1))+bias(h_pair,((I+X)/2,(I-X)/2)))/4
        residual = max(residual,abs(early-(.5+sqrt(1+g*g/4)/4)),abs(late-(.75+g/8)))
        if g>0:
            threshold = sqrt(1+g*g/4)/(1+g/2)
            for gamma in (0.,.6,1/sqrt(2),.75,threshold,.95,1.):
                def stored(pair):
                    return tuple(gamma*rho+(1-gamma)*I/2 for rho in pair)
                bz = bias(stored(z_pair),(P0,P1))
                bh = bias(stored(h_pair),((I+X)/2,(I-X)/2))
                signed_gap = .5+(bz+bh)/4-early
                # Separate task biases can leave the early region before their
                # equal-weight average exceeds the best classical transcript.
                residual = max(residual,abs(bz*bz+(2*bh/g)**2-2*gamma*gamma),
                               abs(signed_gap-(gamma-threshold)*(1+g/2)/4))
                noise_count += 1
        if g==.5:
            assert abs(threshold-sqrt(17)/5)<TOL
            print(f'g=1/2: early {early:.9f}, late {late:.9f}, history Brier gain {gain_from_phase_readout:.9f}, history bits {bits:.9f}')
            print(f'depolarising thresholds: two biases {1/sqrt(2):.9f}, equal-weight mean {threshold:.9f}')
    # Keep the chosen axis with the outcome in this publicly labelled lottery.
    g = 1.
    z_pair, h_pair = logical_ensembles(g,1)
    _, h_flip = logical_ensembles(g,-1)
    tilted = (Z+X)/sqrt(2)
    effects_tilted = ((I+tilted)/2,(I-tilted)/2)
    effects_lottery = ((I+Z)/4,(I-Z)/4,(I+X)/4,(I-X)/4)
    protocol_gains = []
    for effects in (effects_tilted, effects_lottery):
        protocol_gains.append((brier_gain(z_pair,effects),
                              (brier_gain(h_pair,effects)+brier_gain(h_flip,effects))/2))
    assert np.allclose(protocol_gains,[(1/8,1/28),(1/8,1/24)],atol=TOL)
    for probability_z in np.linspace(0,1,101):
        effects = [probability_z*(I+Z)/2, probability_z*(I-Z)/2,
                   (1-probability_z)*(I+X)/2, (1-probability_z)*(I-X)/2]
        gain_z = brier_gain(z_pair,effects)
        gain_h = (brier_gain(h_pair,effects)+brier_gain(h_flip,effects))/2
        residual = max(residual,abs(4*gain_z+12*gain_h-1))
    print('g=1: tilted and lottery branch/procedure Brier gains',protocol_gains)
    assert residual<TOL
    print(f'{boundary_count} hard-decision boundary readouts, 101 Brier boundary lotteries, '
          f'{random_count} random POVMs and {noise_count} depolarising controls: '
          f'max analytic check error {residual:.3g}')


def record_routes(g=.5):
    rot = np.array([[g,-sqrt(1-g*g)],[sqrt(1-g*g),g]])
    ident = np.eye(4)
    blank = np.zeros((4,4))
    gates = [np.block([[ident,blank],[blank,op]]) for op in (np.kron(rot,I),np.kron(I,rot))]
    ready = np.array([1.,0.,0.,0.])
    # Check equivalence as linear channels, not only at the tested phase labels.
    for i,j in product(range(2),repeat=2):
        inp = np.outer(I[:,i],I[:,j].conj())
        state = np.kron(inp,dm(ready))
        left,right = [trace_tail(u@state@u.conj().T,2) for u in gates]
        assert np.allclose(left,right,atol=TOL)
    rows=[]
    for route, write in enumerate(gates):
        row=[]
        for idx,undo in enumerate((np.eye(8),gates[0].conj().T,gates[1].conj().T)):
            phases=[]
            dephased=[]
            for tag in (-1,1):
                vec=write@np.kron((ZERO+tag*ONE)/sqrt(2),ready)
                rho=dm(vec)
                mix=rho.copy()
                mix[:4,4:]=0
                mix[4:,:4]=0
                for source, dest in ((rho,phases),(mix,dephased)):
                    out=trace_tail(undo@source@undo.conj().T,2)
                    dest.append(np.trace(out@(I+X)/2).real)
            v=phases[1]-phases[0]
            assert abs(dephased[1]-dephased[0])<TOL
            expected=g if idx==0 else 1. if idx==route+1 else g*g
            assert abs(v-expected)<TOL
            row.append(v)
        rows.append(row)
    return np.array(rows)


def plot(style='nature'):
    """Render identical model values for English, Chinese and Science figure labels."""
    zh=style=='zh'
    def label(english,chinese):
        return chinese if zh else english
    def panel(letter,english,chinese):
        return (letter.upper() if style=='science' else letter)+'   '+label(english,chinese)
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    navy, gold, dark = '#205B7D','#9C4522','#48555D'
    plt.rcParams.update({'font.family':('Microsoft YaHei' if zh else 'DejaVu Sans'),'font.size':8.5,
                         'axes.spines.top':False,'axes.spines.right':False,
                         'legend.frameon':False,'axes.labelsize':8.5})
    fig,axes=plt.subplots(1,3,figsize=(10.3,3.65),layout='constrained')
    gx=np.linspace(0,1,101)
    a,b,c=axes
    a.set_title(panel('a','Access to the box','猫箱的可读端口'),loc='left',weight='bold',fontsize=9)
    a.plot(gx, gx/2, color=navy, label=label('Cat + meter','猫与仪表'))
    a.plot(gx, np.zeros_like(gx), color=gold,ls='--', label=label('Meter','只读仪表'))
    a.plot(gx, np.full_like(gx,.5), color=dark,ls=':', label=label('All degrees','全箱'))
    a.set(xlabel=label('Environment overlap  g','环境标记重叠  g'),ylabel=label('Coherent–mixture trace distance','相干制备与混合制备的迹距离'),xlim=(-.025,1.03),ylim=(-.025,.56))
    a.legend(loc='lower center',bbox_to_anchor=(.5,-.49),ncol=2,fontsize=7)
    b.set_title(panel('b','One readout or a late choice','早读与晚选读出'),loc='left',weight='bold',fontsize=9)
    t=np.linspace(0,pi/2,181)
    b.fill_between(np.cos(t),0,np.sin(t),color='#DFEBF1')
    b.plot(np.cos(t),np.sin(t),color=navy,label=label('Early guessing bias','早读的猜测偏差'))
    b.plot([0,1],[1,0],color=dark,ls='--',label=label('Early Brier gain','早读的 Brier 增益'))
    b.scatter([1],[1],marker='D',s=28,facecolor='white',edgecolor=gold,linewidth=1.4,label=label('Late choice','晚选读出'),zorder=3)
    b.set(xlabel=label('Fraction of branch-task optimum','分支题表现 / 单题最优值'), ylabel=label('Fraction of procedure-task optimum','制备程序题表现 / 单题最优值'),
          xlim=(-.025,1.045),ylim=(-.025,1.065))
    b.legend(loc='lower center',bbox_to_anchor=(.5,-.54),fontsize=7)
    c.set_title(panel('c','Reversing a writing route','反转写入通路'),loc='left',weight='bold',fontsize=9)
    rows=record_routes(); positions=np.arange(3)
    for row,offset,colour,m,name in zip(rows,[-.045,.045],[navy,gold],['o','s'],[label('Writes to R','写入 R'),label('Writes to E','写入 E')]):
        c.scatter(positions+offset,row,s=27,marker=m,edgecolor=colour,
                  facecolor=colour if m=='o' else 'white',linewidth=1.2,label=name)
    c.set_xticks(positions,[label('None','直接读取'),label('Undo R','逆转 R'),label('Undo E','逆转 E')])
    c.set(xlabel=label('Operation chosen after writing','写入后选择的操作'),ylabel=label('Phase contrast','相位对比度'),xlim=(-.22,2.22),ylim=(-.04,1.10))
    c.legend(loc='lower center',bbox_to_anchor=(.5,-.49),fontsize=7)
    for ax in axes:
        ax.set_box_aspect(1)
        ax.tick_params(length=3)
    filename={'nature':'cat_information.png','zh':'cat_information_zh.png','science':'cat_information_science.png'}[style]
    output = Path(__file__).resolve().parents[1] / 'outputs' / 'diagnostics'
    output.mkdir(parents=True, exist_ok=True)
    fig.savefig(output / filename, dpi=350)
    plt.close(fig)


if __name__=='__main__':
    parser=ArgumentParser(description=__doc__)
    parser.add_argument('--plot', action='store_true')
    parser.add_argument('--figure-style', choices=('nature','zh','science'), default='nature')
    args=parser.parse_args()
    three_access_checks()
    late_question_checks()
    print('Route readouts:',record_routes().round(7).tolist())
    if args.plot:
        plot(args.figure_style)
