"""Render all seven publication PNGs at 6.5 in. Data: panel-values.json.

    python src/render_figures.py --language all [--pdf]

Requires NumPy and Matplotlib; Chinese needs Microsoft YaHei, Noto Sans CJK SC,
Source Han Sans SC, or SimHei. --pdf also writes vector copies in the output directory.
"""
import argparse
import json
from fractions import Fraction
from pathlib import Path

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib import font_manager, patheffects, text as mpl_text
from matplotlib.lines import Line2D

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
WIDTH = 6.5
HEIGHT = 2.90
DPI = 600
BLUE, ORANGE, TEAL, GRAY = '#194e6e', '#9c4420', '#06735f', '#4b5660'
GRID, FILL = '#dce3e8', '#e3eef4'
SOLID, DASH, DOT, DOT_DASH = '-', (0, (4, 2.1)), (0, (1, 1.9)), (0, (4, 1.5, 1, 1.5))


def localized(zh, en, cn):
    return cn if zh else en


def values(rows):
    return np.array([[float(Fraction(x)) if isinstance(x, str) else float(x) for x in row]
                     for row in rows])


def series(ax, rows, **opts):
    x, y = values(rows).T
    line, = ax.plot(x, y, **opts)
    assert np.array_equal(line.get_xdata(), x) and np.array_equal(line.get_ydata(), y)
    return line


def point(ax, x, y, color, marker, filled=False, size=4.0, edgewidth=.8):
    return series(ax, [(x, y)], linestyle='none', marker=marker, markersize=size,
                  markerfacecolor=color if filled else 'white', markeredgecolor=color,
                  markeredgewidth=edgewidth, zorder=5)


def legend(ax, handles=None, labels=None):
    kwargs = {} if handles is None else dict(handles=handles, labels=labels)
    ax.legend(loc='upper center', bbox_to_anchor=(.5, -.36), handlelength=2.65,
              borderaxespad=0, borderpad=0, labelspacing=.43, handletextpad=.56, **kwargs)


def setup(zh):
    fonts = {f.name for f in font_manager.fontManager.ttflist}
    family = 'DejaVu Sans'
    if zh:
        family = next((name for name in ('Microsoft YaHei', 'Noto Sans CJK SC', 'Source Han Sans SC', 'SimHei')
                       if name in fonts), None)
        if not family:
            raise RuntimeError('Install a Chinese font named in this script before drawing Chinese panels.')
    plt.rcParams.update({'font.family': family, 'mathtext.fontset': 'dejavusans',
                         'axes.unicode_minus': False, 'font.size': 8, 'axes.titlesize': 9,
                         'axes.titleweight': 'semibold', 'axes.labelsize': 8,
                         'axes.spines.top': False, 'axes.spines.right': False,
                         'axes.linewidth': .65, 'axes.edgecolor': '#333c44',
                         'xtick.labelsize': 7.5, 'ytick.labelsize': 7.5,
                         'legend.fontsize': 7.5, 'legend.frameon': False, 'figure.facecolor': 'white',
                         'savefig.facecolor': 'white', 'pdf.fonttype': 42, 'axes.titlepad': 6,
                         'axes.labelpad': 4, 'xtick.major.pad': 3, 'ytick.major.pad': 3,
                         'lines.dash_capstyle': 'butt', 'lines.solid_capstyle': 'butt'})
    fig, axes = plt.subplots(1, 3, figsize=(WIDTH, HEIGHT), dpi=DPI)
    fig.subplots_adjust(left=.095, right=.985, top=.883, bottom=.385, wspace=.53)
    for ax in axes:
        ax.tick_params(length=2.7, width=.65)
        ax.grid(axis='y', color=GRID, linewidth=.45)
        ax.set_axisbelow(True)
    return fig, axes


