"""Recompute the physical-interface results from the model definitions.

This check constructs its own density matrices and finite joint laws. It does
not import the manuscript calculation, plotting or prior audit programs.
"""
from collections import defaultdict
from fractions import Fraction
from itertools import product
from math import log, log2, pi, sqrt

import numpy as np

IDENTITY = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Z = np.diag([1, -1]).astype(complex)
ZERO, ONE = IDENTITY[:, 0], IDENTITY[:, 1]


def density(state):
    return np.outer(state, state.conj())


def tensor(*states):
    vector = np.array([1], dtype=complex)
    for state in states:
        vector = np.kron(vector, state)
    return vector


def reduced(state, keep):
    count = state.shape[0].bit_length() - 1
    keep = tuple(keep)
    drop = tuple(i for i in range(count) if i not in keep)
    permutation = keep + drop + tuple(i + count for i in keep + drop)
    a, b = 2**len(keep), 2**len(drop)
    reshaped = state.reshape((2,) * (2 * count)).transpose(permutation).reshape(a, b, a, b)
    return np.trace(reshaped, axis1=1, axis2=3)


def trace_distance(a, b):
    return np.abs(np.linalg.eigvalsh(a - b)).sum() / 2


def coherent_pair(a, d, phase):
    state = (a + np.exp(1j * phase) * d) / sqrt(2)
    mixture = (density(a) + density(d)) / 2
    return density(state), mixture


def phase_operator(a, d, phase):
    upper = np.exp(-1j * phase) * np.outer(a, d.conj())
    return upper + upper.conj().T


def check_recovery():
    for phase, overlap in product((-.8, .23, 1.7), (0., .32, .71, 1.)):
        a = tensor(ZERO, ZERO, ZERO)
        mark = np.exp(.47j) * overlap * ZERO + sqrt(1-overlap**2) * ONE
        d = tensor(ONE, ONE, mark)
        plus, mixed = coherent_pair(a, d, phase)
        matched = phase_operator(a, d, phase)
        distances = [trace_distance(reduced(plus, keep), reduced(mixed, keep))
                     for keep in ((1,), (0,1), (0,1,2))]
        assert np.allclose(distances, (0,overlap/2,.5))
        assert np.allclose([np.trace(matched @ state) for state in (plus, mixed)], (1,0))
        minus, _ = coherent_pair(a, d, phase + pi)
        assert np.isclose(trace_distance(plus, minus), 1)

    bell_plus = (tensor(ZERO,ZERO)+tensor(ONE,ONE))/sqrt(2)
    bell_minus = (tensor(ZERO,ZERO)-tensor(ONE,ONE))/sqrt(2)
    a, d = tensor(ZERO,ZERO,bell_plus), tensor(ONE,ONE,bell_minus)
    for phase in (-1.2,.41,1.8,2.5):
        plus, mixed = coherent_pair(a,d,phase)
        assert np.isclose(trace_distance(reduced(plus,(0,1)), reduced(mixed,(0,1))), 0)
        for mark in (2,3):
            assert np.allclose(reduced(density(a),(mark,)), reduced(density(d),(mark,)))
            recovered = reduced(plus,(0,1,mark))
            reference = reduced(mixed,(0,1,mark))
            observer = np.kron(phase_operator(tensor(ZERO,ZERO),tensor(ONE,ONE),phase), Z)
            assert np.isclose(trace_distance(recovered, reference), .5)
            assert np.allclose([np.trace(observer @ s) for s in (recovered,reference)], (1,0))
    print('Complex phases, three physical ports and either single Bell marker verified.')


def projective(axis):
    return [(IDENTITY + s*axis)/2 for s in (-1,1)]


def scores(states, effects):
    likelihood = np.array([[np.trace(e @ state).real for e in effects] for state in states])
    assert likelihood.min() > -1e-10 and np.allclose(likelihood.sum(axis=1),1)
    mass = likelihood.mean(axis=0)
    posterior = np.divide(likelihood[1],2*mass,out=np.zeros_like(mass),where=mass>1e-15)
    bias = abs(likelihood[1]-likelihood[0]).sum()/2
    brier = mass @ ((posterior-.5)**2)
    bits = 1 - sum(m*entropy(p) for m,p in zip(mass,posterior))
    return np.array((bias,brier,bits))


def entropy(p):
    return sum(-x*log2(x) for x in (p,1-p) if x>0)


def task_scores(effects, g):
    branch = scores((density(ZERO),density(ONE)),effects)
    history = np.mean([scores((IDENTITY/2,(IDENTITY+s*g*X)/2),effects)
                       for s in (-1,1)],axis=0)
    return branch, history


