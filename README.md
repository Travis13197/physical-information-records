# Some Thoughts on the Nature of Information: The Observer Is the Creator

**Chuanyang Liu** · National University of Defense Technology, Changsha, China

**Correspondence** · [liuchuanyang13@nudt.edu.cn](mailto:liuchuanyang13@nudt.edu.cn)

[Read the preprint (PDF, 33 pages)](paper/Preprint.pdf) · [Read on GitHub](paper/Preprint.md) · [中文主稿](paper/Manuscript_ZH.pdf) · [Figure and table data](data/README.md) · [Reproduce the results](#reproduce-the-results)

v1 preprint:https://www.alphaxiv.org/abs/2612.nature-information-observer-creator

What does an observer create? A plate exposed to starlight acquires a history. Another observer can measure the image on a copy, but every faithful copy will also preserve a scratch at the star’s position. An independently acquired exposure can reveal the mistake. This paper asks how a source distinction becomes a physical record and how the record can remain evidence after contact with the source ends.

This repository contains the manuscript, complete computational analysis, source data for the figures and tables, and the code for the prospective power calculations. The numerical results are analytic predictions, finite enumerations, optimizations or simulations under stated models. The molecular, thermal and quantum-device experiments are proposed tests.

## What the paper establishes

- **An exact sampler can still lose evidence about the event on the same trial.** A writer sees two independent fair bits and seals one classical bit before learning which coordinate matters. With shared randomness, a reader can reproduce the prescribed event probability for every input and query at half visibility. Its best forecast of the external event has Brier risk **7/32**, compared with **6/32** given both inputs. The difference, **1/32**, is an excess in expected squared loss.
- **A single writer sets the joint sampling and forecasting limits.** For $n$ independent fair bits and at most $m$ classical messages, let $T_j$ be the posterior mean of the requested input sign for a given partition. Its mean magnitude sets the available sampling correlation; its mean square sets the recoverable fraction of sign variance. Both moments must come from the same mixture of partitions. Public sign masks turn an average correlation into an attainable response in every preparation–query cell. At visibilities $(4/5,1/5)$, adding exact sampling to forecasting raises the optimal classical excess from **4/425** to **4/125**, a factor of **3.4**. Using one displayed probability for both jobs costs **1/25**. The denominators, information available to each reader and distinct risk baselines are specified in S1–S3.
- **Pointer agreement and phase evidence answer different questions about a cat box.** In a calibrated branch ensemble, one faithful pointer can identify the branch. For the coherent-versus-mixture procedure label, the same pointer gives no discrimination. With environmental-mark overlap $g$, the meter-only, cat-and-meter, and full-box trace distances are **0, $g/2$, and 1/2**. At $g=1/2$, choosing a measurement after the task and phase tag are disclosed improves equally weighted guessing success from the best early value **0.757694** to **0.8125**. These results specify which systems are accessible before each readout.
- **How the target bit was written changes its reversible reset cost.** The reader’s generated sample and the external event can agree in probability for every preparation while retaining different correlations with the same stored record. For the fair coordinate lottery, resetting the external event bit then costs approximately **$0.281168\,k_{\mathrm B}T$** more on average. A different comparison adds the full source label while holding the external event bit fixed; this saves approximately **$0.065406\,k_{\mathrm B}T$**. Both numbers assume the reversible, isothermal, side-information-preserving protocol in S10.

![Figure 1. Minimum worst-query excess forecast loss versus required worst-cell sampling fidelity, comparing classical and qubit memories and classical message budgets.](paper/figures/frontier_en.png)

**Figure 1.** Each curve uses the same sealed writer for both purposes and permits separate readouts. Its right endpoint is the greatest attainable sampling fidelity under those constraints. The three panels vary the carrier, the number of queried coordinates and the number of allowed messages. [Underlying coordinates](data/panel-values.json) · [Figure 2, common probability dial](paper/figures/common_dial_en.png) · [Figure 3, cat-box readout](paper/figures/cat_information.png)

## 核心洞见

- **观察者创造了有历史的记录。** 一张底片可以忠实保留星光位置，也可能忠实保留一道划痕。曝光日志能把读数追溯到某次观测，只有另一架仪器独立取得的星光才提供了检验原判断的机会。
- **生成正确与预报准确是对同一份记忆的两种检验。** 前者固定制备，平均该制备可能留下的消息；后者固定消息，平均仍与它相容的制备。一比特反例的采样误差为零，最优预报相对全输入仍损失 **1/32**。两个后验矩的联合约束把这个例子推广到有限经典记忆。
- **共识、相位和功各有自己的物理条件。** 复制更多指针可以扩大分支读数的可访问性，相位证据却需要相应的相干控制。热复位还要问究竟擦除哪一个位、控制器持有哪些相关信息。这些操作使“这份记录能为什么作证”成为可检验的问题。[中文网页简介](docs/paper-overview.zh-CN.md)

## Reproduce the results

Use **CPython 3.12**. The release calculations used Python **3.12.8**, NumPy **2.4.3**, SciPy **1.17.1** and Matplotlib **3.10.8**. The input data are small enough to ship with Git. An installed environment can run every scientific check offline on a CPU.

From the repository root, create a virtual environment and activate it with the command for your shell.

```sh
python -m venv .venv
```

| Shell | Activation command |
|---|---|
| Linux or macOS | `source .venv/bin/activate` |
| Windows PowerShell | `.\.venv\Scripts\Activate.ps1` |

```sh
python -m pip install -r requirements.txt
python scripts/check_release.py
python scripts/reproduce.py quick
python scripts/reproduce.py full
```

`check_release.py` uses only the standard library. It checks the shipped files against SHA-256, the local Markdown paths, the bibliography numbering and the manuscript assets. `quick` reconstructs the key entropy/work and display results, runs the finite certificates and checks the fifteen table entries. `full` runs all fifteen scientific programs, derives the four reference datasets and renders the English figures. It stops on any failed assertion or data mismatch. Run Python with assertions enabled.

To concentrate on the three figures, or to include both languages:

```sh
python scripts/reproduce.py figures
python scripts/reproduce.py full --language all
```

Each invocation creates a new `outputs/run-…/` directory containing program logs, regenerated data and `report.json`. Original data and figures stay available for comparison. English rendering uses Matplotlib’s bundled DejaVu Sans. For Chinese labels install Microsoft YaHei, Noto Sans CJK SC, Source Han Sans SC or SimHei. The published Chinese figures used **Microsoft YaHei**. `--strict-pixels` additionally requires the regenerated RGB images to match the bundled rasters exactly. Font files, FreeType and renderer versions affect that check. By default the numeric comparisons always run, and image differences are recorded separately. A GitHub Actions workflow runs the full English replay on pushes and pull requests.

## Find a result

| Question | Paper location | Direct entry point or data |
|---|---|---|
| How do the three readout protocols compare? | Table 1, S1–S5 | [Exact values as CSV](data/table-1.csv) · [Independent table derivation](src/final_math_check.py) |
| What sampling–forecasting pairs are attainable? | Figure 1, S2, S5–S7 | [Partition and LP analysis](src/compute_frontier.py) · [Four-bit, three-message certificate](data/four_bit_three_messages.json) |
| What does using one probability for both purposes cost? | Figure 2, Box 1, S3–S6 | [Common-dial checks](src/verify_common_dial.py) · [Restricted displays and joint entropy](src/check_revision.py) |
| Which part of a cat-box record distinguishes two preparations? | Figure 3, S8–S9 | [Cat-box instruments and readouts](src/verify_cat_information.py) · [Independent panel generator](src/check_figures.py) |
| How are the proposed tests powered? | Prospective protocol materials | [Score distributions, sample sizes and power](data/protocol_power.json) · [Simulation](src/protocol_power.py) · [Design details](docs/protocol-design.zh-CN.md) |
| What is the relation between prediction and reset work? | Thermal probe, S10 | [Explicit joint law and work comparisons](src/check_revision.py) · [Independent interface calculation](src/interface_closure_check.py) |

For the exact schemas, units and column order, see the [data dictionary](data/README.md). The [reproducibility notes](docs/reproducibility.md) map the remaining independent checks, numerical tolerances, figure rendering and manuscript export. The finite-model proofs, asymptotic assumptions and scope of the four-query qubit bounds are in the [technical supplement](paper/Supplementary_Information.md).

## Manuscript editions

| Edition | Read | Edit |
|---|---|---|
| Combined preprint, including S1–S10 and all 59 references | [PDF](paper/Preprint.pdf) · [Markdown](paper/Preprint.md) | [Word](paper/Preprint.docx) |
| English main text, later author-edited reading copy | [PDF](paper/Manuscript_EN.pdf) · [Markdown](paper/Manuscript_EN.md) | [Word](paper/Manuscript_EN.docx) |
| Chinese main text | [PDF](paper/Manuscript_ZH.pdf) · [Markdown](paper/Manuscript_ZH.md) | [Word](paper/Manuscript_ZH.docx) |
| Supporting information, standalone numbering | [PDF](paper/Supplementary_Information.pdf) · [Markdown](paper/Supplementary_Information.md) | [Word](paper/Supplementary_Information.docx) |
| Short perspective, *What Makes a Physical State a Record?* | [PDF](paper/Synopsis.pdf) · [Markdown](paper/Synopsis.md) | [Word](paper/Synopsis.docx) |

The combined preprint is the reference edition for results, page numbers and citations in this repository. The later standalone English copy preserves the author’s revised abstract wording, “the observer is the creator, but the creator of the record,” and its own pagination. Its Markdown reflects that edit. [Paper-page summary](docs/paper-overview.md) · [Reference-by-reference audit, in Chinese](docs/reference-audit.zh-CN.md) · [Panel audit, in Chinese](docs/figure-audit.zh-CN.md)

## Citation, contributions and reuse

**Chuanyang Liu (2026). _Some Thoughts on the Nature of Information: The Observer Is the Creator_.** Use the manuscript title above for this edition. The earlier public alphaXiv essay introduced the record proposal and the two-bit example. [Citation metadata](CITATION.cff) · [Earlier alphaXiv version](https://www.alphaxiv.org/abs/2612.nature-information-observer-creator)

Chuanyang Liu proposed the central ideas, key insights and formulas, conceived the principal experimental designs and their rationale, and devised the structure of the paper. GPT-6.2 Astra wrote the full manuscript, performed the detailed calculations, polished the text, formatted the manuscript and carried out the final reference checks.

No public reuse license has been selected for this distribution. Please contact the corresponding author about permissions. For a numerical discrepancy, identify the manuscript section or figure panel, the reproduction command, the relevant output and the package versions recorded in `report.json`.
