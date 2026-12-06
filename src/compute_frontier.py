"""Compute the public-randomness sampling/forecasting frontier in the paper.

Run: python compute_frontier.py  (numpy, scipy, matplotlib)
The console reports vertices and independent checks. The only file written is
a diagnostic frontier PNG in outputs/diagnostics/ unless --no-plot is set. Enumeration is intended for small cubes.
"""
from fractions import Fraction as Q
from itertools import product
from math import atanh, comb, log, log2, sqrt, tanh
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib import font_manager
import numpy as np
from scipy import sparse
from scipy.optimize import brentq, linprog
from scipy.special import entr

ROOT = Path(__file__).resolve().parents[1] / 'outputs' / 'diagnostics'
TOL = 3e-8


def partitions(size, messages):
    """Restricted-growth strings enumerate each unlabeled partition once."""
    labels = [0] * size

    def extend(pos, largest):
        if pos == size:
            yield tuple(labels)
            return
        for label in range(min(messages - 1, largest + 1) + 1):
            labels[pos] = label
            yield from extend(pos + 1, max(largest, label))

    yield from extend(1, 0)


def rational_columns(n, messages):
    """Exact C, A from cell sizes and integer sums of coordinate signs."""
    signs = np.array(list(product((-1, 1), repeat=n)), dtype=int)
    size = len(signs)
    cache = {}
    columns = set()
    count = 0
    for f in partitions(size, messages):
        count += 1
        blocks = [[] for _ in range(max(f) + 1)]
        for u, label in enumerate(f):
            blocks[label].append(u)
        counts = tuple(map(len, blocks))
        sums = np.array([signs[b].sum(axis=0) for b in blocks])
        # Cache one-coordinate statistics because many cells are symmetric.
        c, a = [], []
        for j in range(n):
            key = tuple(sorted(zip(counts, map(int, abs(sums[:, j])))))
            if key not in cache:
                cache[key] = (Q(sum(t for k, t in key), size),
                              sum(Q(t*t, size*k) for k, t in key))
            cj, aj = cache[key]
            c.append(cj)
            a.append(aj)
        columns.add(tuple(c + a))
    return sorted(columns), count


def increasing_binary_columns(n):
    """Coordinate compression leaves an upper set dominating every binary code.

    Each increasing truth table has two increasing slices lo ⊆ hi. A Python
    integer holds its bit mask, with vertex order as in itertools.product.
    """
    masks = [0, 1]
    for dimension in range(n):
        shift = 2**dimension
        masks = [lo | (hi << shift) for lo in masks for hi in masks if lo & ~hi == 0]
    size = 2**n
    signs = np.array(list(product((-1, 1), repeat=n)))
    columns = set()
    for mask in masks:
        selected = [i for i in range(size) if (mask >> i) & 1]
        k = len(selected)
        if k in (0, size):
            columns.add((Q(0),)*(2*n))
            continue
        totals = list(map(int, signs[selected].sum(axis=0)))
        c = [Q(2*abs(t),size) for t in totals]
        a = [Q(t*t,k*(size-k)) for t in totals]
        columns.add(tuple(c+a))
    return sorted(columns), len(masks)


def checked_lp(objective, a_ub, b_ub, a_eq, b_eq):
    res = linprog(objective, A_ub=a_ub, b_ub=b_ub, A_eq=a_eq, b_eq=b_eq,
                  bounds=(0, None), method='highs', options={
                      'primal_feasibility_tolerance': 1e-9,
                      'dual_feasibility_tolerance': 1e-9})
    if not res.success:
        raise RuntimeError(res.message)
    residual = max(0., float(np.max(a_ub @ res.x - b_ub)),
                   float(np.max(abs(a_eq @ res.x - b_eq))), -float(res.x.min()))
    # The solver's dual at the same optimum must also certify the objective.
    dual = float(b_ub @ res.ineqlin.marginals + b_eq @ res.eqlin.marginals)
    gap = abs(res.fun - dual)
    reduced_cost = objective - a_ub.T @ res.ineqlin.marginals - a_eq.T @ res.eqlin.marginals
    dual_residual = max(0., float(np.max(res.ineqlin.marginals)), -float(np.min(reduced_cost)))
    if max(residual, dual_residual, gap) > TOL:
        raise ArithmeticError((residual, dual_residual, gap))
    return res.fun, residual, gap


