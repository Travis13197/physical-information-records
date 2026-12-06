"""Independent science checks for the preprint. The default suite uses only Python 3.10+.

Add --matrices to check finite-dimensional POVMs and complex purifications
using NumPy. Neither suite imports manuscript code or reads or writes data.
"""
import argparse
import cmath
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import exp, isclose, log, log2, pi, sqrt
from random import Random


def close(observed, expected):
    if not isclose(observed, expected, rel_tol=2e-11, abs_tol=2e-12):
        raise AssertionError((observed, expected))


def dot(left, right):
    return sum(a * b for a, b in zip(left, right))


def unit(vector):
    length = sqrt(dot(vector, vector))
    return tuple(x / length for x in vector)


def even_tie_layer(n):
    """Gray-order enumeration with exact integer sums over all tied majorities."""
    words = list(product((-1, 1), repeat=n))
    ties = [s for s in words if sum(s) == 0]
    tables = 1 << len(ties)
    size = len(words)
    c = F(len(ties), size)
    # Initially the chosen message at every tie is -1. Off ties, take majority.
    values = [1 if sum(s) > 0 else -1 for s in words]
    write_sum = sum(values)
    col = [sum(f * s[i] for s, f in zip(words, values)) for i in range(n)]
    best_num, best_den = 0, 1
    min_active = n
    for counter in range(tables):
        if counter:
            bit = (counter & -counter).bit_length() - 1
            gray = counter ^ (counter >> 1)
            delta = 2 if (gray >> bit) & 1 else -2
            write_sum += delta
            for i in range(n):
                col[i] += delta * ties[bit][i]
        assert min(col) >= 0 and sum(col) == n * len(ties)
        num = sum(b * b for b in col)
        den = n * (size * size - write_sum * write_sum)
        if num * best_den > best_num * den:
            best_num, best_den = num, den
        min_active = min(min_active, sum(b != 0 for b in col))
    a = F(best_num, best_den)
    assert a == n * c**2 / (n - 1) and min_active == n - 1
    sep = c**2 * (1 - a) / 4
    dial = (F(min_active, n) - c**2) / 4
    print(f'even n={n} | tie rules={tables} | c={c} | A={a} | active={min_active} | risks={sep}, {dial}')


def asymmetric_certificate():
    """Direct distribution on all source/record cells, including qubit sign likelihoods."""
    v = (F(4, 5), F(1, 5))
    for quantum, common, shares, expected in (
        (False, True, (F(4, 5), F(1, 5)), F(1, 25)),
        (True, True, (F(4, 5), F(1, 5)), F(1, 25)),
        (False, False, (F(4, 5), F(1, 5)), F(4, 125)),
        (True, False, (F(16, 17), F(1, 17)), F(4, 425)),
    ):
        losses = [0.0, 0.0]
        worst_cell = 0.0
        for s in product((-1, 1), repeat=2):
            for j, (visibility, share) in enumerate(zip(v, shares)):
                q = (1 + visibility * s[j]) / 2
                if quantum:
                    amp = sqrt(share)
                    outcomes = [((1 + z * amp * s[j]) / 2,
                                 (1 + z * visibility / amp) / 2,
                                 (1 + z * visibility * amp) / 2) for z in (-1, 1)]
                else:
                    outcomes = [(share, (1 + s[j]) / 2, q), (1 - share, .5, .5)]
                worst_cell = max(worst_cell, abs(sum(p * y for p, y, _ in outcomes) - q))
                for p, y, forecast in outcomes:
                    report = y if common else forecast
                    losses[j] += p * (report - q)**2 / 4
        close(worst_cell, 0)
        close(max(losses), float(expected))
    # For exact sampling, the two limits t=1/25 require shares at least 4/5 and 1/5.
    t = F(1, 25)
    assert tuple(x*x / (x*x + 4*t) for x in v) == (F(4, 5), F(1, 5))
    print('asymmetric: four direct cellwise constructions, forecasts and reciprocal share bound OK')


