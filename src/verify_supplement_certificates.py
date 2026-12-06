"""Finite checks accompanying Sections S3, S6, S7 and S8.

Run with Python 3.11 or later. Only the standard library is used. The script
reports checks to stdout and writes no files. General converses are proved in
the manuscript. All four-bit and Hamming-code computations below use exact
integer or fraction arithmetic.
"""

from fractions import Fraction as Q
from itertools import product
from math import atanh, cosh, exp, isclose, log, log2, sqrt
from random import Random


def asymmetric_primal_and_dual():
    visibilities = (Q(4, 5), Q(1, 5))
    sampler_shares = visibilities
    dual_budget = Q(1, 8)
    bound = Q(1, 25)
    for visibility, share in zip(visibilities, sampler_shares):
        x = visibility / 2
        # Average the two Bernoulli source signs and the announced lottery.
        risk = Q(0)
        for sign in (-1, 1):
            q = Q(1, 2) + x * sign
            hit = (1 + sign) // 2
            miss = Q(1, 2)
            assert share * hit + (1 - share) * miss == q
            risk += (share * (hit - q) ** 2 + (1 - share) * (miss - q) ** 2) / 2
        assert risk == bound
        assert x**2 * (1 / share - 1) == bound
        assert -x**2 / (2 * share**2) + dual_budget == 0
    assert sum(sampler_shares) == 1
    # Evaluate the eight-cell dual by completing the square for each labelled
    # two-bit writing map at that map's unconstrained minimum in the display.
    words = tuple(product((-1, 1), repeat=2))
    dual_values = []
    for mapping in product((0, 1), repeat=4):
        dual = Q(0)
        for j, v in enumerate(visibilities):
            for i, word in enumerate(words):
                cell = [s for s, msg in zip(words, mapping) if msg == mapping[i]]
                posterior_sign = Q(sum(s[j] for s in cell), len(cell))
                display = (1 + posterior_sign) / 2
                q = (1 + v * word[j]) / 2
                cell_multiplier = (1 - v) * word[j] / 8
                dual += (display - q) ** 2 / 8 + cell_multiplier * (q - display)
        dual_values.append(dual)
    assert min(dual_values) == bound
    print('S3  Common dial 1/25. Share-space and original eight-cell duals attained.')


def four_bit_saturation():
    vertices = tuple(product((-1, 1), repeat=4))
    best_a = Q(0)
    fewest_active = 4
    yield_count = 0
    # Exhaust all labelled binary writing tables. Do not assume signed majority.
    for truth_table in range(1 << len(vertices)):
        plus = [s for i, s in enumerate(vertices) if (truth_table >> i) & 1]
        # With 16 source words, b_j is the signed column sum over plus words / 8.
        sums = [sum(s[j] for s in plus) for j in range(4)]
        assert sum(abs(b) for b in sums) <= 12
        if sum(abs(b) for b in sums) != 12:
            continue
        yield_count += 1
        occupied = len(plus)
        a = Q(sum(b * b for b in sums), 4 * occupied * (16 - occupied))
        best_a = max(best_a, a)
        fewest_active = min(fewest_active, sum(b != 0 for b in sums))
    assert best_a == Q(3, 16) and fewest_active == 3
    v = Q(3, 8)
    split = v**2 * (1 - best_a) / 4
    dial = (Q(fewest_active, 4) - v**2) / 4
    assert (split, dial) == (Q(117, 4096), Q(39, 256))
    # Actual signs and displays from every preparation, omission, mask and query.
    for s in vertices:
        for j in range(4):
            mean = split_loss = dial_loss = Q(0)
            q = (1 + v * s[j]) / 2
            for omit in range(4):
                for mask in vertices:
                    total = sum(s[i] * mask[i] for i in range(4) if i != omit)
                    hard = (1 if total > 0 else -1) * mask[j] if j != omit else 0
                    pred = (1 + v * Q(hard, 2)) / 2
                    display = Q(1 + hard, 2)
                    mean += display
                    split_loss += (pred - q) ** 2
                    dial_loss += (display - q) ** 2
            assert (mean / 64, split_loss / 64, dial_loss / 64) == (q, split, dial)
    print(f'S6  All 65,536 labelled tables, {yield_count} saturators, risks {split} and {dial}.')