def reduced_lp(columns, vis, fidelity):
    """Mixture over encoder statistics after random input-sign translations."""
    v = np.asarray(vis, dtype=float)
    n = len(v)
    stats = np.asarray(columns, dtype=float)
    c, a = stats[:, :n], stats[:, n:]
    w = v*v/4
    count = len(stats)
    a_ub = np.zeros((2*n, count + 1))
    a_ub[:n, :-1] = -c.T
    a_ub[n:, :-1] = ((1-a)*w).T
    a_ub[n:, -1] = -1
    b_ub = np.r_[2*(1-fidelity)-v, np.zeros(n)]
    return checked_lp(np.r_[np.zeros(count), 1.], a_ub, b_ub,
                      np.r_[np.ones(count), 0.][None, :], np.ones(1))


def entropy_deficit(v):
    p = (1+v)/2
    return 1 + sum(x*log2(x) for x in (p, 1-p) if x)


def cell_lp(n, m, vis, fidelity, metric='brier'):
    """Independent LP with individual input-query cells and sampler kernels.

    Variables are public partition weights, masses x_f P(Y=1|f,k,j), and
    regret. No A/C inequalities, input translations or permutations are used.
    """
    v = np.asarray(vis, dtype=float)
    words = np.array(list(product((-1, 1), repeat=n)))
    target = (1 + words*v)/2
    fs = list(partitions(len(words), m))
    nf = len(fs)
    slack = nf + nf*m*n
    dimension = slack+1
    rows, cols, vals, rhs = [], [], [], []

    def row(entries, bound):
        index = len(rhs)
        rhs.append(bound)
        for column, value in entries:
            rows.append(index)
            cols.append(column)
            vals.append(value)

    def sampler_index(i, k, j):
        return nf + (i*m+k)*n+j

    for i, f in enumerate(fs):
        for k in range(m):
            for j in range(n):
                row([(sampler_index(i, k, j), 1), (i, -1)], 0)
    for u in range(len(words)):
        for j in range(n):
            for orientation in (1, -1):
                row([(sampler_index(i, f[u], j), orientation) for i, f in enumerate(fs)],
                    1-fidelity + orientation*target[u, j])
    costs = np.zeros((nf, n))
    for i, f in enumerate(fs):
        for k in range(max(f)+1):
            cells = target[np.array(f) == k]
            if metric == 'brier':
                excess = np.var(cells, axis=0)
            elif metric == 'log':
                mu = cells.mean(axis=0)
                within_cell = np.mean(entr(cells) + entr(1-cells), axis=0)
                excess = (entr(mu) + entr(1-mu) - within_cell)/log(2)
            else:
                raise ValueError(metric)
            costs[i] += len(cells)/len(words)*excess
    for j in range(n):
        row(list(enumerate(costs[:, j])) + [(slack, -1)], 0)
    a_ub = sparse.coo_matrix((vals, (rows, cols)), shape=(len(rhs), dimension)).tocsr()
    a_eq = sparse.csr_matrix(np.r_[np.ones(nf), np.zeros(dimension-nf)][None, :])
    objective = np.zeros(dimension)
    objective[-1] = 1
    return checked_lp(objective, a_ub, np.array(rhs), a_eq, np.ones(1))


def monotone_upsets(n):
    """Enumerate all monotone Boolean functions as integer bitsets."""
    masks = [0, 1]
    for dim in range(1, n + 1):
        shift = 1 << (dim - 1)
        masks = [lo | (hi << shift) for hi in masks for lo in masks
                 if lo & ~hi == 0]
    return masks