def check_measurement():
    rng = np.random.default_rng(514613)
    for g, _ in product((.18,.5,1.), range(32)):
        vectors = rng.normal(size=(5,2)) + 1j*rng.normal(size=(5,2))
        weights = [density(v) for v in vectors]
        val, vec = np.linalg.eigh(sum(weights))
        whiten = (vec * (1/sqrt(val[0]),1/sqrt(val[1]))) @ vec.conj().T
        effects = [whiten @ w @ whiten for w in weights]
        branch, hist = task_scores(effects,g)
        assert branch[0]**2 + (2*hist[0]/g)**2 <= 1+1e-12
        assert 4*branch[1] + 4*(4-g*g)*hist[1]/g**2 <= 1+1e-12
    g = .5
    axis = (Z + (g/2)*X)/sqrt(1+g*g/4)
    early_branch, early_hist = task_scores(projective(axis),g)
    late_branch = task_scores(projective(Z),g)[0]
    late_hist = task_scores(projective(X),g)[1]
    early,late = .5+(early_branch[0]+early_hist[0])/4, .5+(late_branch[0]+late_hist[0])/4
    assert np.allclose((early,late,late_hist[1],late_hist[2]),(.7576941016011038,.8125,1/60,.0487949406953985))
    tilt = task_scores(projective((Z+X)/sqrt(2)),1.)
    lottery = task_scores([e/2 for e in projective(X)+projective(Z)],1.)
    assert np.allclose((tilt[0][1],lottery[0][1],tilt[1][1],lottery[1][1]),(1/8,1/8,1/28,1/24))
    assert np.isclose(lottery[1][1]-tilt[1][1],1/168)
    assert np.isclose(scores((IDENTITY/2,sum((IDENTITY+s*g*X)/2 for s in (-1,1))/2),projective(X))[0],0)
    print(f'Born scoring: early {early:.10f}, late {late:.4f}; history Brier difference 1/168; 96 complex POVMs.')


def check_routes():
    g = .5
    blank = tensor(ZERO,ZERO)
    rot = np.array([[g,-sqrt(1-g*g)],[sqrt(1-g*g),g]])
    write = [np.kron(density(ZERO),np.eye(4))+np.kron(density(ONE),target)
             for target in (np.kron(rot,IDENTITY),np.kron(IDENTITY,rot))]
    inverse = write[0].conj().T
    contrasts = np.empty((2,3))
    transcript = np.empty((2,2,2))
    full_success = []
    for route, writer in enumerate(write):
        for k, undo in enumerate((np.eye(8),inverse,write[1].conj().T)):
            x_sign = []
            for i, s in enumerate((-1,1)):
                before = tensor((ZERO+s*ONE)/sqrt(2),blank)
                after = undo @ writer @ before
                principal = reduced(density(after),(0,))
                x_sign.append(np.trace(X @ principal).real)
                if k==1:
                    transcript[route,i] = [np.trace(e @ principal).real/2 for e in projective(X)]
            contrasts[route,k] = (x_sign[1]-x_sign[0])/2
    assert np.allclose(contrasts, ((.5,1,.25),(.5,.25,1)))
    for s in (-1,1):
        states = [density(inverse @ w @ tensor((ZERO+s*ONE)/sqrt(2),blank)) for w in write]
        full_success.append((1+trace_distance(*states))/2)
    limited = np.maximum(*transcript).sum()/2
    untagged = np.maximum(*transcript.sum(axis=1)).sum()/2
    assert np.allclose((limited,untagged,*full_success),(11/16,.5,.8903123748998999,.8903123748998999))
    print('Inverse-R / principal X / revealed phase:',limited,'; tag withheld:',untagged,'; full coherent port:',full_success[0])


def binary_entropy_with_side(law, outcome_index, side_indices):
    grouped = defaultdict(lambda:[Fraction(0),Fraction(0)])
    for row,w in law:
        grouped[tuple(row[i] for i in side_indices)][row[outcome_index]] += w
    return sum(float(sum(m))*entropy(float(m[1]/sum(m))) for m in grouped.values() if sum(m))


def check_work_and_referees():
    # A row records (U, K, J, M, B, Y). Noise is sampled after the two heads lock.
    trial_law=[]
    for u, k, j in product(product((0,1),repeat=2), (0,1), (0,1)):
        q = Fraction(1+2*u[j],4)
        sample_bias = Fraction(u[k]) if k==j else Fraction(1,2)
        for b, y in product((0,1),repeat=2):
            p = (q if b else 1-q) * (sample_bias if y else 1-sample_bias) / 16
            trial_law.append(((u,k,j,u[k],b,y),p))
    for u,j in product(product((0,1),repeat=2),(0,1)):
        assert sum(p for row,p in trial_law if (row[0],row[2],row[4])==(u,j,1)) == sum(p for row,p in trial_law if (row[0],row[2],row[5])==(u,j,1))
    side = (1,2,3)
    savings = [(binary_entropy_with_side(trial_law,i,side)-binary_entropy_with_side(trial_law,i,(0,)+side))*log(2) for i in (4,5)]
    assert np.allclose(savings,(.0654060179705686,0.))
    for p in (Fraction(1,4),Fraction(3,4)):
        for D in (Fraction(0),Fraction(1,2),Fraction(1)):
            independent = sum((D-b)*(D-c)*(p if b else 1-p)*(p if c else 1-p) for b,c in product((0,1),repeat=2))
            copied = sum((D-b)**2*(p if b else 1-p) for b in (0,1))
            assert independent==(D-p)**2 and copied-independent==Fraction(3,16)
    print(f'Reset work in k_B T from one joint-law enumeration: B {savings[0]:.11f}, Y {savings[1]:.1f}. Independent/copy referee control verified.')


if __name__=='__main__':
    check_recovery()
    check_measurement()
    check_routes()
    check_work_and_referees()
