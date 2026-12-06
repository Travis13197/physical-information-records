"""Reproduce the finite checks in the v2 planning paper.

Run `python verify_common_dial.py`; add `--plot` to redraw the diagnostic PNG in outputs/diagnostics/. Requires NumPy, SciPy and (for plotting) Matplotlib. The grid LP below
imposes the constraints on each input and query; the resource converse in the
paper is independent of that grid. Every result is derived from a finite model.
"""
from argparse import ArgumentParser
from fractions import Fraction
from itertools import product
from math import comb, log, sqrt
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.optimize import linprog, minimize_scalar

ATOL = 1e-8
OUTPUT = Path(__file__).resolve().parents[1] / 'outputs' / 'diagnostics' / 'common_dial_cn.png'
PAULI = np.array([[[0,1],[1,0]], [[1,0],[0,-1]], [[0,-1j],[1j,0]]])


def common_dial_grid(visibility, tolerance, levels, calibration_tolerance=None):
    """Exact LP on the supplied dial grid; a different rule for each query
    is allowed, with the same marginal distribution of writing tables.
    A pair of dial values covers both message symbols for that writer/query.
    """
    n = len(visibility)
    words = np.array(list(product((-1, 1), repeat=n)))
    writers = [(0,) + f for f in product((0,1), repeat=len(words)-1)]
    levels = np.unique(levels)
    dials = np.array(list(product(levels, repeat=2)))
    nf, nd = len(writers), len(dials)
    size = nf + n*nf*nd + 1
    target = (1 + words*np.asarray(visibility))/2
    eq = sparse.lil_matrix((1+n*nf, size))
    eq[0, :nf] = 1
    cells = n*len(words)
    extra = 0
    if calibration_tolerance is not None:
        delta = np.broadcast_to(calibration_tolerance, (n,))
        extra = 2*n*len(levels)
    first_calibration = 2*cells+n
    ub = sparse.lil_matrix((first_calibration+extra, size))
    ub[2*cells:first_calibration, -1] = -1
    for j in range(n):
        for i, writer in enumerate(writers):
            first = nf + (j*nf+i)*nd
            sl = slice(first, first+nd)
            eq[1+j*nf+i, i] = -1
            eq[1+j*nf+i, sl] = 1
            displays = dials[:, writer]
            for u in range(len(words)):
                cell = j*len(words)+u
                ub[cell, sl] = displays[:,u]
                ub[cells+cell, sl] = -displays[:,u]
            ub[2*cells+j, sl] = np.mean((displays-target[:,j])**2, axis=1)
            if calibration_tolerance is not None:
                # Multiply a conditional reliability constraint by the mass of
                # the display group. Empty levels impose the identity 0 <= 0.
                for k, level in enumerate(levels):
                    shown = (displays == level)
                    signed = np.mean(shown*(target[:,j]-level), axis=1)
                    allowance = delta[j]*np.mean(shown, axis=1)
                    row = first_calibration + 2*(j*len(levels)+k)
                    ub[row, sl] = signed-allowance
                    ub[row+1, sl] = -signed-allowance
    permitted = np.broadcast_to(tolerance, (n,))[:,None]
    result = linprog(np.r_[np.zeros(size-1),1.], A_eq=eq.tocsr(),
                     b_eq=np.r_[1.,np.zeros(n*nf)], A_ub=ub.tocsr(),
                     b_ub=np.r_[(target.T+permitted).ravel(),(-target.T+permitted).ravel(),np.zeros(n+extra)],
                     bounds=(0,None), method='highs')
    if result.status == 2:
        return None
    if not result.success:
        raise RuntimeError(result.message)
    return result.fun


def share_cost(v, a, tolerance):
    if a <= 0:
        return v*v/4 if tolerance >= v/2 else np.inf
    residual = max(v*(1-a)/2-tolerance, 0.)
    return v*v*(1-a)/4 + residual**2/a


def optimal_shares_two(v, tolerance, quantum):
    lower = np.maximum(np.asarray(v)-2*tolerance, 0.)
    if quantum:
        lower = lower**2
    lo, hi = lower[0], 1-lower[1]
    if lo > hi+1e-13:
        return None
    def cost(a):
        return max(share_cost(v[0],a,tolerance), share_cost(v[1],1-a,tolerance))
    if hi-lo > 1e-13:
        optimum = minimize_scalar(cost, bounds=(lo,hi), method='bounded', options={'xatol':1e-14})
        if not optimum.success:
            raise RuntimeError(optimum.message)
        a = min([lo,hi,optimum.x], key=cost)
    else:
        a = lo
    return np.array([a,1-a]), cost(a)


