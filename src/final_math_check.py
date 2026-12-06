"""Independent table, frontier, block-code and power-design calculations. Basic checks use Python 3.10+.
--power also uses installed NumPy and SciPy, and compares against protocol_power.json.
No manuscript code is imported. All checks are read-only.
"""
import argparse
import hashlib
import json
import math
from collections import Counter
from fractions import Fraction as F
from itertools import product
from pathlib import Path
import re
from statistics import NormalDist

HERE = Path(__file__).resolve().parent


def masks(n):
    size = 1 << n
    return [sum(1 << word for word in range(size) if word & (1 << i)) for i in range(n)]


def binary_stats(table, columns, size):
    # Positive message cell is a bitset. Each conditional mean comes from its counts.
    count = table.bit_count()
    imbalance = [2 * (table & column).bit_count() - count for column in columns]
    absolute = sum(map(abs, imbalance))
    if not 0 < count < size:
        return 0, F(0), 0
    mean_a = F(sum(t*t for t in imbalance), len(columns) * count * (size-count))
    return absolute, mean_a, sum(t != 0 for t in imbalance)


def four_bit_writers():
    columns = masks(4)
    summary = Counter()
    best = -1
    for table in range(1 << 16):
        score, mean_a, active = binary_stats(table, columns, 16)
        if score > best:
            best = score
            summary.clear()
        if score == best:
            summary[mean_a, active] += 1
    c = F(2 * best, 16 * 4)
    a = max(a for a, _ in summary)
    active_fraction = F(min(n for _, n in summary), 4)
    costs = c*c*(1-a)/4, (active_fraction-c*c)/4
    assert (c, a, active_fraction, *costs) == (F(3,8), F(3,16), F(3,4), F(117,4096), F(39,256))
    print('4-bit truth tables:', sum(summary.values()), 'saturators of 65,536;',
          'joint classes (A, active coordinates, count):',
          sorted((str(a), n, count) for (a, n), count in summary.items()))
    print('4-bit finite saturation risks:', *(str(val) for val in costs))
    # Pin an independent attaining writer. Check every input and query after masking.
    for word, i in product(range(16), range(4)):
        sign = 1 if word & (1 << i) else -1
        amp = sep = common = F(0)
        for omit, mask in product(range(4), range(16)):
            active = i != omit
            masked = word ^ mask
            vote = sum(1 if masked & (1 << j) else -1 for j in range(4) if j != omit)
            decoded = (1 if vote > 0 else -1) * (-1 if mask & (1 << i) else 1) if active else 0
            amp += F(decoded,64)
            sep += ((c*decoded/4)-(c*sign/2))**2 / 64
            common += (F(decoded,2)-(c*sign/2))**2 / 64
        assert (amp, sep, common) == (sign*c, *costs)


def monotone_points(n):
    tables = [0, 1]
    for dimension in range(n):
        size = 1 << dimension
        tables = [lo | (hi << size) for lo in tables for hi in tables if lo & ~hi == 0]
    columns = masks(n)
    size = 1 << n
    return [(F(2*first,n*size), second) for first,second,_ in
            (binary_stats(t, columns, size) for t in tables)]


def partition_points(n, max_cells):
    size, columns = 1 << n, masks(n)
    groups = [1]

    def visit(word):
        if word == size:
            absolute = square = F(0)
            for group in groups:
                count = group.bit_count()
                for col in columns:
                    balance = 2*(col & group).bit_count()-count
                    absolute += abs(balance)
                    square += F(balance*balance,count)
            yield absolute/(size*n), square/(size*n)
            return
        for j in range(len(groups)):
            groups[j] |= 1 << word
            yield from visit(word+1)
            groups[j] ^= 1 << word
        if len(groups) < max_cells:
            groups.append(1 << word)
            yield from visit(word+1)
            groups.pop()

    return list(visit(1))


def upper_frontier(points):
    # Keep upper concave hull after symmetric averaging and public time sharing.
    highest = {}
    for c, a in points:
        highest[c] = max(a, highest.get(c, F(0)))
    hull = []
    for c, a in sorted(highest.items()):
        while len(hull) >= 2:
            (c0,a0),(c1,a1) = hull[-2:]
            if (a1-a0)*(c-c1) > (a-a1)*(c1-c0):
                break
            hull.pop()
        hull.append((c,a))
    peak = max(a for c,a in hull)
    start = max(i for i,(_,a) in enumerate(hull) if a == peak)
    return hull[start:]


def figure_curves():
    for n in (3,4,5):
        points = monotone_points(n)
        print('Fig1b', n, 'monotone writers', len(points), 'upper (C,A)',
              [(str(c),str(a)) for c,a in upper_frontier(points)])
    for m in (2,3,4):
        points = partition_points(3,m)
        print('Fig1c', m, 'unlabelled partitions', len(points), 'upper (C,A)',
              [(str(c),str(a)) for c,a in upper_frontier(points)])