def n5_global_certificate():
    """Exact finite certificate for the n=5, m=2 global upper frontier."""
    n, size = 5, 32
    masks = monotone_upsets(n)
    patterns = [sum(1 << u for u in range(size) if (u >> j) & 1)
                for j in range(n)]
    equality = []
    for subset in masks:
        k = subset.bit_count()
        if k in (0, size):
            b = [0] * n
            c = a = 0
        else:
            b = [2 * (subset & pattern).bit_count() - k for pattern in patterns]
            assert all(value >= 0 for value in b)
            c = Q(2 * sum(b), n * size)
            a = Q(sum(value * value for value in b), n * k * (size-k))
        # 56 A + 19 C <= 15, checked exactly (Fractions).
        assert 56 * a + 19 * c <= 15
        if 56*a + 19*c == 15:
            equality.append((k, tuple(b)))
    assert len(masks) == 7581
    # Symmetrized dictator and 3-of-5 majority attain the two exposed vertices.
    vertices = [(Q(1,5),Q(1,5)),(Q(3,8),Q(9,64))]
    profiles = [tuple([c]*n+[a]*n) for c,a in vertices]
    assert len(equality) == 6
    return profiles, equality


def equal_visibility_hull(columns, n):
    """Upper concave (average C, average A) hull using exact arithmetic."""
    best = {}
    for col in columns:
        c, a = sum(col[:n])/n, sum(col[n:])/n
        best[c] = max(best.get(c, Q(0)), a)
    hull = []
    for c, a in sorted(best.items()):
        while len(hull) >= 2:
            x, y = hull[-2]
            x1, y1 = hull[-1]
            if (y1-y)*(c-x1) > (a-y1)*(x1-x):
                break
            hull.pop()
        hull.append((c, a))
    return hull


def best_a(hull, cmin):
    if cmin > hull[-1][0]:
        raise ValueError('sampling target infeasible')
    values = [a for c, a in hull if c >= cmin]
    for (x, y), (xx, yy) in zip(hull, hull[1:]):
        if x <= cmin <= xx:
            values.append(y+(yy-y)*(cmin-x)/(xx-x))
    return max(values)


def symmetric_vertices(hull, v, left=Q(0)):
    w = v*v/4
    right = 1-max(Q(0), v-hull[-1][0])/2
    breaks = {left, right}
    for c, a in hull:
        f = 1-(v-c)/2
        if left < f < right:
            breaks.add(f)
    return [(f, w*(1-best_a(hull, v-2*(1-f)))) for f in sorted(breaks)]


def two_bit_value(vis, f):
    v1, v2 = vis
    a, b = v1*v1/4, v2*v2/4
    l, r = max(0, v1-2*(1-f)), 1-max(0, v2-2*(1-f))
    if l > r:
        raise ValueError('sampling target infeasible')
    p = min(r, max(l, a/(a+b))) if a+b else l
    return max(a*(1-p), b*p)


