"""Independent probability/quantum checks transcribed from independent_theory.md."""
from fractions import Fraction as Q
from itertools import product
from math import log, log2, sqrt, comb
from random import Random


def h2(p):
    return -sum(x * log2(x) for x in (p, 1-p) if x)


def readout(g, effects, phase_tags=(-1, 1)):
    # Each effect is (e, x, z); the unneeded y component is set to zero.
    bias, gain = [0.0, 0.0], [0.0, 0.0]
    for j, tags in enumerate(((1,), phase_tags)):
        for s in tags:
            for e, x, z in effects:
                # Direct Born probabilities for label 0 and label 1.
                p0, p1 = (e*(1-z), e*(1+z)) if j == 0 else (e, e*(1+s*g*x))
                bias[j] += abs(p1-p0) / (2*len(tags))
                if p0+p1 > 0:
                    post = p1/(p0+p1)
                    gain[j] += (p0+p1)/2 * (post-0.5)**2 / len(tags)
    return bias, gain


def near(x, y):
    assert abs(x-y) < 1e-12, (x, y)


def axis(x, z):
    return [(0.5, x, z), (0.5, -x, -z)]


rng = Random(20261204)
square = sqrt(0.5)
z_arm, x_arm = axis(0, 1), axis(1, 0)
lottery = [(e/2, x, z) for e, x, z in z_arm+x_arm]
bt, gt = readout(1, axis(square, square))
bl, gl = readout(1, lottery)
assert all(b > a for b, a in zip(bt, bl))
for g1, g2 in zip(gt, (1/8, 1/28)):
    near(g1, g2)
for g1, g2 in zip(gl, (1/8, 1/24)):
    near(g1, g2)
for _ in range(1000):
    vectors = []
    while len(vectors) < 5:
        x, z = rng.uniform(-1, 1), rng.uniform(-1, 1)
        if x*x+z*z <= 1:
            vectors.append((x, z))
    e = 0.09
    effects = [(e, x, z) for x, z in vectors]
    effects.append((0.55, -e*sum(x for x, _ in vectors)/0.55,
                    -e*sum(z for _, z in vectors)/0.55))
    g = rng.uniform(0.02, 1)
    b, a = readout(g, effects)
    assert b[0]**2 + (2*b[1]/g)**2 <= 1+1e-12
    assert 4*a[0] + 4*(4-g*g)*a[1]/g**2 <= 1+1e-12
    b, a = readout(g, lottery)
    near(4*a[0]+4*(4-g*g)*a[1]/g**2, 1)
g = 0.5
scale = sqrt(1+g*g/4)
b, _ = readout(g, axis(g/(2*scale), 1/scale))
mean_early = 0.5+sum(b)/4
_, gain = readout(g, x_arm)
near(gain[1], 1/60)
print('CAT', mean_early, 0.75+g/8, gain[1], 1-(5*h2(0.6)+3*h2(1/3))/8,
      'Brier reversal', gl[1]-gt[1], 'late thresholds', square, scale/(1+g/2))

# If the phase tag arrives before the measurement, orient a three-effect POVM by it.
leaked_tag_gains = []
for s in (-1, 1):
    tuned = [(1/3, -s, 0), (1/3, s/2, sqrt(3)/2), (1/3, s/2, -sqrt(3)/2)]
    b, gain = readout(1, tuned, (s,))
    near(gain[0], 1/8)
    near(gain[1], 1/20)
    near(4*gain[0]+12*gain[1], 1.1)
    assert b[0]**2+4*b[1]**2 <= 1+1e-12
    leaked_tag_gains.append(gain)
print('EARLY TAG LEAK', leaked_tag_gains)

# Product marks, inverse-write overlap, and all-register route discriminator.
g = 0.5
mark = (g, sqrt(1-g*g))
blank = (1, 0)
inverse_mark = (g, -sqrt(1-g*g))
tensor = lambda a, b: [x*y for x in a for y in b]
dot = lambda a, b: sum(x*y for x, y in zip(a, b))
ref = tensor(blank, blank)
a, b = tensor(mark, blank), tensor(blank, mark)
route_a = [dot(ref, a), 1, dot(ref, tensor(mark, inverse_mark))]
route_b = [dot(ref, b), dot(ref, tensor(inverse_mark, mark)), 1]
near((1+abs(route_a[1]-route_b[1])/2)/2, 11/16)
p_all = (1+sqrt(1-((1+dot(a,b))/2)**2))/2
near(p_all, 0.5+sqrt(39)/16)
print('MARKS', [0.7**(3-k) for k in range(4)], 'routes', route_a, route_b, 11/16, p_all)


def moments(inputs, f):
    blocks = [[u for u, label in zip(inputs, f) if label == m] for m in (0, 1)]
    pairs = []
    for j in range(len(inputs[0])):
        sums = [sum(u[j] for u in block) for block in blocks]
        c = Q(sum(map(abs, sums)), len(inputs))
        a = sum((Q(s*s, len(block)*len(inputs)) for s, block in zip(sums, blocks) if block), Q(0))
        pairs.append((c, a))
    return tuple(pairs)


u2, u3 = [list(product((-1, 1), repeat=n)) for n in (2, 3)]
forms = {moments(u2, f) for f in product((0, 1), repeat=len(u2))}
assert forms == {((0, 0), (0, 0)), ((1, 1), (0, 0)), ((0, 0), (1, 1)),
                 ((Q(1,2), Q(1,3)),)*2}
