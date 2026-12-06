"""Independent numerical checks. python -B check_figures.py > panel-values.json
Uses NumPy and SciPy. Does not import or write the reviewed source package.
All model curves and marker values are recorded in the JSON on stdout.
"""
import json
from fractions import Fraction as Q
from itertools import product
from math import comb, sqrt

import numpy as np
from scipy.optimize import linprog
from scipy.sparse import lil_matrix


def signs(n):
    return np.array(list(product((-1, 1), repeat=n)))


def set_partitions(mask, limit):
    """Select the block containing the first remaining vertex, then recurse."""
    if not mask:
        yield ()
    elif limit == 1:
        yield (mask,)
    else:
        first = mask & -mask
        rest = subset = mask ^ first
        while True:
            for tail in set_partitions(rest ^ subset, limit - 1):
                yield (first | subset,) + tail
            if subset == 0:
                break
            subset = (subset - 1) & rest


def upper_sets(n):
    """Enumerate antichains of minimal plus vertices by incomparability."""
    vertices = range(1 << n)
    incomparable = [sum(1 << j for j in vertices if j > i and (i & j) != i)
                    for i in vertices]
    closures = [sum(1 << j for j in vertices if (i & j) == i) for i in vertices]

    def visit(available, upward):
        yield upward
        while available:
            bit = available & -available
            available ^= bit
            i = bit.bit_length() - 1
            yield from visit(available & incomparable[i], upward | closures[i])

    return visit((1 << len(vertices)) - 1, 0)


def moment_profiles(n, m):
    size = 1 << n
    all_vertices = (1 << size) - 1
    patterns = [sum(1 << i for i in range(size) if i & (1 << j)) for j in range(n)]
    partitions = ((b, all_vertices ^ b) for b in upper_sets(n)) if n == 5 else set_partitions(all_vertices, m)
    moments = {}
    profiles = set()
    for count, blocks in enumerate(partitions, 1):
        C = A = Q(0)
        for block in blocks:
            if not block:
                continue
            if block not in moments:
                k = block.bit_count()
                totals = [2 * (block & p).bit_count() - k for p in patterns]
                moments[block] = (Q(sum(map(abs, totals)), n * size),
                                  Q(sum(t * t for t in totals), n * size * k))
            c, a = moments[block]
            C += c
            A += a
        profiles.add((C, A))
    return profiles, count


def efficient_hull(points):
    # Drop points southeast of an already higher A at at least as much C.
    pareto = []
    best = Q(-1)
    for c, a in sorted(points, reverse=True):
        if a > best:
            pareto.append((c, a))
            best = a
    upper = []
    for c, a in reversed(pareto):
        while len(upper) > 1:
            x0, y0 = upper[-2]
            x1, y1 = upper[-1]
            if (y1 - y0) * (c - x1) > (a - y1) * (x1 - x0):
                break
            upper.pop()
        upper.append((c, a))
    return upper


def exact_frontier(hull, visibility, left):
    w = visibility * visibility / 4
    result = [(left, w * (1 - hull[0][1]))]
    for c, a in hull:
        f = 1 - (visibility - c) / 2
        assert f > left
        result.append((f, w * (1 - a)))
    # Merge a flat extrapolation interval with its only coincident vertex.
    if len(hull) == 1:
        assert result[0][1] == result[1][1]
    return result


def minimax_share(v, eta, carrier, readout):
    # Monotone loss on each share, so the optimum uses shares a and 1-a.
    powers = 1 if carrier == 'bit' else 2
    floors = [max(0, value - 2 * eta) ** powers for value in v]
    lo, hi = floors[0], 1 - floors[1]
    assert lo <= hi

    def component(value, a):
        x = value / 2
        result = x * x * (1 - a)
        demand = max(0, x * (1 - a) - eta)
        if readout == 'common' and demand:
            return result + demand * demand / a if a else float('inf')
        return result

    for _ in range(65):
        mid = (lo + hi) / 2
        if component(v[0], mid) > component(v[1], 1 - mid):
            lo = mid
        else:
            hi = mid
    return max(component(v[0], hi), component(v[1], 1 - hi))