def qubit_povm():
    """Readouts from Born probabilities; nonantipodal tetrahedra and SLD-optimal axes."""
    rng = Random(736508)
    tetrahedron = [unit(s) for s in product((-1, 1), repeat=3) if s[0]*s[1]*s[2] == 1]
    max_error = 0.0
    count = 0
    for n in (2, 3, 4, 5):
        words = list(product((-1, 1), repeat=n))
        for shift in (0., .35, .81, .999):
            for _ in range(12):
                states = []
                for _word in words:
                    random_axis = unit(tuple(rng.gauss(0, 1) for _ in range(3)))
                    radius = rng.random() ** (1/3)
                    states.append(tuple((1-shift)*radius*x + (shift if k==2 else 0)
                                        for k, x in enumerate(random_axis)))
                mean = tuple(sum(r[k] for r in states) / len(states) for k in range(3))
                total = 0.
                for j in range(n):
                    b = tuple(sum(s[j]*r[k] for s, r in zip(words, states)) / len(states)
                              for k in range(3))
                    t = dot(mean, b) / (1 - dot(mean, mean))
                    axis = unit(tuple(x+t*m for x, m in zip(b, mean)))
                    optimal = dot(b, b) + t*dot(mean, b)
                    total += optimal
                    for directions in (tetrahedron, [axis, tuple(-i for i in axis)]):
                        moment = 0.
                        for direction in directions:
                            likelihood = [(1+dot(r, direction))/len(directions) for r in states]
                            p = sum(likelihood) / len(words)
                            signed = sum(k*s[j] for k, s in zip(likelihood, words)) / len(words)
                            moment += signed*signed / p
                        assert moment <= optimal + 2e-12
                        if len(directions) == 2:
                            close(moment, optimal)
                            max_error = max(max_error, abs(moment-optimal))
                assert total <= 1+2e-12
                count += 1
    print(f'qubit: {count} ensembles, n=2..5, biased mean and nonprojective POVM, sharp-axis residual {max_error:.2g}')


def four_queries():
    axes = ((1,0,0), (1,0,0), (0,1,0), (0,0,1))
    words = list(product((-1, 1), repeat=4))
    corr = [0.]*4
    for s in words:
        state = unit(tuple(sum(bit*axis[k] for bit, axis in zip(s, axes)) for k in range(3)))
        for j in range(4):
            corr[j] += s[j]*dot(state, axes[j])/len(words)
    f = .75 + sum(corr)/8
    risk = (1-sum(b*b for b in corr)/4)/16
    close(f, .75+(sqrt(6)+sqrt(2))/16)
    close(risk, (1-(1/6+(1/sqrt(6)+1/sqrt(2))**2/4)/2)/16)
    assert f < 431/432 < 1
    print(f'four-qubit-query construction: F={f:.10f}, risk={risk:.10f}, sampling outer={431/432:.10f}')


def tiny_block():
    """All three-bit codebooks with at most two codewords; a finite-boundary counterexample."""
    words = list(range(8))
    def mean_errors(book):
        return F(sum(min((u ^ word).bit_count() for word in book) for u in words), 24)
    e = min(mean_errors(book) for k in (1, 2) for book in combinations(words, k))
    assert e == F(1, 4)
    def h(p):
        return -p*log2(p) - (1-p)*log2(1-p) if 0 < p < 1 else 0.
    def rd_distortion(rate):
        lo, hi = 0., .5
        for _ in range(60):
            mid = (lo + hi)/2
            if h(mid) < 1-rate:
                lo = mid
            else:
                hi = mid
        return (lo+hi)/2
    c = 1-2*rd_distortion(1/3)
    assert 1-2*e < c
    c_half = 1-2*rd_distortion(.5)
    print(f'block: L=3, r=1/3, best e={e}, amplitude=1/2 vs asymptotic {c:.10f}')
    print(f'block: r=v=1/2, limiting excesses {(1-c_half*c_half)/16:.10f}, {(1/(c_half*c_half)-1)/16:.10f}')