def table_and_one_query():
    v = (F(4,5),F(1,5))
    w = [t*t/4 for t in v]
    a = w[0]/sum(w)
    forecast = w[0]*(1-a)
    classical = max(weight*(1-t) for weight,t in zip(w,v))
    shared = max(weight*(1/t-1) for weight,t in zip(w,v))
    assert a>=v[0]**2 and 1-a>=v[1]**2
    half = F(1,16)
    triples = [binary_stats(t,masks(3),8) for t in range(256)]
    top = max(score for score,_,_ in triples)
    saturated = [(a,n) for score,a,n in triples if score==top]
    assert set(saturated)=={(F(1,4),3)}
    v3 = F(2*top,8*3)
    rows = [(forecast,classical,shared), (forecast,forecast,shared),
            (half/2,half/2,half), (half*2/3,half*(1-saturated[0][0]),(1-v3*v3)/4),
            (half*2/3,half*2/3,2*half)]
    for name in ('Manuscript_EN.md','Supplementary_Information.md'):
        stated = []
        for line in (HERE.parent/'paper'/name).read_text(encoding='utf-8-sig').splitlines():
            if line.startswith('|'):
                cells = [s.strip().strip('$') for s in line.strip().strip('|').split('|')]
                if len(cells)>=4 and all(re.fullmatch(r'\d+/\d+',cell) for cell in cells[-3:]):
                    stated.append(tuple(F(cell) for cell in cells[-3:]))
        assert stated[:5]==rows, (name,stated[:5],rows)
    print('All 15 entries match both source tables.')
    b=F(1,4); q=(F(0),b,F(1)); eligible={}; losses=[]
    for encoder in product((0,1),repeat=3):
        posterior=[sum(y for y,tag in zip(q,encoder) if tag==j)/encoder.count(j)
                   for j in encoder]
        cost=sum((y-p)**2 for y,p in zip(q,posterior))/3
        losses.append(cost)
        if encoder[0]!=encoder[2]:
            eligible[encoder[1]==encoder[2]]=cost
    optima=min(losses),(1-b)*eligible[False]+b*eligible[True],b*(1-b)/3
    assert optima==(F(1,96),F(1,32),F(1,16))
    print('One-query binary writing tables:',*(str(x) for x in optima))


def entropy(p):
    return sum(-q*math.log2(q) for q in (p,1-p) if q>0)


def block_checks():
    # Syndrome columns are the seven nonzero 3-bit vectors. Enumerate full Voronoi cells.
    def syndrome(word):
        value = 0
        for i in range(7):
            if word & (1 << i):
                value ^= i+1
        return value
    words = range(128)
    code = [w for w in words if syndrome(w)==0]
    assert len(code)==16
    channel = Counter()
    for word in words:
        best = min((word ^ center).bit_count() for center in code)
        nearest = [center for center in code if (word ^ center).bit_count()==best]
        assert len(nearest)==1
        channel[word ^ nearest[0]] += 1
    assert channel == Counter({e:16 for e in [0]+[1<<i for i in range(7)]})
    c = 1 - F(2*sum(e.bit_count()*n for e,n in channel.items()),7*128)
    x = F(1,4)
    assert (c, x*x*(1-c*c), x*x*(1/(c*c)-1)) == (F(3,4),F(7,256),F(7,144))
    lo,hi = 0.,.5
    for _ in range(80):
        mid = (lo+hi)/2
        if entropy(mid)<.5:
            lo = mid
        else:
            hi = mid
    d = (lo+hi)/2
    c = 1-2*d
    print('block r=v=.5: d, c, separate, common:', d, c, (1-c*c)/16, (1/(c*c)-1)/16)
    print('Hamming [7,4]: rate 4/7, e=1/8, separate 7/256, common 7/144')