def born_skew(visibility, shares, mode):
    # Opposite outcomes along orthogonal Pauli axes with Bloch amplitudes sqrt(a).
    s = signs(2)
    amplitudes = np.sqrt(shares)
    z = np.array([-1, 1])
    sampled = []
    losses = []
    for j, (v, a) in enumerate(zip(visibility, amplitudes)):
        born = (1 + s[:, j, None] * a * z) / 2
        q = (1 + v * s[:, j]) / 2
        forecast = .5 + z * (v / a if mode == 'common' else v * a) / 2
        sample_probability = forecast if mode == 'common' else .5 + z * min(1, v / a) / 2
        sampled.append(np.max(np.abs(born @ sample_probability - q)))
        losses.append(np.mean(np.sum(born * (forecast - q[:, None]) ** 2, axis=1)))
    return max(sampled), max(losses)


def grid_lp(eta):
    # Direct primal on every preparation–query cell and 17 display levels.
    s = signs(2)
    writers = np.array([(0,) + tail for tail in product((0, 1), repeat=3)])
    level_pairs = np.array(list(product(np.linspace(0, 1, 17), repeat=2)))
    width = len(writers) * len(level_pairs)
    variables = 2 * width + 1
    displays = level_pairs[:, writers].transpose(1, 0, 2).reshape(width, 4)
    eq = lil_matrix((9, variables))
    eq[0, :width] = 1
    for i in range(len(writers)):
        sector = slice(i * len(level_pairs), (i + 1) * len(level_pairs))
        eq[i + 1, sector] = 1
        eq[i + 1, slice(sector.start + width, sector.stop + width)] = -1
    ub = lil_matrix((18, variables))
    bound = []
    for j in range(2):
        d = slice(j * width, (j + 1) * width)
        r = j * 9
        q = .5 + s[:, j] / 4
        ub[r:r + 4, d] = displays.T
        ub[r + 4:r + 8, d] = -displays.T
        ub[r + 8, d] = np.mean((displays - q) ** 2, axis=1)
        ub[r + 8, -1] = -1
        bound += [*(q + eta), *(-q + eta), 0]
    obj = np.zeros(variables)
    obj[-1] = 1
    fit = linprog(obj, A_ub=ub.tocsr(), b_ub=bound, A_eq=eq.tocsr(),
                  b_eq=[1] + [0] * 8, method='highs')
    assert fit.success, fit.message
    return float(fit.fun)