def frontier(data, zh):
    fig, (a, b, c) = setup(zh)
    L = lambda en, cn: localized(zh, en, cn)
    a.set(xlim=(.896, 1.009), ylim=(.006, .040))
    a.set_title(L('a  Bit and qubit', 'a  比特与量子比特'), loc='left')
    a.set_ylabel(L(r'Brier excess $\rho$', r'Brier 超额 $\rho$'))
    a.set_xticks([.9, .95, 1], ['0.9', '0.95', '1'])
    a.set_yticks([.01, .02, .03, .04], ['0.01', '0.02', '0.03', '0.04'])
    skew = r' $(4/5,1/5)$'
    half = r' $(1/2,1/2)$'
    bit = series(a, data['1a']['bit_skew'], color=BLUE, lw=1.6, label=L('Bit', '经典') + skew)
    either = series(a, data['1a']['bit_or_qubit_half'], color=ORANGE, lw=1.22,
                    ls=DASH, label=L('Bit or qubit', '两种载体') + half)
    qb = series(a, data['1a']['qubit_skew'], color=TEAL, lw=1.15, ls=DOT, zorder=4,
                label=L('Qubit', '量子') + skew)
    # A white halo around the teal dashes keeps both strokes legible where the lines coincide.
    qb.set_path_effects([patheffects.Stroke(linewidth=1.8, foreground='white'), patheffects.Normal()])
    for key, color, marker, size in [('bit_skew', BLUE, 'o', 1.65), ('bit_or_qubit_half', ORANGE, 's', 1.65),
                                      ('qubit_skew', TEAL, 'D', 3.2)]:
        x, y = values([data['1a'][key][-1]])[0]
        point(a, x, y, color, marker, filled=True, size=size, edgewidth=.4)
    gap_pt = a.bbox.height * (4/125 - 1/32) / np.ptp(a.get_ylim()) * 72 / a.figure.dpi
    assert gap_pt > 1.65 + .4, 'Upper markers must not overlap.'
    kink = values([data['1a']['bit_skew'][-2]])[0]
    bit_end = values([data['1a']['bit_skew'][-1]])[0]
    flat = values([data['1a']['bit_or_qubit_half'][-1]])[0, 1]
    annotations = [('4/425', kink, (.930, .0157), BLUE),
                   ('4/125', bit_end, (.987, .0381), BLUE),
                   ('1/32', (.9215, flat), (.929, .0268), ORANGE)]
    for value, xy, pos, color in annotations:
        a.annotate(value, xy, pos, ha='right', va='center', color=color, fontsize=7.5,
                   arrowprops=dict(arrowstyle='-', color=color, lw=.55, shrinkA=2, shrinkB=1))
    legend(a, [bit, qb, either], [bit.get_label(), qb.get_label(), either.get_label()])

    b.set_title(L(r'b  Classical bit, $v=1/2$', r'b  经典比特，$v=1/2$'), loc='left')
    b.set(xlim=(.828, 1.01), ylim=(.039, .058))
    b.set_xticks([.85, .9, .95, 1], ['0.85', '0.9', '0.95', '1'])
    b.set_yticks([.04, .045, .05, .055], ['0.04', '0.045', '0.05', '0.055'])
    b.set_ylabel(L(r'Brier excess $\rho$', r'Brier 超额 $\rho$'))
    c.set_ylabel(L(r'Brier excess $\rho$', r'Brier 超额 $\rho$'))
    c.set_title(L(r'c  3 inputs, $v=0.7$', r'c  三输入位，$v=0.7$'), loc='left')
    c.set(xlim=(.795, 1.006), ylim=(.034, .104))
    c.set_xticks([.8, .9, 1], ['0.8', '0.9', '1'])
    c.set_yticks([.04, .06, .08, .10], ['0.04', '0.06', '0.08', '0.10'])
    styles = [(BLUE, SOLID, 'o'), (ORANGE, DASH, 's'), (TEAL, DOT_DASH, 'D')]
    for ax, panel, symbol in ((b, '1b', 'n'), (c, '1c', 'm')):
        handles, labels = [], []
        for (key, rows), (color, style, marker) in zip(data[panel].items(), styles):
            series(ax, rows, color=color, ls=style, lw=1.45)
            x, y = values([rows[-1]])[0]
            point(ax, x, y, color, marker, filled=(marker == 'o'), size=3.6)
            handles.append(Line2D([], [], color=color, ls=style, lw=1.45, marker=marker,
                                  markersize=3.2, markeredgewidth=.75,
                                  markerfacecolor=color if marker == 'o' else 'white'))
            labels.append(f'${symbol}={key}$')
        legend(ax, handles, labels)
    for ax in (a, b, c):
        ax.set_xlabel(L(r'Min. sampling fidelity $F$', r'最低采样保真度 $F$'))
    return fig