def draw(hulls, english=False):
    installed = {ft.name for ft in font_manager.fontManager.ttflist}
    chinese = next((s for s in ('SimHei', 'Microsoft YaHei', 'DengXian')
                    if s in installed), None)
    if english:
        chinese = None
    def label(zh, en):
        return zh if chinese else en
    plt.rcParams.update({'font.family': chinese or 'DejaVu Sans', 'font.size': 10,
                         'axes.unicode_minus': False, 'axes.spines.right': False,
                         'axes.spines.top': False, 'axes.labelsize': 10,
                         'axes.titlesize': 11, 'savefig.facecolor': 'white'})
    fig, axes = plt.subplots(1, 3, figsize=(12.6, 4.25), layout='constrained')
    blue, gold, green = '#205a85', '#a44725', '#007a70'
    for ax in axes:
        ax.grid(axis='y', color='#dbe1e4', linewidth=.7)
        ax.set_axisbelow(True)
        ax.set_xlabel(label('要求的最低采样保真度  F', 'Minimum sampling fidelity  F'))
        ax.tick_params(length=3)
    axes[0].set_ylabel(label('最优最坏查询超额 Brier 损失  ρ', 'Optimal worst-query Brier excess  ρ'))
    v = (Q(4, 5), Q(1, 5))
    corner = Q(79, 85)
    fv = [Q(9, 10), corner, Q(1)]
    def curve(ax, points, color, name, style='-', end='o'):
        xs, ys = zip(*points)
        ax.plot(list(map(float,xs)), list(map(float,ys)), color=color, lw=2.3,
                ls=style, label=name)
        ax.plot(float(xs[-1]), float(ys[-1]), end, color=color, ms=5, clip_on=False)
    curve(axes[0], [(f, two_bit_value(v, f)) for f in fv], blue,
          label('经典，(4/5, 1/5)', 'Bit, (4/5, 1/5)'))
    curve(axes[0], [(Q(9,10),Q(1,32)),(Q(1),Q(1,32))], gold,
          label('两种记忆，(1/2, 1/2)', 'Bit or qubit, (1/2, 1/2)'), '--', 's')
    curve(axes[0], [(Q(9,10),Q(4,425)),(Q(1),Q(4,425))], green,
          label('量子，(4/5, 1/5)', 'Qubit, (4/5, 1/5)'), ':', 'D')
    axes[0].annotate('4/425', (.9294,.00941), (.908,.0135), color=blue,
                     arrowprops=dict(arrowstyle='-', color=blue, lw=.8))
    axes[0].annotate('4/125', (1,.032), (.977,.0367), color=blue,
                     arrowprops=dict(arrowstyle='-', color=blue, lw=.8))
    axes[0].annotate('1/32', (.916,.03125), (.903,.026), color=gold,
                     arrowprops=dict(arrowstyle='-', color=gold, lw=.8))
    for ax in axes:
        ax.set_xlim(.896,1.006)
        ax.set_xticks([.90,.925,.95,.975,1.00], ['.90','.925','.95','.975','1'])
    axes[0].set_ylim(.006,.040)
    axes[0].set_title(label('a   经典比特与量子比特的双用途代价','a   One bit and one qubit'), loc='left')
    for key, color, style, marker in [((3,2),blue,'-','o'),((4,2),gold,'--','s'),
                                       ((5,2),green,'-.','D')]:
        vertices = symmetric_vertices(hulls[key], Q(1,2), Q(83,100))
        curve(axes[1], vertices, color, f'$n={key[0]}$', style, marker)
    axes[1].set_xlim(.827,1.008)
    axes[1].set_xticks([.85,.875,.9,.925,.95,.975,1.],['.85','.875','.90','.925','.95','.975','1'])
    axes[1].set_ylim(.039,.058)
    axes[1].set_title(label('b   一个经典比特，等可见度 1/2','b   One classical bit, visibility 1/2'),loc='left')
    for m, color, style, marker in [(2,blue,'-','o'),(3,gold,'--','s'),(4,green,'-.','D')]:
        curve(axes[2], symmetric_vertices(hulls[3,m], Q(7,10), Q(4,5)),
              color, f'$m={m}$', style, marker)
    axes[2].set_xlim(.796,1.006)
    axes[2].set_xticks([.8,.85,.9,.95,1.], ['.80','.85','.90','.95','1'])
    axes[2].set_ylim(.034,.104)
    axes[2].set_title(label('c   三个输入位，等可见度 0.7','c   Three source bits, visibility 0.7'),loc='left')
    for i, ax in enumerate(axes):
        if i == 0:
            ax.legend(loc='upper center', bbox_to_anchor=(.48,-.18), frameon=False,
                      fontsize=8, handlelength=1.9, ncol=2, columnspacing=.8)
        else:
            ax.legend(loc='upper left', frameon=False, fontsize=8,
                      handlelength=1.9, borderaxespad=.25)
    filename = 'frontier_en.png' if english else 'frontier.png'
    ROOT.mkdir(parents=True, exist_ok=True)
    fig.savefig(ROOT/filename, dpi=270, bbox_inches='tight', pad_inches=.1)
    plt.close(fig)