def check_born(visibility, allocations, tolerance, reference):
    """Construct the density matrix and measure its Pauli operators directly."""
    v = np.asarray(visibility)
    a = np.asarray(allocations)
    amplitude = np.sqrt(a)
    displacement = np.zeros(len(v))
    np.divide(v/2-tolerance, amplitude, where=a>0, out=displacement)
    displacement = np.maximum(v*amplitude/2, displacement)
    assert displacement.max() <= .5+ATOL
    costs = []
    for word in product((-1,1), repeat=len(v)):
        state = (np.eye(2) + sum(z*k*axis for z,k,axis in zip(word,amplitude,PAULI)))/2
        assert np.linalg.eigvalsh(state).min() >= -1e-12
        plus = np.array([np.trace(state@(np.eye(2)+axis)/2).real for axis in PAULI[:len(v)]])
        goal = (1+v*word)/2
        mean_display = .5 + (2*plus-1)*displacement
        assert np.max(abs(mean_display-goal)) <= tolerance+ATOL
        costs.append(plus*(.5+displacement-goal)**2+(1-plus)*(.5-displacement-goal)**2)
    assert abs(np.max(np.mean(costs,axis=0))-reference) < ATOL


def heterogeneous_checks():
    count = feasible = q_feasible = 0
    max_difference = 0.
    for v in ((.8,.2),(.65,.25),(.99,.25),(.6,.6),(.9,.7),(.4,.85),(.9,0.),(.2,.1),(.5,.5)):
        for tolerance in (0.,.025,.08,.125,.2,.3):
            count += 1
            classical = optimal_shares_two(v,tolerance,False)
            if classical is None:
                assert common_dial_grid(v,tolerance,np.linspace(0,1,5)) is None
            else:
                feasible += 1
                allocation, bound = classical
                # Include the analytically attainable levels; do not infer a
                # continuous converse from agreement on a finite grid.
                levels = [0.,.2,.4,.5,.6,.8,1.]
                for a, vi in zip(allocation,v):
                    if a>0:
                        shift = min(.5,max(vi/2,(vi/2-tolerance)/a))
                        levels.extend([.5-shift,.5+shift])
                value = common_dial_grid(v,tolerance,np.unique(levels))
                assert value is not None and abs(value-bound) < ATOL
                max_difference = max(max_difference,abs(value-bound))
            quantum = optimal_shares_two(v,tolerance,True)
            if quantum is not None:
                q_feasible += 1
                allocation, bound = quantum
                check_born(v,allocation,tolerance,bound)
    print(f'{count} two-query cases: {feasible} feasible classical grid LPs, '
          f'{count-feasible} infeasible; {q_feasible} feasible Born constructions; '
          f'maximum classical value discrepancy {max_difference:.3g}')