def ideal_power():
    import numpy as np
    from scipy.stats import beta, binom
    report = json.loads((HERE.parent/'data'/'protocol_power.json').read_text(encoding='utf-8-sig'))
    assert report['status']=='model_design_only_no_observations'
    rng = np.random.default_rng(379701)
    def brier_pair(weight, first, second, p):
        return [(weight*q, (first-y)**2-(second-y)**2) for q,y in ((1-p,0),(p,1))]
    def hard(p):
        return [(p,1.),(1-p,0.)]
    def history(slope):
        atoms = []
        for z in (-1,1):
            post = (1+z*slope)/(2+z*slope)
            atoms.extend([(0.25, post**2),((1+z*slope)/4,(1-post)**2)])
        return atoms
    lottery = [(p/2,x) for slope in (0.,1.) for p,x in history(slope)]
    diff_mass = 16/17-4/5
    laws = {
        'asymmetric_j1': [[(1-diff_mass,0)]+brier_pair(diff_mass,.5,.9,.9)],
        'half': [[(.5,0)]+brier_pair(.5,1,.75,.75)],
        'majority': [brier_pair(1,1,5/8,5/8)],
        'history_brier_g1': [history(1/math.sqrt(2)),lottery],
        'history_hard_g1': [hard(.5+1/(4*math.sqrt(2))), hard(5/8)],
        'hard_early_late_g_half': [hard(13/16),hard(.5+math.sqrt(17)/16)],
        'duplicated_referee': [[(5/8,0),(3/32,1/4),(3/16,1/2),(3/32,3/4)]],
        'switching': [[(.5,0)]+brier_pair(.25,1,7/8,7/8)+brier_pair(.25,1,5/8,5/8)],
    }
    reps = 100_000
    for row in report['rows']:
        name,n = row['id'],row['count_per_population']
        simulated = np.zeros(reps)
        means, variances = [], []
        for j,atoms in enumerate(laws[name]):
            mass = Counter()
            for p,x in atoms:
                if p>0:
                    mass[round(x,12)] += p
            points = np.array(sorted(mass))
            probs = np.array([mass[x] for x in points]); probs /= probs.sum()
            logged = np.array(sorted(row['theoretical_support'][j]))
            assert np.allclose(points,logged[:,0]) and np.allclose(probs,logged[:,1])
            mean = points @ probs
            means.append(mean); variances.append(((points-mean)**2) @ probs)
            simulated += (-1)**j*(rng.multinomial(n,probs,size=reps) @ points)/n
        delta = means[0]-sum(means[1:])
        var = sum(variances)
        widths2 = sum((hi-lo)**2 for lo,hi in row['declared_score_limits'])
        radius = math.sqrt(widths2*math.log(1/report['alpha_one_sided'])/(2*n))
        assert math.isclose(delta,row['contrast']) and math.isclose(radius,row['one_sided_radius'])
        assert math.isclose(var,row['variance_factor'])
        quant = NormalDist().inv_cdf
        heuristic_n = math.ceil(((radius*math.sqrt(n)+quant(.90)*math.sqrt(var))/delta)**2)
        assert heuristic_n==row['n_bound_pre_cushion']
        assert n==64*math.ceil(max(256,1.25*heuristic_n)/64)
        successes = int(np.sum(simulated>radius))
        lower = beta.ppf(.025,successes,reps-successes+1)
        assert lower>.90
        exact = ''
        if name in ('history_hard_g1','hard_early_late_g_half'):
            j = np.arange(n+1)
            deterministic_power = binom.pmf(j,n,means[1]) @ binom.sf(j+math.floor(n*radius),n,means[0])
            exact = f' exact conditional sum {deterministic_power:.8f}'
        print(f'{name:24s} N={n:6d} delta={delta:.9f} MC={successes/reps:.5f} lower95={lower:.5f}{exact}')
    rel = report['reliability']; a=rel['individual_two_sided_alpha']; m=4000
    assert math.isclose(28*binom.cdf(m-1,40000,1/8),rel['union_bound_probability_any_under_min'],rel_tol=1e-10)
    for ref,field in [(0.5,'exact_reference_pass_prob_at_half'),(.25,'exact_reference_pass_prob_at_quarter')]:
        counts = np.arange(m+1)
        keep = (binom.sf(counts-1,m,ref-.05)<a/2)&(binom.cdf(counts,m,ref+.05)<a/2)
        assert math.isclose(binom.pmf(counts[keep],m,ref).sum(),rel[field],rel_tol=1e-10)
    cp = (beta.ppf(a/2,3000,1001),beta.ppf(1-a/2,3001,1000))
    assert np.allclose(cp,rel['cp_example_3000_of_4000'])
    ks = np.arange(m+1)
    allowed = ks[binom.sf(ks-1,m,.95)<a/2]
    false_pass = binom.sf(min(allowed)-1,m,.75)
    assert math.isclose(false_pass,rel['opposite_endpoint_false_pass'],rel_tol=1e-9)
    print('28-cell simultaneous reliability plan and three conditional tail checks passed.')


if __name__=='__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--power', action='store_true')
    options = parser.parse_args()
    for name in ('Manuscript_EN.md','Supplementary_Information.md'):
        print(hashlib.sha256((HERE.parent/'paper'/name).read_bytes()).hexdigest(),name)
    four_bit_writers()
    figure_curves()
    table_and_one_query()
    block_checks()
    if options.power:
        ideal_power()