def tags_and_routes():
    """Compute classification and probability gains by marginalizing the labelled experiment."""
    def history(axes, g):
        mass = defaultdict(lambda: [0., 0.])
        for axis_id, (weight, x) in enumerate(axes):
            for tag, z, label in product((-1,1), (-1,1), (0,1)):
                p_z = (1+label*tag*z*g*x)/2
                mass[tag, axis_id, z][label] += weight*p_z/4
        accuracy = sum(max(pair) for pair in mass.values())
        brier = sum(p0*p1/(p0+p1) for p0, p1 in mass.values() if p0+p1)
        return accuracy, .25-brier
    tilt, lottery = [(1., 1/sqrt(2))], [(.5, 0.), (.5, 1.)]
    p_tilt, g_tilt = history(tilt, 1)
    p_lottery, g_lottery = history(lottery, 1)
    close(g_lottery-g_tilt, 1/168)
    close(p_tilt-p_lottery, (1/sqrt(2)-.5)/4)
    close(history([(1., 1.)], .5)[1], 1/60)
    # Logical phase times retained-mark Z. Conditional on either computational
    # mark value, the logical state has calibrated phase phi or phi+pi.
    for phi in (0., pi/7, .89, -1.73):
        phase = cmath.exp(1j*phi)
        for keep in (0, 1):
            # Explicit balanced complex state on (logical, mark0, mark1), traced
            # by summing the joint expectation of O_phi x Z on the retained qubit.
            psi = {(0,0,0): .5, (0,1,1): .5, (1,0,0): phase/2, (1,1,1): -phase/2}
            ex = 0j
            for (s,a,b), v in psi.items():
                target = psi[1-s, a, b]
                multiplier = phase if s == 0 else phase.conjugate()
                ex += target.conjugate()*v*multiplier*(-1)**((a,b)[keep])
            close(ex.real, 1.)
            close(ex.imag, 0.)
    g = .5
    prob_correct = .5*(1+(1-g*g)/2)
    full = .5*(1+sqrt(1-((1+g*g)/2)**2))
    close(prob_correct, 11/16)
    print(f'cat: Bell joint witness=1 both fragments, hard difference={p_tilt-p_lottery:.10f}, Brier difference={g_lottery-g_tilt:.10f}, routes={prob_correct:.6f}, {full:.9f}')


def thermodynamics():
    """Enumerate actual and resampled register laws and compute conditional entropies."""
    laws = {'B': defaultdict(lambda: [F(0), F(0)]), 'Y': defaultdict(lambda: [F(0), F(0)])}
    for s in product((0,1), repeat=2):
        for k, j in product((0,1), repeat=2):
            p_b = (1+2*s[j])*F(1,4)
            p_y = F(s[k]) if j==k else F(1,2)
            z = (k, s[k], j)
            for symbol, p in (('B', p_b), ('Y', p_y)):
                for y, weight in enumerate((1-p,p)):
                    laws[symbol][s,z][y] += weight/16
    def entropy_weight(pair):
        return -sum(float(p)*log(float(p/sum(pair))) for p in pair if p)
    savings = []
    for symbol in ('B', 'Y'):
        marginal = defaultdict(lambda: [F(0), F(0)])
        for (_,z), pair in laws[symbol].items():
            for y in (0,1):
                marginal[z][y] += pair[y]
        w_z = sum(entropy_weight(pair) for pair in marginal.values())
        w_uz = sum(entropy_weight(pair) for pair in laws[symbol].values())
        savings.append(w_z-w_uz)
    close(savings[0], .5*(log(2)+.75*log(.75)+.25*log(.25)))
    close(savings[1], 0.)
    wrong_device = 5/8*log((5/8)/.9) + 3/8*log((3/8)/.1)
    print(f'work in kBT: savings B={savings[0]:.10f}, Y={savings[1]:.10f}, mismatch={wrong_device:.10f}')
    kt = log(4)/6
    print(f'switch: kt={kt:.10f}, maximum probability difference={(exp(-2*kt)-exp(-8*kt))/2:.10f}')