def qubit_working_point(visibilities, shares, required_f, expected_regret):
    """Check Eq. (4) using 2x2 states, Born probabilities and paired risk."""
    v = np.asarray(visibilities, dtype=float)
    allocation = np.asarray(shares, dtype=float)
    n = len(v)
    axes = np.array([[[0,1],[1,0]], [[1,0],[0,-1]], [[0,-1j],[1j,0]]])[:n]
    signs = np.array(list(product((-1, 1), repeat=n)))
    measured = np.empty(signs.shape)
    for i, word in enumerate(signs):
        bloch = word*np.sqrt(allocation)
        state = (np.eye(2) + np.einsum('j,jab->ab', bloch, axes))/2
        assert np.linalg.eigvalsh(state).min() >= -1e-14
        assert np.isclose(np.trace(state), 1)
        for j, axis in enumerate(axes):
            measured[i,j] = np.trace(state @ (np.eye(2)+axis)/2).real
    # The sampler keeps/attenuates a raw result. The forecaster uses the raw bit.
    amplitude = np.sqrt(allocation)
    attenuation = np.divide(np.minimum(v,amplitude), amplitude,
                            out=np.zeros(n), where=amplitude>0)
    sampled = (1+(2*measured-1)*attenuation)/2
    target = (1+signs*v)/2
    assert abs(1-np.max(abs(sampled-target))-required_f) < 1e-13
    regret = np.zeros(n)
    for j in range(n):
        for probability in (measured[:,j], 1-measured[:,j]):
            forecast = np.average(target[:,j], weights=probability)
            regret[j] += np.mean(probability*(target[:,j]-forecast)**2)
    assert abs(regret.max()-expected_regret) < 1e-13
    # Independent scalar feasibility test from the converse, without state matrices.
    c = np.maximum(0, v-2*(1-required_f))
    weights = v*v/4
    def required_mass(t):
        lower = np.zeros(n)
        lower[weights>0] = 1-t/weights[weights>0]
        return np.maximum(c*c, lower).sum()
    assert required_mass(expected_regret) <= 1+1e-10
    if expected_regret>0:
        assert required_mass(expected_regret-1e-8)>1
    return float(regret.max())


def physical_benchmarks():
    """Numerical checks of analytic protocols, with no experimental observations."""
    for vis, shares, fidelity, regret in [
            ((.7,.7), (.5,.5), 1., 49/800),
            ((.5,.5), (.5,.5), 1., 1/32),
            ((4/5,1/5), (16/17,1/17), 1., 4/425),
            ((.5,.5,.5), (1/3,1/3,1/3), 1., 1/24),
            ((0.,0.), (0.,0.), 1., 0.),
            ((1.,0.), (1.,0.), 1., 0.),
            ((1.,1.), (.5,.5), 1-(1-1/sqrt(2))/2, 1/8)]:
        actual = qubit_working_point(vis, shares, fidelity, regret)
        print(f'qubit v={vis}, F={fidelity:.8f}, optimal Brier excess {actual:.10f}')
    for v in (.2,.5,.8):
        coupling = atanh(v)
        weights = np.exp(np.array([-coupling,coupling]))
        matched = weights[1]/sum(weights)
        assert abs(2*matched-1-v) < 1e-14
        assert abs(tanh(coupling)-v) < 1e-14
        mutual_nats = coupling*v - log(np.cosh(coupling))
        assert abs(mutual_nats - log(2)*entropy_deficit(v)) < 1e-14
    distortion = brentq(lambda d: entropy_deficit(1-2*d) - .5, 0, .5)
    print(f'block Brier limit {distortion*(1-distortion)/4:.10f}; '
          f'event-reset work difference / kT {log(2)*entropy_deficit(.5)/2:.8f}')