def odd_saturation(n):
    s = signs(n)
    signed_sum = s.sum(axis=1)
    majority = np.sign(signed_sum)
    # Orient each Fourier coefficient nonnegative. Since no sum is zero,
    # a table maximizing E[f sum(s)] is uniquely majority in that orientation.
    c = Q(int(np.abs(signed_sum).sum()), n * len(s))
    assert c == Q(comb(n - 1, (n - 1) // 2), 2 ** (n - 1))
    assert np.all(majority @ s == c * len(s)) and majority.sum() == 0
    T = majority * float(c)
    q = .5 + float(c) * s[:, 0] / 2
    # The sole saturating common dial has values 1 or 0 on the aligned sign.
    common = (1 - c * c) / 4
    split = c * c * common
    assert np.isclose(np.mean((.5 + majority / 2 - q) ** 2), float(common))
    assert np.isclose(np.mean((.5 + float(c) * T / 2 - q) ** 2), float(split))
    return [n, c, common, split, 1 / (c * c)]


def classical_panels():
    systems = [(2, 2), (3, 2), (4, 2), (5, 2), (3, 3), (3, 4)]
    counts = [8, 128, 32768, 7581, 1094, 2795]
    hulls, stats = {}, {}
    for (n, m), expected in zip(systems, counts):
        points, count = moment_profiles(n, m)
        hulls[n, m] = efficient_hull(points)
        stats[f'{n},{m}'] = {'enumerated': count, 'distinct_average_profiles': len(points), 'hull_CA': hulls[n, m]}
        assert count == expected
    assert hulls == {
        (2, 2): [(Q(1, 2), Q(1, 2))],
        (3, 2): [(Q(1, 3), Q(1, 3)), (Q(1, 2), Q(1, 4))],
        (4, 2): [(Q(1, 4), Q(1, 4)), (Q(3, 8), Q(3, 16))],
        (5, 2): [(Q(1, 5), Q(1, 5)), (Q(3, 8), Q(9, 64))],
        (3, 3): [(Q(1, 2), Q(1, 2)), (Q(7, 12), Q(17, 36))],
        (3, 4): [(Q(2, 3), Q(2, 3))],
    }
    skew = [Q(4, 5), Q(1, 5)]
    half = [Q(1, 2), Q(1, 2)]
    w1, w2 = [v * v / 4 for v in skew]
    a0 = w1 / (w1 + w2)
    kink = 1 - (skew[1] - (1 - a0)) / 2
    base = w1 * (1 - a0)
    endpoint = w1 * skew[1]
    classical = lambda f: max(base, w1 * (skew[1] - 2 * (1 - f)))
    for f in np.linspace(.9, 1, 101):
        assert np.isclose(minimax_share(skew, float(1 - f), 'bit', 'separate'), float(classical(f)))
    assert np.allclose(born_skew(skew, [float(a0), float(1 - a0)], 'separate'), [0, float(base)])
    assert np.allclose(born_skew(skew, [.8, .2], 'common'), [0, .04])
    assert np.allclose(born_skew(half, [.5, .5], 'separate'), [0, 1 / 32])
    assert np.isclose(minimax_share(half, 0, 'bit', 'separate'), 1 / 32)
    a = {'bit_skew': [(Q(9, 10), base), (kink, base), (1, endpoint)],
         'qubit_skew': [(Q(9, 10), base), (1, base)],
         'bit_or_qubit_half': [(Q(9, 10), Q(1, 32)), (1, Q(1, 32))]}
    b = {str(n): exact_frontier(hulls[n, 2], Q(1, 2), Q(83, 100)) for n in (3, 4, 5)}
    c = {str(m): exact_frontier(hulls[3, m], Q(7, 10), Q(4, 5)) for m in (2, 3, 4)}
    dial_a = {'bit': [base, endpoint, Q(1, 25)], 'qubit': [base, base, Q(1, 25)]}
    for mode in dial_a:
        opt = [minimax_share(skew, .5, mode, 'separate'),
               minimax_share(skew, 0, mode, 'separate'), minimax_share(skew, 0, mode, 'common')]
        assert np.allclose(opt, np.asarray(dial_a[mode], dtype=float))
    etas = [Q(i, 32) for i in (0, 1, 2, 3, 4, 8)]
    common = lambda eta: Q(1, 32) + 2 * max(0, Q(1, 8) - eta) ** 2
    grid = [(eta, common(eta), grid_lp(float(eta))) for eta in etas]
    for eta, target, lp in grid:
        assert abs(lp - float(target)) < 1e-8
        assert np.isclose(minimax_share(half, float(eta), 'bit', 'common'), float(target))
    dial_b = {'grid_eta_risk_lp': grid, 'separate': Q(1, 32), 'plateau_eta': Q(1, 8),
              'analytic_eta_risk': [(Q(i, 800), common(Q(i, 800))) for i in range(201)]}
    dial_c = [odd_saturation(n) for n in (3, 5, 7, 9)]
    return {'enum': stats, '1a': a, '1b': b, '1c': c, '2a': dial_a, '2b': dial_b, '2c': dial_c}


I = np.eye(2)
X = np.array([[0, 1], [1, 0]])
Z = np.diag([1, -1])


def outer(vec):
    return np.outer(vec, vec.conj())


def three_ports():
    rows = []
    for g in np.linspace(0, 1, 101):
        a = np.eye(8)[0]
        d = g * np.eye(8)[6] + sqrt(1 - g * g) * np.eye(8)[7]
        mix = (outer(a) + outer(d)) / 2
        for phi in (0, .7, np.pi):
            diff = outer((a + np.exp(1j * phi) * d) / sqrt(2)) - mix
            box_axes = diff.reshape(2, 2, 2, 2, 2, 2)
            states = np.einsum('ijkimk->jm', box_axes), np.einsum('ijklmk->ijlm', box_axes).reshape(4, 4), diff
            d_meter, d_cm, d_box = [sum(abs(np.linalg.eigvalsh(state))) / 2 for state in states]
            assert np.allclose([d_meter, d_cm, d_box], [0, g / 2, .5])
        rows.append([float(g), 0, float(g / 2), .5])
    return rows


def binary_scores(states, effects):
    cond = np.array([[np.trace(rho @ e).real for e in effects] for rho in states])
    weights = cond.mean(axis=0)
    posterior = np.divide(cond[0] / 2, weights, out=np.zeros_like(weights), where=weights > 1e-15)
    return np.abs(cond[0] - cond[1]).sum() / 2, np.sum(weights * (posterior - .5) ** 2)


def complementarity(g=.5):
    branch = ((I + Z) / 2, (I - Z) / 2)

    def evaluate(effects):
        bz, gz = binary_scores(branch, effects)
        bh, gh = np.mean([binary_scores(((I + s * g * X) / 2, I / 2), effects) for s in (-1, 1)], axis=0)
        return np.array([bz, bh, gz, gh])

    def project(axis):
        return np.array([(I + axis) / 2, (I - axis) / 2])

    z_only, x_only = project(Z), project(X)
    best = np.array([1, g / 2, 1 / 4, g * g / (4 * (4 - g * g))])
    assert np.allclose(evaluate(z_only) + evaluate(x_only), best)
    bias_arc, brier_line = [], []
    for theta in np.linspace(0, np.pi / 2, 181):
        x, y = np.cos(theta), np.sin(theta)
        raw = evaluate(project(x * Z + y * X))
        assert np.allclose(raw[:2] / best[:2], [x, y])
        assert sum(raw[2:] / best[2:]) <= 1 + 1e-12
        bias_arc.append([float(x), float(y)])
    for weight in np.linspace(0, 1, 101):
        raw = evaluate(np.concatenate((weight * z_only, (1 - weight) * x_only)))
        assert np.allclose(raw[2:] / best[2:], [weight, 1 - weight])
        brier_line.append([float(weight), float(1 - weight)])
    # Interior disk points arise from unsharp effects with a shorter Bloch vector.
    assert np.allclose(evaluate(project(.3 * Z + .4 * X))[:2] / best[:2], [.3, .4])
    return {'bias_arc': bias_arc, 'brier_line': brier_line, 'late': [1, 1],
            'optima_bz_bh_Gz_Gh': best.tolist(),
            'mean_success_early_late': [.5 + sqrt(1 + g * g / 4) / 4, .75 + g / 8]}


def routes(g=.5):
    rot = np.array([[g, -sqrt(1 - g * g)], [sqrt(1 - g * g), g]])
    blank = np.array([1, 0])
    both_blank = np.kron(blank, blank)
    marks = [np.kron(rot, I), np.kron(I, rot)]
    m = (I + X) / 2
    rows, probabilities = [], []
    for write in marks:
        probs_by_arm = []
        for undo in (np.eye(4), marks[0].T, marks[1].T):
            plus_mark = undo @ write @ both_blank
            probs_by_phase = []
            for tag in (-1, 1):
                block = np.stack([both_blank, tag * plus_mark]) / sqrt(2)
                reduced = block @ block.T
                assert np.isclose(np.trace(m @ np.diag(np.diag(reduced))), .5)
                probs_by_phase.append(float(np.trace(m @ reduced)))
            probs_by_arm.append(probs_by_phase)
        probabilities.append(probs_by_arm)
        rows.append([plus - minus for minus, plus in probs_by_arm])
    assert np.allclose(rows, [[g, 1, g * g], [g, g * g, 1]])
    assert np.allclose(np.array(probabilities).mean(axis=-1), .5)
    expected_rows = [[g, 1, g * g], [g, g * g, 1]]
    return {'contrast': expected_rows, 'p_Xplus_for_phase_minus_plus': probabilities,
            'known_tag_route_success_X_only': .5 + (1 - g * g) / 4,
            'known_tag_route_success_all_systems': (1 + sqrt(1 - ((1 + g * g) / 2) ** 2)) / 2}


def panel_values():
    return classical_panels() | {'3a': three_ports(), '3b': complementarity(), '3c': routes()}


if __name__ == '__main__':
    print(json.dumps(panel_values(), default=str, indent=1))