def finite_dimension_checks():
    import numpy as np

    rng = np.random.default_rng(908601)

    def gaussian(shape):
        return rng.normal(size=shape) + 1j*rng.normal(size=shape)

    def root_psd(matrix):
        values, axes = np.linalg.eigh(matrix)
        # Discard roundoff on the exact null support of reduced pure states.
        keep = values > 100*np.finfo(float).eps * max(1., np.linalg.norm(matrix, 2))
        return (axes[:, keep]*np.sqrt(values[keep])) @ axes[:, keep].conj().T

    checked = 0
    max_error = 0.
    for k in (1, 2, 3, 5):
        for pure in (False, True):
            for _ in range(8):
                words = np.array(list(product((-1, 1), repeat=3)))
                states = []
                for _word in words:
                    factor = gaussian((k, 1 if pure else k))
                    state = factor @ factor.conj().T
                    states.append(state / np.trace(state))
                embed, _ = np.linalg.qr(gaussian((k+2, k)))
                states = np.array([embed @ s @ embed.conj().T for s in states])
                mean = states.mean(axis=0)
                values, basis = np.linalg.eigh(mean)
                assert np.count_nonzero(values > 1e-12) == k
                basis, values = basis[:, -k:], values[-k:]
                # A positive, nonprojective POVM chosen independently of the code.
                raw = []
                for _out in range(k+2):
                    factor = gaussian((k+2, k+2))
                    raw.append(factor @ factor.conj().T)
                normalize = np.linalg.inv(root_psd(sum(raw)))
                effects = [normalize @ e @ normalize for e in raw]
                close(float(np.linalg.norm(sum(effects)-np.eye(k+2))), 0.)
                budget = 0.
                pair_spectrum = values[:, None] + values[None, :]
                for j in range(3):
                    delta = (words[:, j, None, None]*states).mean(axis=0)
                    reduced = basis.conj().T @ delta @ basis
                    sld = 2*reduced / pair_spectrum
                    a = np.sum(2*np.abs(reduced)**2 / pair_spectrum)
                    _, proj = np.linalg.eigh(sld)
                    axes = basis @ proj
                    optimal = [np.outer(z, z.conj()) for z in axes.T]
                    for group in (effects, optimal):
                        moment = 0.
                        for effect in group:
                            p = np.trace(effect @ mean).real
                            if p > 1e-14:
                                moment += (np.trace(effect @ delta).real)**2 / p
                        assert moment <= a + 2e-12
                        if group is optimal:
                            max_error = max(max_error, abs(moment-a))
                            close(moment, a)
                    budget += a
                projections = [basis.conj().T @ s @ basis for s in states]
                bessel_upper = np.mean([np.sum(2*np.abs(s)**2 / pair_spectrum)
                                        for s in projections]) - 1
                purity_upper = np.mean([np.sum(np.diag(s @ s).real / values)
                                        for s in projections]) - 1
                assert budget <= bessel_upper + 2e-12
                assert bessel_upper <= purity_upper + 2e-12
                assert purity_upper <= k - 1 + 2e-12
                checked += 1
    print(f'arbitrary rank: {checked} complex ensembles, support k=1,2,3,5 embedded in k+2; SLD residual {max_error:.2g}')

    max_error = 0.
    checked = 0
    for visible, hidden in ((1,4), (4,1), (2,2), (2,5), (5,2), (3,4)):
        for _ in range(20):
            a, d = gaussian((visible, hidden)), gaussian((visible, hidden))
            a, d = a/np.linalg.norm(a), d/np.linalg.norm(d)
            cross = a @ d.conj().T
            u, singular, vh = np.linalg.svd(cross)
            cross_norm = singular.sum()
            # Trace out the accessible systems to get both hidden marginals.
            hidden_a, hidden_d = a.T @ a.conj(), d.T @ d.conj()
            fidelity = np.linalg.svd(root_psd(hidden_a) @ root_psd(hidden_d), compute_uv=False).sum()
            polar_unitary = vh.conj().T @ u.conj().T
            overlap = abs(np.vdot(d, polar_unitary @ a))
            max_error = max(max_error, abs(fidelity-cross_norm), abs(overlap-cross_norm))
            close(fidelity, cross_norm)
            close(overlap, cross_norm)
            checked += 1
    a = np.array([[1., 0.], [0., 0.]])
    d = np.array([[0., 0.], [1., 1.]])/sqrt(2)
    hidden_root = np.linalg.svd(root_psd(a.T@a) @ root_psd(d.T@d), compute_uv=False).sum()
    visible_root = np.linalg.svd(root_psd(a@a.T) @ root_psd(d@d.T), compute_uv=False).sum()
    close(hidden_root, 1/sqrt(2))
    close(visible_root, 0)
    print(f'root fidelity: {checked} complex pure pairs, both marginal and polar checks, residual {max_error:.2g}; oriented example={hidden_root:.8f} vs {visible_root:.0f}')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--matrices', action='store_true', help='include additional NumPy checks')
    options = parser.parse_args()
    for dimension in (2, 4, 6):
        even_tie_layer(dimension)
    asymmetric_certificate()
    qubit_povm()
    four_queries()
    tiny_block()
    tags_and_routes()
    thermodynamics()
    if options.matrices:
        finite_dimension_checks()