def hamming_example():
    # Columns of the three-bit parity check are 1 through 7.
    def correct(word):
        syndrome = 0
        for index in range(7):
            if word & (1 << index):
                syndrome ^= index + 1
        return word if not syndrome else word ^ (1 << (syndrome - 1))

    decoded = [correct(word) for word in range(128)]
    assert len(set(decoded)) == 16
    v, x, c = Q(1, 2), Q(1, 4), Q(3, 4)
    for word in range(128):
        for j in range(7):
            truth = 1 if word & (1 << j) else -1
            q = (1 + v * truth) / 2
            law = {sign: 0 for sign in (-1, 1)}
            for mask in range(128):
                reconstructed = decoded[word ^ mask] ^ mask
                law[1 if reconstructed & (1 << j) else -1] += 1
            assert Q(law[-truth], 128) == Q(1, 8)
            split = dial = mean = Q(0)
            for sign, count in law.items():
                prob = Q(count, 128)
                forecast = Q(1, 2) + x * c * sign
                shown = Q(1, 2) + (x / c) * sign
                mean += prob * shown
                split += prob * (forecast - q) ** 2
                dial += prob * (shown - q) ** 2
            assert (mean, split, dial) == (q, Q(7, 256), Q(7, 144))
    print('S7  Exact Hamming (7,4) check for every input, mask and requested coordinate.')


def display_information():
    # Check the tilted-reference bound using random binary-to-display channels.
    # These distributions include channels with unequal output masses.
    rng = Random(6423)
    for _ in range(300):
        n = rng.randrange(2, 11)
        display = [rng.uniform(-0.5, 0.5) for _ in range(n)]
        channels = []
        for _sign in (-1, 1):
            weights = [exp(rng.uniform(-5, 5)) for _ in range(n)]
            channels.append([w / sum(weights) for w in weights])
        info = second = corr = 0.0
        average = [(a + b) / 2 for a, b in zip(*channels)]
        for i, (p_minus, p_plus) in enumerate(zip(*channels)):
            mass = average[i]
            info += (p_minus * log2(p_minus / mass) + p_plus * log2(p_plus / mass)) / 2
            second += mass * display[i] ** 2
            corr += (p_plus - p_minus) * display[i] / 2
        k = sqrt(second)
        theta = atanh(abs(corr) / k) / k
        dual_term = theta * abs(corr) - sum(p * log(cosh(theta * y)) for p, y in zip(average, display))
        scalar_term = theta * abs(corr) - log(cosh(theta * k))
        assert info * log(2) + 1e-12 >= dual_term >= scalar_term - 1e-12
        match = (1 + abs(corr) / k) / 2
        assert isclose(scalar_term / log(2), 1 + match * log2(match) + (1 - match) * log2(1 - match), abs_tol=1e-12)
    print('S7  Independent display-level variational bound, 300 finite channels.')


def bell_phase():
    # Logical bit selects Phi+ or Phi-. Retain logical bit and either mark.
    from cmath import exp as complex_exp

    for phi in (0.0, 0.23, 1.57, 3.19, 4.65):
        phase = complex_exp(1j * phi)
        # amplitudes indexed by (logical bit, first mark, second mark)
        psi = {(a, b, b): (1 if a == 0 else phase * (-1)**b) / 2
               for a, b in product((0, 1), repeat=2)}
        for keep in (1, 2):
            # O_phi,logical tensor Z on the retained mark. The incoherent
            # comparison has no logical off-diagonals and expectation zero.
            expectation = 0j
            for key, amplitude in psi.items():
                a, b, c = key
                target = (1 - a, b, c)
                coefficient = (phase if a == 0 else phase.conjugate()) * (-1)**key[keep]
                expectation += psi[target].conjugate() * coefficient * amplitude
            assert abs(expectation - 1) < 1e-12
    print('S8  Both choices of a single retained Bell mark and five complex phases.')


if __name__ == '__main__':
    asymmetric_primal_and_dual()
    four_bit_saturation()
    hamming_example()
    display_information()
    bell_phase()
    print('All supplementary certificate checks passed.')