def dials(data, zh):
    fig, (a, b, c) = setup(zh)
    L = lambda en, cn: localized(zh, en, cn)
    common = L('Common dial', '共用刻度')
    split = L('Separate readouts', '分用途读头')
    a.set_title(L('a  Readout options', 'a  读出规则比较'), loc='left')
    a.set_xlabel(L('Readout protocol', '读出协议'))
    a.set(xlim=(-.35, 2.35), ylim=(0, .046))
    a.set_xticks([0, 1, 2], [L('Forecast\nonly', '仅预报'), L('Separate\n$F=1$', '分用途读头\n$F=1$'),
                            L('Common\n$F=1$', '共用刻度\n$F=1$')])
    a.set_yticks([0, .01, .02, .03, .04], ['0', '0.01', '0.02', '0.03', '0.04'])
    a.set_ylabel(L(r'Brier excess $\rho$', r'Brier 超额 $\rho$'))
    h = []
    for key, offset, color, marker in (('bit', -.09, BLUE, 'o'), ('qubit', .09, ORANGE, 's')):
        for i, y in enumerate(data['2a'][key]):
            p = point(a, i + offset, y, color, marker, filled=(key == 'bit'))
        h.append(p)
    legend(a, h, [L('Classical bit', '经典比特'), L('Qubit', '量子比特')])

    b.set_title(L('b  Sampling tolerance', 'b  逐格采样容差'), loc='left')
    b.set(xlim=(-.006, .256), ylim=(0, .071), xlabel=L(r'Worst-cell TV, $\eta$', r'容许逐格 TV，$\eta$'),
          ylabel=L(r'Brier excess $\rho$', r'Brier 超额 $\rho$'))
    b.set_xticks([0, 1/8, 1/4], ['0', '1/8', '1/4'])
    b.set_yticks([0, 1/32, 1/16], ['0', '1/32', '1/16'])
    curve = series(b, data['2b']['analytic_eta_risk'], color=BLUE, lw=1.55)
    dash = series(b, [(0, data['2b']['separate']), (.25, data['2b']['separate'])], color=ORANGE, ls=DASH, lw=1.15)
    dash.set_path_effects([patheffects.Stroke(linewidth=1.65, foreground='white'), patheffects.Normal()])
    for x, y, lp in data['2b']['grid_eta_risk_lp']:
        assert abs(float(Fraction(y)) - lp) < 1e-8
        circle = point(b, x, y, BLUE, 'o', size=3.35)
    legend(b, [curve, dash, circle], [common, split, L('17-level grid LP', '17 档网格 LP')])

    c.set_title(L('c  Odd query counts', 'c  奇数查询的饱和'), loc='left')
    c.set(xlim=(2.6, 9.4), ylim=(-.006, .275), xlabel=L(r'Bits and queries $n$', r'输入位与查询数 $n$'),
          ylabel=L(r'Brier excess at $F=1$', r'$F=1$ 时的 Brier 超额'))
    c.set_xticks([3, 5, 7, 9])
    c.set_yticks([0, .10, .20, .25], ['0', '0.1', '0.2', '0.25'])
    for n, v, both, sep, ratio in data['2c']:
        circle = point(c, n, both, BLUE, 'o', filled=True)
        square = point(c, n, sep, ORANGE, 's')
    limit = c.axhline(.25, color=GRAY, ls=DOT, lw=1.05)
    legend(c, [circle, square, limit], [common, split, L('Common limit 1/4', '共用刻度极限 1/4')])
    return fig


