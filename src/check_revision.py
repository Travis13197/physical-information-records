"""Independent finite checks of the additions in this revision. Uses Python 3, NumPy and SciPy."""
from itertools import product
from math import log, log2, sqrt, isclose
from collections import defaultdict
from fractions import Fraction
import numpy as np
from scipy.optimize import linprog


def entropy(probabilities):
    return -sum(p*log2(p) for p in probabilities if p)


def conditional_entropy(joint, outcome, side):
    counts = defaultdict(lambda: [0., 0.])
    for trial, probability in joint.items():
        counts[tuple(trial[i] for i in side)][trial[outcome]] += probability
    return sum(sum(row)*entropy([p/sum(row) for p in row]) for row in counts.values())


def entropy_and_risk():
    joint = {}
    # Fixed query 0. Each key contains U0,U1,selected coordinate,message,B,Y.
    for u0,u1,k,b,y in product((0,1), repeat=5):
        m = (u0,u1)[k]
        q = .25 + u0/2
        d = m if k == 0 else .5
        joint[u0,u1,k,m,b,y] = (q if b else 1-q)*(d if y else 1-d)/8
    assert isclose(sum(joint.values()),1.)
    hz_b = conditional_entropy(joint,4,(2,3))
    hu_b = conditional_entropy(joint,4,(0,1))
    hz_y = conditional_entropy(joint,5,(2,3))
    hu_y = conditional_entropy(joint,5,(0,1))
    assert isclose(hu_y,hu_b) and isclose(hz_y,.5)
    assert isclose(hz_b-hz_y,(hz_b-hu_b)+(hu_y-hz_y))
    print(f'H(B|Z), H(B|U)=H(Y|U), H(Y|Z) = {hz_b:.9f}, {hu_b:.9f}, {hz_y:.9f} bit')
    print(f'additional U, external bit: {(hz_b-hu_b)*log(2):.9f} kBT; change target at fixed Z: {(hz_b-hz_y)*log(2):.9f} kBT')
    for a in [Fraction(16,17),Fraction(4,5)]:
        w = (Fraction(4,25),Fraction(1,100))
        risks = [Fraction(1,4)-v*share for v,share in zip(w,(a,1-a))]
        print(f'first share {a}, worst absolute risk {max(risks)} = {float(max(risks)):.9f}')


def restricted_displays():
    words = list(product((0,1), repeat=2))
    for eps in [0.,.05,.1,.15,.25,.5]:
        # Vertex policies suffice for linear constraints on the two report means.
        columns = set()
        for tail in product((0,1), repeat=3):
            writer = (0,*tail)
            for end in product((eps,1-eps),repeat=4):
                columns.add(tuple(end[2*j+writer[i]] for i in range(4) for j in range(2)))
        matrix = np.asarray(list(columns)).T
        targets = np.array([.25+.5*u[j] for u in words for j in range(2)])
        n = matrix.shape[1]
        upper = np.column_stack((np.vstack((matrix,-matrix)), -np.ones(16)))
        sol = linprog([0]*n+[1], A_ub=upper, b_ub=np.r_[targets,-targets], A_eq=[([1]*n+[0])],b_eq=[1],bounds=(0,None),method='highs')
        assert sol.success and abs(sol.fun-eps/2)<1e-9
        print(f'classical clipped to [{eps:g}, {1-eps:g}]: minimum cell error {sol.fun:g}')
    for bits in words:
        for j in range(2):
            delta = (2*bits[j]-1)/sqrt(2)
            mean = sum((1+z*delta)/2*(.5+z/(2*sqrt(2))) for z in (-1,1))
            assert abs(mean-(.25+.5*bits[j]))<1e-12
    assert (1-1/sqrt(2))/2>.1
    angles = np.linspace(0,np.pi/2,1001)
    assert np.isclose(np.max(np.cos(angles)+np.sin(angles)),sqrt(2))
    print('Square-code cell means match all eight targets at clipping 0.1. The early weighted witness peaks at sqrt(2).')


if __name__ == '__main__':
    entropy_and_risk()
    restricted_displays()
