"""Design pilot for the sealed-record protocol. No observed data are read.

Run from the repository root: python src/protocol_power.py (JSON to stdout).
NumPy and SciPy are the only dependencies. Probability tables are obtained from
source coins and Born laws, not imported manuscript tables. Power is conditional
on the stated ideal alternatives. The fixed-N directional test uses the
one-sided Hoeffding bound for independent scores with predeclared ranges.
"""
from __future__ import annotations
import argparse
from collections import defaultdict
from itertools import product
import json
import math
from pathlib import Path
import platform
import numpy as np
import scipy
from scipy.stats import beta, binom, norm

ALPHA = .005
POWER = .90
MC_REPS = 50_000
SEED = 20261204
Z = norm.ppf(1 - ALPHA)


def add(law, score, probability):
    if probability > 0:
        law[round(float(score), 14)] += probability


def law_items(law):
    points, probs = np.asarray(sorted(law.items()), dtype=float).T
    assert np.isclose(probs.sum(), 1)
    return points, probs / probs.sum()


def paired_bit_law(case):
    """Distribution of (worse report - better report) in observed Brier loss."""
    law = defaultdict(float)
    n = 3 if case == 'majority' else 2
    for u in product((0, 1), repeat=n):
        if case == 'asymmetric':
            # Common uniform coordinate seed, nested hits on predeclared worst j=1.
            # Below 4/5 both retain bit 1; above 16/17 neither; in between only B.
            p = .1 + .8 * u[0]
            readouts = [(p, p, 4/5), (.5, p, 16/17 - 4/5), (.5, .5, 1/17)]
            jobs = [(p, readouts, 1)]
        else:
            jobs = []
            for j in range(n):
                if case == 'majority':
                    p = .25 + .5 * u[j]
                    readouts = []
                    for mask in product((0, 1), repeat=n):
                        maj = int(sum(x ^ r for x, r in zip(u, mask)) > n/2) ^ mask[j]
                        readouts.append((maj, .375 + .25 * maj, 2**(-n)))
                else:
                    flip = (1/8, 3/8)[j] if case == 'switching' else 1/4
                    p = flip + (1 - 2*flip) * u[j]
                    readouts = [(u[j], p, .5), (.5, .5, .5)]
                jobs.append((p, readouts, 1/n))
        for p, readouts, job_mass in jobs:
            for a, b, report_mass in readouts:
                for y, event_mass in [(0, 1-p), (1, p)]:
                    add(law, (a-y)**2 - (b-y)**2,
                        job_mass * 2**(-n) * report_mass * event_mass)
    return law


def double_referee():
    """A and B here are score formulas for the SAME tuple (D,y1,y2)."""
    law = defaultdict(float)
    for u, v, k, j in product((0, 1), repeat=4):
        p = .25 + .5 * (u, v)[j]
        d = p if j == k else .5
        for b1, b2 in product((0, 1), repeat=2):
            mass = (p if b1 else 1-p) * (p if b2 else 1-p) / 16
            add(law, (d-b1)**2 - (d-b1)*(d-b2), mass)
    return law


def cat_history(instrument, hard=False):
    """Use actual label, tag and outcome joint masses; retain axis choice in transcript."""
    axes = [(1, 1/math.sqrt(2))] if instrument == 'tilt' else [(.5, 1.), (.5, 0.)]
    law = defaultdict(float)
    for axis_mass, x in axes:
        for tag, label, outcome in product((-1, 1), (0, 1), (-1, 1)):
            conditional = (1 + label * tag * outcome * x) / 2
            p = (1 + tag * outcome * x) / (2 + tag * outcome * x)
            if hard:
                # A fresh fair guess for posterior ties.
                correct = .5 if p == .5 else float((p > .5) == label)
                add(law, 1., .25 * axis_mass * conditional * correct)
                add(law, 0., .25 * axis_mass * conditional * (1 - correct))
            else:
                add(law, (label - p)**2, .25 * axis_mass * conditional)
    return law


def bernoulli(p):
    return {0.: 1-p, 1.: p}


def draw_means(law, n, rng):
    points, mass = law_items(law)
    counts = rng.multinomial(n, mass, size=MC_REPS)
    return (counts @ points) / n


def exact_cp(k, n, alpha):
    return [float(beta.ppf(alpha/2, k, n-k+1)) if k else 0.,
            float(beta.ppf(1-alpha/2, k+1, n-k)) if k < n else 1.]