all_three_bit_moments = [moments(u3, f) for f in product((0, 1), repeat=len(u3))]
sat = [result for result in all_three_bit_moments if sum(c for c, _ in result) == Q(3,2)]
assert len(sat) == 8 and all(result == ((Q(1,2), Q(1,4)),)*3 for result in sat)


def coordinate(vs, weights, offsets):
    # Use the same displayed D for both tasks, by direct integration per input cell.
    cells = [list(product((-1, 1), repeat=len(vs))), list(enumerate(weights))]
    error, gap, delta = Q(0), Q(0), Q(0)
    for j, v in enumerate(vs):
        by_display, loss = {}, Q(0)
        for u in cells[0]:
            q = (1 + v*u[j])/2
            mean = Q(0)
            for k, mass in cells[1]:
                if not mass:
                    continue
                d = Q(1,2) + (u[j]*offsets[j] if k == j else 0)
                mean += mass*d
                loss += mass*(d-q)**2/len(cells[0])
                old_mass, old_success = by_display.get(d, (0,0))
                by_display[d] = (old_mass+mass, old_success+mass*q)
            error = max(error, abs(mean-q))
        gap = max(gap, loss)
        delta = max(delta, *(abs(success/mass-d) for d, (mass, success) in by_display.items()))
    return error, gap, delta


print('PARTITIONS', sorted(forms), 'three-bit saturated maps', len(sat))
for eta, want in [(Q(0),(Q(0),Q(1,16),Q(1,4))),
                  (Q(1,16),(Q(1,16),Q(5,128),Q(1,8))),
                  (Q(1,8),(Q(1,8),Q(1,32),Q(0)))]:
    got = coordinate([Q(1,2)]*2, [Q(1,2)]*2, [max(Q(1,4), Q(1,2)-2*eta)]*2)
    assert got == want, (got, want)
    print('COMMON SYM', eta, got)
assert coordinate([Q(4,5), Q(1,5)], [Q(4,5), Q(1,5)], [Q(1,2)]*2)[:2] == (0,Q(1,25))
w = [Q(4,25), Q(1,100)]
for a1, want in [(Q(16,17), Q(4,425)), (Q(4,5), Q(4,125))]:
    assert max(w[0]*(1-a1), w[1]*a1) == want
for n in (3, 5, 7, 9):
    c = Q(sum(1 if u[0]*sum(u)>0 else -1 for u in product((-1,1), repeat=n)),2**n)
    assert c == Q(comb(n-1,(n-1)//2),2**(n-1))
    print('ODD', n, c, c*c*(1-c*c)/4, (1-c*c)/4)
# Three preparations, forced endpoint-separated partitions, with or without one dial.
a = Q(1,4)
print('ONE QUERY', a*a/6, a*(1-a)/6, a*(1-a)/3)

# Independently average the qubit Bloch construction over Born outcomes.
for vs, budgets, expected in [([0.8,0.2],[0.8,0.2],0.04), ([0.5]*2,[0.5]*2,1/16),
                                ([0.5]*3,[1/3]*3,1/8)]:
    for j, (v, mass) in enumerate(zip(vs,budgets)):
        loss = 0.0
        for sj in (-1,1):
            target = (1+v*sj)/2
            total = 0.0
            for z in (-1,1):
                pz = (1+sj*z*sqrt(mass))/2
                d = (1+z*v/sqrt(mass))/2
                total += pz*d
                loss += pz*(d-target)**2/2
            near(total, target)
        near(loss, expected)
print('COMMON QUBIT', 1/25, 1/16, 1/8)
raw_fidelity = 1-abs((1+square)/2-Q(3,4))
attenuation = Q(1,2)/square
near(raw_fidelity, (5-sqrt(2))/4)
near(1-abs((1+attenuation*square)/2-Q(3,4)), 1)
print('RAW QUBIT', raw_fidelity, 'hard event accuracy', 0.5+square/4,
      'log excess', h2(0.5+square/4)-h2(0.75), 'attenuated F', 1.0)

# Threshold for beating the classical risk with a fixed or recalibrated writer.
fixed_noise_squared = Q(4,5) / Q(16,17)
recalibrated_noise_squared = Q(4,5) + Q(1,25)
assert fixed_noise_squared == Q(17,20) and recalibrated_noise_squared == Q(21,25)
print('QUBIT NOISE THRESHOLDS', sqrt(fixed_noise_squared), sqrt(recalibrated_noise_squared))

# Full-support j-dependence: exact simulation still uses the fair lottery.
for j in (0,1):
    miss_loss = Q(0)
    for u in u2:
        pj1 = Q(1,2)+Q(u[0]-u[1],5)
        pj = (pj1 if j == 0 else 1-pj1)
        q = (1+Q(1,2)*u[j])/2
        miss_loss += pj/2 * (Q(3,5)-q)**2
        assert ((u[j]+1)/2+Q(1,2))/2 == q
    assert miss_loss/2 == Q(21,800) < Q(1,32)
print('QUERY COUNTEREXAMPLE', Q(21,800))

# Work in units k_B T. The physical event and a replacement sample have different conditional entropies.
conditional = h2(0.75)
work_gap = log(2)*(1-conditional)/2
mismatch = (5*log((5/8)/0.9)+3*log((3/8)/0.1))/8
print('WORK', work_gap, log(1.5), mismatch, 'sample work gap', 0,
      'copied dual-judge bias', Q(3,16))
k_time = log(4)/6
print('SWITCH', k_time, (4**(-1/3)-4**(-4/3))/2)