def cat(data, zh, science=False):
    fig, (a, b, c) = setup(zh)
    L = lambda en, cn: localized(zh, en, cn)
    headings = [L('Box access', '猫箱读出端口'), L('Early or late choice', '早读与晚选'), L('Write reversal', '逆转写入')]
    for ax, letter, title in zip((a, b, c), 'ABC' if science else 'abc', headings):
        ax.set_title(f'{letter}  {title}', loc='left')
        ax.set_box_aspect(1)

    g, meter, pair, box = values(data['3a']).T
    a.set(xlim=(-.027, 1.027), ylim=(-.025, .55), xlabel=L(r'Mark overlap $g$', r'标记重叠 $g$'),
          ylabel=L('Trace distance', '迹距离'))
    a.set_xticks([0, .5, 1], ['0', '0.5', '1'])
    a.set_yticks([0, .25, .5], ['0', '0.25', '0.5'])
    for y, color, style, label in ((pair, BLUE, SOLID, L('Cat + meter', '猫与仪表')),
                                   (meter, ORANGE, DASH, L('Meter only', '只读仪表')),
                                   (box, GRAY, DOT, L('Full box', '全箱'))):
        series(a, zip(g, y), color=color, ls=style, lw=1.4, label=label)
    legend(a)

    arc_x, arc_y = values(data['3b']['bias_arc']).T
    b.fill_between(arc_x, 0, arc_y, color=FILL, linewidth=0)
    arc = series(b, data['3b']['bias_arc'], color=BLUE, lw=1.5)
    line = series(b, data['3b']['brier_line'], color=GRAY, ls=DASH, lw=1.3)
    late = point(b, *data['3b']['late'], ORANGE, 'D', size=4.3)
    b.set(xlim=(-.03, 1.075), ylim=(-.03, 1.075),
          xlabel=L('Branch / task optimum', '分支 / 单题最优'),
          ylabel=L('Procedure / task optimum', '制备程序 / 单题最优'))
    b.set_xticks([0, .5, 1], ['0', '0.5', '1'])
    b.set_yticks([0, .5, 1], ['0', '0.5', '1'])
    legend(b, [arc, line, late], [L('Early guessing bias', '早读猜测偏差'),
                                  L('Early Brier gain', '早读 Brier 增益'), L('Late choice', '晚选读出')])

    c.set(xlim=(-.24, 2.24), ylim=(-.045, 1.095), xlabel=L('Operation after writing', '写入后的操作'),
          ylabel=L('Phase contrast', '相位对比度'))
    c.set_xticks([0, 1, 2], [L('Direct', '直接读取'), L('Undo R', '逆转 R'), L('Undo E', '逆转 E')])
    c.set_yticks([0, .25, .5, .75, 1], ['0', '0.25', '0.5', '0.75', '1'])
    h = []
    for row, dx, color, marker in zip(data['3c']['contrast'], [-.071, .071], [BLUE, ORANGE], ['o', 's']):
        for i, y in enumerate(row):
            p = point(c, i + dx, y, color, marker, filled=(marker == 'o'))
        h.append(p)
    legend(c, h, [L('Writes to R', '写入 R'), L('Writes to E', '写入 E')])
    return fig


def check_layout(fig):
    fig.canvas.draw()
    rend = fig.canvas.get_renderer()
    seen = []
    for ax in fig.axes:
        # Annotations have arrow bbox as well as text, both need to fit the canvas.
        labels = [artist for artist in ax.get_children() if isinstance(artist, mpl_text.Text)]
        axis_text = list(ax.xaxis.get_ticklabels()) + list(ax.yaxis.get_ticklabels())
        axis_text += [ax.xaxis.label, ax.yaxis.label]
        for txt in labels + axis_text:
            if txt.get_visible() and txt.get_text():
                assert 7 <= txt.get_fontsize() <= 9, txt.get_text()
                seen.append((txt.get_text(), mpl_text.Text.get_window_extent(txt, rend)))
        leg = ax.get_legend()
        assert all(7 <= txt.get_fontsize() <= 9 for txt in leg.get_texts())
        box = leg.get_window_extent(rend)
        assert box.y1 < ax.get_window_extent(rend).y0
        seen.append(('legend ' + leg.get_texts()[0].get_text(), box))
    for i, (label, box) in enumerate(seen):
        assert 1 <= box.x0 < box.x1 <= fig.bbox.width - 1, (label, box, fig.bbox)
        assert 1 <= box.y0 < box.y1 <= fig.bbox.height - 1, (label, box, fig.bbox)
        for other, rect in seen[:i]:
            assert not box.overlaps(rect), (label, other)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--pdf', action='store_true')
    parser.add_argument('--data', type=Path, default=ROOT / 'data' / 'panel-values.json')
    parser.add_argument('--output-dir', type=Path, default=ROOT / 'outputs' / 'figures')
    parser.add_argument('--language', choices=('en', 'zh', 'all'), default='en')
    args = parser.parse_args()
    data = json.loads(args.data.read_text(encoding='utf-8-sig'))
    jobs = [('frontier_en.png', frontier, False), ('frontier.png', frontier, True),
            ('common_dial_en.png', dials, False), ('common_dial_cn.png', dials, True),
            ('cat_information.png', cat, False), ('cat_information_zh.png', cat, True),
            ('cat_information_science.png', lambda d, z: cat(d, z, science=True), False)]
    args.output_dir.mkdir(parents=True, exist_ok=True)
    for filename, draw, zh in jobs:
        if (args.language == 'en' and zh) or (args.language == 'zh' and not zh):
            continue
        with plt.rc_context():
            fig = draw(data, zh)
            check_layout(fig)
            path = args.output_dir / filename
            fig.savefig(path, dpi=DPI)
            if args.pdf:
                fig.savefig(path.with_suffix('.pdf'))
            plt.close(fig)
            print(path.name)


if __name__ == '__main__':
    main()