def design(key, law, expected, rng, *, other=None, unit, cells, multiplier=1):
    laws = [law] if other is None else [law, other]
    probabilities = [law_items(x) for x in laws]
    means = [float(x @ p) for x, p in probabilities]
    diff = means[0] if other is None else means[0] - means[1]
    assert abs(diff - expected) < 1e-12, (key, diff, expected)
    variance = sum(float(((x - m)**2) @ p) for (x,p), m in zip(probabilities, means))
    wald = math.ceil((Z + norm.ppf(POWER))**2 * variance / diff**2)
    # Bounds are algebraic bounds on these locked readouts for every binary label.
    # BOTH unpaired-arm losses/accuracy indicators use [0,1], including outcomes
    # of zero ideal Born probability. The paired ranges follow directly from the d's.
    declared = {'asymmetric_j1':(-.56,.24), 'half':(-1/16,7/16),
                'majority':(-9/64,39/64), 'duplicated_referee':(0,3/4),
                'switching':(-9/64,39/64)}
    limits = [declared[key]] if other is None else [(0.,1.), (0.,1.)]
    assert all(v.min() >= lo-1e-12 and v.max() <= hi+1e-12
               for (v,_),(lo,hi) in zip(probabilities, limits))
    width2 = sum((hi-lo)**2 for lo,hi in limits)
    c = math.sqrt(math.log(1/ALPHA)*width2/2)
    n_bound = math.ceil(((c + norm.ppf(POWER)*math.sqrt(variance)) / diff)**2)
    n = 64 * math.ceil(max(256, 1.25 * n_bound) / 64)
    a = draw_means(law, n, rng)
    if other is not None:
        a -= draw_means(other, n, rng)
    successes = int((a > c/math.sqrt(n)).sum())
    return dict(id=key, unit=unit, design='paired' if len(laws)==1 else 'independent_equal_arms',
                count_per_population=n, n_wald=wald, n_bound_pre_cushion=n_bound,
                declared_score_limits=limits, one_sided_radius=c/math.sqrt(n),
                cells_per_population=cells,
                expected_per_cell_per_population=n/cells, total_scored=n*len(laws),
                expected_total_preparations=n*len(laws)*multiplier,
                contrast=diff, variance_factor=variance, mean_by_population=means,
                theoretical_support=[[[float(x),float(p)] for x,p in zip(v,w)]
                                     for v,w in probabilities],
                power_mc=successes/MC_REPS, power_mc_cp95=exact_cp(successes, MC_REPS, .05))


def reliability_plan():
    # One calibration module, independent IID trajectories and random cell counts.
    # Two fixed independent boards: each has 8 (u,j) and 6 (j,D) cells.
    family = 28
    a = .005 / family
    eps = .05
    # Invert exact binomial tails for a fixed cell count, including endpoint bins.
    def pass_prob(n, reference, truth):
        # CP interval wholly inside the open equivalence band <=> inverse binomial tails.
        lower_target = max(0., reference - eps)
        upper_target = min(1., reference + eps)
        k_low = 0 if reference < eps else int(binom.isf(a/2, n, lower_target)) + 1
        k_hi = n if reference > 1-eps else int(binom.ppf(a/2, n, upper_target)) - 1
        if k_low > k_hi:
            return 0.
        if k_low > n * truth:
            return float(binom.sf(k_low-1, n, truth) - binom.sf(k_hi, n, truth))
        return float(binom.cdf(k_hi, n, truth) - binom.cdf(k_low-1, n, truth))
    minimum = 4_000
    p_half = pass_prob(minimum, .5, .5)
    p_q = pass_prob(minimum, .25, .25)
    # Predeclared fixed N; do not collect until a favorable observation count appears.
    total = 40_000
    low_count_bound = family*binom.cdf(minimum-1, total, 1/8)
    return dict(family_alpha=.005, family_size=family, individual_two_sided_alpha=a,
                equivalence_margin=eps, minimum_realized_cell_count=minimum,
                fixed_trials_per_board=total, fixed_total_trials=2*total, ideal_min_cell_probability=.125,
                union_bound_probability_any_under_min=float(low_count_bound),
                exact_reference_pass_prob_at_half=p_half, exact_reference_pass_prob_at_quarter=p_q,
                opposite_endpoint_false_pass=pass_prob(minimum, 1., .75),
                cp_example_3000_of_4000=exact_cp(3000,4000,a))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--json', type=Path, help='optional output; default prints JSON')
    ns = parser.parse_args()
    rng = np.random.default_rng(SEED)
    def run(name, law, delta, **kwargs):
        return design(name, law, delta, rng, **kwargs)
    half, triple = paired_bit_law('half'), paired_bit_law('majority')
    p_early = .5 + math.sqrt(1+.25**2)/4  # g=1/2, equal prior over tasks
    rows = [
        run('asymmetric_j1', paired_bit_law('asymmetric'), 4/125-4/425, unit='one preparation and shared external event, preselected j=1', cells=4),
        run('half', half, 1/16-1/32, unit='one paired trial, random j', cells=8),
        run('majority', triple, 3/16-3/64, unit='one paired trial, random j', cells=24),
        run('history_brier_g1', cat_history('tilt'), 1/24-1/28,
            other=cat_history('lottery'), unit='one independent history preparation per arm', cells=4, multiplier=2),
        run('history_hard_g1', cat_history('tilt',True), (1/math.sqrt(2)-.5)/4,
            other=cat_history('lottery',True), unit='same history preparations as history_brier_g1 (minimum standalone N)', cells=4, multiplier=2),
        run('hard_early_late_g_half', bernoulli(13/16), 13/16-p_early, other=bernoulli(p_early),
            unit='one independent preparation per arm with random task', cells=8),
        run('duplicated_referee', double_referee(), 3/16, unit='one paired triplet (D,B1,B2)', cells=8),
        run('switching', paired_bit_law('switching'), 5/128, unit='one independent two-stream trajectory with late random j', cells=8)]
    out=dict(status='model_design_only_no_observations', seed=SEED, mc_repetitions=MC_REPS,
             alpha_one_sided=ALPHA, target_power=POWER, python=platform.python_version(),
             numpy=np.__version__, scipy=scipy.__version__, rows=rows,
             reliability=reliability_plan())
    data=json.dumps(out, ensure_ascii=False, indent=2, allow_nan=False)+'\n'
    if ns.json:
        ns.json.write_text(data, encoding='utf-8')
    else:
        print(data, end='')

if __name__ == '__main__':
    main()