def odd_saturation_checks():
    for n in (3,5,7,9):
        words = np.array(list(product((-1,1), repeat=n)))
        c = Fraction(comb(n-1,(n-1)//2),2**(n-1))
        v = float(c)
        risks = []
        for word in words:
            # The public mask runs through all words for each fixed input.
            sign = words*np.sign((words*word).sum(axis=1))[:,None]
            assert np.allclose(sign.mean(axis=0),v*word)
            target = (1+v*word)/2
            common = (1+sign)/2
            separate = (1+v*v*sign)/2
            risks.append([np.mean((common-target)**2,axis=0),np.mean((separate-target)**2,axis=0)])
        common, separate = (1-c*c)/4, c*c*(1-c*c)/4
        assert np.allclose(np.mean(risks,axis=0),np.array([[float(common)],[float(separate)]]))
        print(f'n={n}, v={c}: common {common}, separate {separate}, ratio {common/separate}')


def calibration_and_single_query_checks():
    """Check per-display reliability, then a single-query, three-state source."""
    count = 0
    for tol in (0., 1/32, 1/16, 3/32, 1/8, 1/4):
        threshold = max(0.,.25-2*tol)
        levels = np.linspace(0,1,17)
        for delta in {threshold, threshold+1/64, max(0.,threshold-1/64)}:
            val = common_dial_grid([.5,.5],tol,levels,delta)
            if delta < threshold:
                assert val is None
            else:
                assert val is not None and abs(val-(1/32+2*max(0.,1/8-tol)**2)) < ATOL
            count += 1
    for v, delta, expected in [((.8,.2),(.1,.4),.04), ((.8,.2),(.1,.39),None),
                               ((.6,.2),(.1,.3),.03), ((.6,.2),(.09,.29),None)]:
        val = common_dial_grid(v,0.,[0.,.1,.5,.9,1.],delta)
        assert (val is None and expected is None) or (val is not None and expected is not None and abs(val-expected)<ATOL)
        count += 1

    for a in (0.1,0.25,1/3,0.5):
        targets = np.array([0.,a,1.])
        conditional_samples, separate_cost, common_cost = [], [], []
        for writer in product((0,1), repeat=3):
            labels = np.asarray(writer)
            forecast = np.empty(3)
            for label in set(writer):
                mask = labels == label
                forecast[mask] = targets[mask].mean()
            for decoder in product((0,1), repeat=2):
                dial = np.asarray(decoder)[labels]
                conditional_samples.append(dial)
                separate_cost.append(np.mean((forecast-targets)**2))
                common_cost.append(np.mean((dial-targets)**2))
        constraints = np.vstack((np.ones(32), np.asarray(conditional_samples).T))
        assert abs(min(separate_cost)-a*a/6) < ATOL
        for costs, expected in [(separate_cost, a*(1-a)/6), (common_cost, a*(1-a)/3)]:
            fit = linprog(costs, A_eq=constraints, b_eq=np.r_[1.,targets], bounds=(0,None), method='highs')
            assert fit.success and abs(fit.fun-expected) < ATOL
    print(f'{count} two-audit tolerances verified; four three-state sources reproduced via 32 protocols each.')


def other_controls():
    for v, tol, levels, reference in [(.5,0.,np.linspace(0,1,5),3/16),
                                       (1/3,0.,np.linspace(0,1,7),1/18),
                                       (.5,1/8,np.linspace(0,1,9),3/64),
                                       (.75,0.,np.linspace(0,1,5),None)]:
        val = common_dial_grid([v]*3,tol,levels)
        assert (val is None and reference is None) or (val is not None and reference is not None and abs(val-reference)<ATOL)
    for n, v, tol in [(2,.5,0),(2,.5,.125),(2,.7,0),(3,.5,0),(3,.5,.125),
                       (3,1/3,0),(3,1/sqrt(3),0),(3,0.,0)]:
        bound = v*v*(1-1/n)/4+n*max(0,v*(1-1/n)/2-tol)**2
        check_born([v]*n,[1/n]*n,tol,bound)
    for p, dial in product((Fraction(1,4),Fraction(3,4)),(Fraction(0),Fraction(1,2),Fraction(1))):
        two = sum((dial-b1)*(dial-b2)*(p if b1 else 1-p)*(p if b2 else 1-p)
                  for b1,b2 in product((0,1),repeat=2))
        copy = p*(dial-1)**2+(1-p)*dial**2
        assert two==(dial-p)**2 and copy-two==p*(1-p)
    # Finite-logit reset control at n=3 saturation.
    clip = .1
    p_true = (1+.5**2)/2
    cross = -p_true*log(1-clip)-(1-p_true)*log(clip)
    entropy = -p_true*log(p_true)-(1-p_true)*log(1-p_true)
    assert abs((cross-entropy)-.2677564940009265) < 1e-12
    print('Three-query cell LPs, eight symmetric Born checks, twin-referee and logit controls passed.')


def draw_figure(english=False):
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from matplotlib import font_manager

    fonts = {font.name for font in font_manager.fontManager.ttflist}
    chinese_font = next((f for f in ('SimHei','Microsoft YaHei','DengXian') if f in fonts), None)
    if english:
        chinese_font = None
    def label(chinese, english):
        return chinese if chinese_font else english

    plt.rcParams.update({'font.family': chinese_font or 'DejaVu Sans', 'axes.spines.top': False,
                         'axes.spines.right': False, 'axes.unicode_minus': False, 'font.size': 8,
                         'axes.labelsize': 8, 'axes.titlesize': 9, 'savefig.facecolor': 'white'})
    fig, axes = plt.subplots(1, 3, figsize=(10.1,3.65), gridspec_kw={'wspace': .43})
    navy, orange, gray = '#194e6b', '#a24b21', '#465661'
    risk_label = label('最优最坏查询 Brier 超额', 'Optimal worst-query Brier excess')
    common = label('共用刻度', 'Common dial')
    separate = label('独立刻度', 'Separate dials')

    ax = axes[0]
    ax.set_title(label('a   两个查询的读出条件', 'a   Two queries, three readout conditions'), loc='left', pad=11)
    positions = np.array([0,1,2])
    ax.plot(positions-.055, [4/425,4/125,1/25], 'o', ms=6, color=navy, label=label('经典比特','Bit'))
    ax.plot(positions+.055, [4/425,4/425,1/25], 's', ms=6, markerfacecolor='white',
            markeredgewidth=1.2, color=orange, label=label('量子比特','Qubit'))
    categories = ['只做预报','同一写入\n两个刻度','同一写入\n一个刻度'] if chinese_font else ['Forecast','One writer\ntwo dials','One writer\none dial']
    ax.set_xticks(positions, categories)
    ax.set(xlim=(-.35,2.35), ylim=(0,.046), yticks=[0,.01,.02,.03,.04], ylabel=risk_label)

    ax = axes[1]
    ax.set_title(label('b   放宽逐格采样容差', 'b   Cellwise sampling tolerance'), loc='left', pad=11)
    eta = np.linspace(0,.25,201)
    ax.plot(eta, 1/32+2*np.maximum(0,1/8-eta)**2, color=navy, lw=1.6, label=common)
    ax.plot(eta, np.full_like(eta,1/32), '--', color=orange, lw=1.6, label=separate)
    grid = np.array([0,1/32,1/16,3/32,1/8,1/4])
    grid_costs = [common_dial_grid([.5,.5], tol, np.linspace(0,1,17)) for tol in grid]
    assert np.allclose(grid_costs,1/32+2*np.maximum(0,1/8-grid)**2)
    ax.scatter(grid, grid_costs, facecolors='white', edgecolors=navy, s=16, zorder=3)
    ax.set(xlim=(-.006,.256), ylim=(0,.071), ylabel=risk_label, xlabel=label('允许的最大逐格总变差','Permitted worst-cell TV'))
    ax.set_xticks([0,1/8,1/4], ['0','1/8','1/4'])
    ax.set_yticks([0,1/32,1/16], ['0','1/32','1/16'])

    ax = axes[2]
    ax.set_title(label('c   奇数个查询的饱和代价', 'c   Saturation at odd query counts'), loc='left', pad=11)
    numbers = np.array([3,5,7,9])
    vis = np.array([comb(int(n-1),int((n-1)//2))/2**int(n-1) for n in numbers])
    ax.plot(numbers, (1-vis**2)/4, 'o', color=navy, ms=5.5, label=common)
    ax.plot(numbers, vis**2*(1-vis**2)/4, 's', color=orange, ms=5.5, markerfacecolor='white', label=separate)
    ax.axhline(.25, color=gray, ls=':', lw=.9)
    ax.set(xlim=(2.6,9.4), ylim=(-.006,.275), xticks=numbers, yticks=[0,.05,.10,.15,.20,.25],
           xlabel=label('独立输入位与查询数 n','Input bits and queries, n'),
           ylabel=label('精确采样时的 Brier 超额','Brier excess at exact sampling'))
    for ax in axes:
        ax.set_box_aspect(1)
        ax.tick_params(length=3)
        ax.grid(False)
        ax.legend(loc='center', bbox_to_anchor=(.48,-.30), ncol=2, frameon=False, fontsize=7)
    fig.subplots_adjust(left=.072, right=.985, top=.86, bottom=.29)
    output = OUTPUT.with_name('common_dial_en.png') if english else OUTPUT
    output.parent.mkdir(parents=True, exist_ok=True)
    fig.savefig(output, dpi=350)
    plt.close(fig)


if __name__ == '__main__':
    parser = ArgumentParser(description=__doc__)
    parser.add_argument('--plot', action='store_true', help='also regenerate the planning figure')
    parser.add_argument('--english', action='store_true', help='label the requested plot in English')
    args = parser.parse_args()
    heterogeneous_checks()
    odd_saturation_checks()
    other_controls()
    calibration_and_single_query_checks()
    if args.plot:
        draw_figure(english=args.english)