def main(english=False, plot=True):
    systems = [(2,2),(3,2),(3,3),(3,4),(4,2),(5,2)]
    hulls, stats = {}, {}
    for n, m in systems:
        if n == 5:
            stats[n,m], count = increasing_binary_columns(n)
            enumeration = 'increasing truth tables'
        else:
            stats[n,m], count = rational_columns(n,m)
            enumeration = 'partitions'
        hulls[n,m] = equal_visibility_hull(stats[n,m],n)
        if m == 2 and n < 5:
            compressed = equal_visibility_hull(increasing_binary_columns(n)[0], n)
            for v in (Q(1,2),Q(7,10)):
                a = symmetric_vertices(hulls[n,m],v)
                b = symmetric_vertices(compressed,v)
                assert a[-1][0] == b[-1][0]
                for f,_ in a+b:
                    cmin = v-2*(1-f)
                    assert best_a(hulls[n,m],cmin)==best_a(compressed,cmin)
        hull = hulls[n,m]
        peak = max(y for _,y in hull)
        start = max(x for x,y in hull if y == peak)
        print(f'n={n} m={m}: {count} {enumeration}, {len(stats[n,m])} distinct ordered columns; '
              f'upper trade-off (C,A): {[(str(x),str(y)) for x,y in hull if x>=start]}')
        if n == 5:
            # Exact support witness for the two non-dominated symmetric points.
            for col in stats[n,m]:
                c_mean, a_mean = sum(col[:n])/n, sum(col[n:])/n
                assert 56*a_mean + 19*c_mean <= 15
        if n == 3:
            print(' figure c:', [(str(f),str(r)) for f,r in symmetric_vertices(hull,Q(7,10),Q(4,5))])
    errors = []
    certificates = []
    def check(result, expected):
        value, residual, gap = result
        errors.append(abs(value-float(expected)))
        certificates.append((residual,gap))
    for vs in [(Q(4,5),Q(1,5)),(Q(1,2),Q(1,2)),(Q(1),Q(1)),(Q(0),Q(0))]:
        for f in (Q(0),Q(3,4),Q(9,10),Q(79,85),Q(19,20),Q(49,50),Q(1)):
            try:
                expected = two_bit_value(vs,f)
            except ValueError:
                continue
            check(reduced_lp(stats[2,2],vs,float(f)),expected)
            check(cell_lp(2,2,vs,float(f)),expected)
    for n,m in systems[1:]:
        for v in (Q(1,2),Q(7,10)):
            vertices = symmetric_vertices(hulls[n,m],v)
            right = vertices[-1][0]
            fs = set(f for f,_ in vertices) | {right*i/12 for i in range(13)}
            for f in fs:
                expected = v*v/4*(1-best_a(hulls[n,m],v-2*(1-f)))
                check(reduced_lp(stats[n,m], [v]*n, float(f)),expected)
            if n==3 and m in (2,3):
                for f in (right, min(right,Q(19,20))):
                    expected = v*v/4*(1-best_a(hulls[n,m],v-2*(1-f)))
                    check(cell_lp(n,m,[v]*n,float(f)),expected)
    check(cell_lp(2,2,[.5,.5],1.,metric='log'), entropy_deficit(.5)/2)
    check(cell_lp(2,2,[.5,.5],0.,metric='log'), entropy_deficit(.5)/2)
    for n in (3,5,7,9):
        c = Q(comb(n-1,(n-1)//2),2**(n-1))
        print(f'odd n={n}, boundary v={c}, rho={c*c*(1-c*c)/4}')
    if max(errors)>TOL:
        raise AssertionError(f'maximum theory/solver discrepancy {max(errors)}')
    print(f'{len(errors)} LP checks; max value error {max(errors):.3g}; '
          f'max primal residual {max(r for r,g in certificates):.3g}; '
          f'max absolute primal-dual gap {max(g for r,g in certificates):.3g}')
    print('one-bit values: ', float(Q(4,425)),float(Q(1,32)),entropy_deficit(.5)/2,float(Q(4,125)))
    physical_benchmarks()
    if plot:
        draw(hulls, english=english)


if __name__ == '__main__':
    from argparse import ArgumentParser
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--english', action='store_true', help='write the English-labelled frontier_en.png')
    parser.add_argument('--no-plot', action='store_true', help='run the numerical checks only')
    args = parser.parse_args()
    main(english=args.english, plot=not args.no_plot)
