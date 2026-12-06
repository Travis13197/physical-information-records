# Reproducibility and scope

The combined [paper](../paper/Preprint.md) specifies the preparations, admissible writers, measurements, reference events and losses. This guide identifies the calculations that can be repeated on a fresh checkout. No API key, GPU or network service is used by the scientific programs.

## A compact reconstruction of the separation

Let a fair public coin choose which of two fair independent bits to store. Reveal a fair coordinate query after sealing. On a hit, the sampling reader returns the stored bit; on a miss it tosses a fresh fair coin. At visibility $v=1/2$, this reproduces the target Bernoulli law in all eight input–query cells. The forecast reader reports $1/4$ or $3/4$ on a hit and $1/2$ on a miss. The resulting mean Brier risk is $7/32$; access to the full input gives $6/32$. The excess log loss is approximately $0.09436094$ bit per forecast. This separates conditional sampling from retention of same-trial evidence and gives a baseline for the larger frontier.

For the thermal comparison let $Z$ include the stored message, public seed and query, $B$ the external event bit and $Y$ the replacement. At exact conditional sampling with the stated independent noise sources,

$$
H(B\mid Z)-H(Y\mid Z)=I(B;U\mid Z)+I(Y;Z\mid U,J).
$$

In this lottery the entropies on the left are approximately 0.90563906 and 0.50000000 bits. Multiplication by $k_{\mathrm B}T\ln 2$ converts their difference into the reversible mean work difference for the specified degenerate-register reset. The first term on the right is the extra benefit of knowing the source when the external event is held fixed. See S10 for the endpoint and control conditions.

## Program map

Run these files with the pinned environment in [requirements.txt](../requirements.txt). The [replay driver](../scripts/reproduce.py) handles arguments, reference comparisons and logs.

| Program | What it calculates |
|---|---|
| [compute_frontier.py](../src/compute_frontier.py) | Enumerates finite writers, uses monotone compression in the named cases and compares 199 linear programs with analytic values, including primal residuals and dual gaps. `--no-plot` runs only the numerical checks. |
| [independent_verify.py](../src/independent_verify.py) | Reconstructs classical cells, readout rules, qubit inputs, cat instruments, block codes and reset costs independently. |
| [check_revision.py](../src/check_revision.py) | Enumerates the joint distribution for the entropy identity, tests asymmetric absolute risks and the probability-display clipping comparison. |
| [verify_common_dial.py](../src/verify_common_dial.py) | Checks asymmetric common displays, odd-dimensional majority saturation, calibration tolerances, three-state sources and twin-referee controls. |
| [verify_cat_information.py](../src/verify_cat_information.py) | Computes trace distances at the three ports, early/late decision and Brier boundaries, noise thresholds, and route-dependent phase contrasts. |
| [verify_supplement_certificates.py](../src/verify_supplement_certificates.py) | Tests explicit finite witnesses in S3, S6–S8, including four-coordinate ties, a Hamming code and complex phase recovery. |
| [independent_science_checks.py](../src/independent_science_checks.py) | Exhausts even tie-layer examples, checks asymmetric allocations, four-query bounds, the thermal model and random ensembles. `--matrices` adds arbitrary-rank and purification checks. |
| [four_bit_three_messages.py](../src/four_bit_three_messages.py) | Generates an exact certificate by scanning 7,174,454 unlabeled partitions of the sixteen inputs into at most three cells. |
| [check_partition_support.py](../src/check_partition_support.py) | Independently checks the count, axis caps and supporting inequality by enumerating subsets in a different order. |
| [independent_theory_check.py](../src/independent_theory_check.py) | Uses independent probability and measurement constructions for decisions, calibration, correlated queries and work. |
| [interface_closure_check.py](../src/interface_closure_check.py) | Constructs density matrices and joint laws to test partial access, task disclosure, inverse routes, reset protocols and the two-referee estimate. |
| [final_math_check.py](../src/final_math_check.py) | Re-derives the manuscript table, small-dimensional boundary witnesses and block-code results. `--power` uses independent score-law reconstruction and a second Monte Carlo run. |
| [protocol_power.py](../src/protocol_power.py) | Produces the fixed-seed, prospective power study, including calibration equivalence criteria. |
| [check_figures.py](../src/check_figures.py) | Produces all nine numerical panel datasets from their mathematical definitions. JSON is written to standard output. |
| [render_figures.py](../src/render_figures.py) | Renders the data-dependent publication figures, verifies plotted coordinates and checks text and legend extents. `--pdf` additionally emits vector figures. |

## Reading a run report

`quick` runs the entropy/display checks and supplementary finite certificates and compares Table 1 with the reference CSV. `figures` recomputes the nine datasets and renders the selected languages. `full` includes all of those steps, the remaining independent computations, the four-input certificate, and the prospective power study. On completion `report.json` identifies the versions, exit status, runtime for each program, datasets compared and the pixel-match outcome for each emitted figure. Each program’s full output is saved in that run. A failure produces a nonzero exit code.

The reference files use exact rational strings where applicable. The comparator requires exact keys, ordering within arrays, strings and integer values. Floating-point fields use relative tolerance $10^{-9}$ and absolute tolerance $10^{-10}$ for panel values. Power and tail probabilities use only relative tolerance so a tiny positive probability cannot silently turn into zero. The underlying scripts also have analytic, feasibility and residual checks. The power comparator excludes only the three runtime version strings; seed, settings, sample sizes, score distributions, estimated powers and intervals are compared. Bitwise reproduction of the Monte Carlo output depends on using the pinned generator and numerical stack. The count of 199 LP checks concerns the designated frontier script. Enumeration certifies the stated finite instances; the proofs of general converses and asymptotic attainability are in S2–S7.

For an individual render using the reference data:

```sh
python src/render_figures.py --data data/panel-values.json --output-dir outputs/vector-figures --language en --pdf
```

Published figures are 3,900 × 1,740 pixels at 600 dpi. The Chinese render chooses the first available font in the order Microsoft YaHei, Noto Sans CJK SC, Source Han Sans SC, SimHei. Fonts are supplied by the local operating system. The three diagnostic plot options in `compute_frontier.py`, `verify_common_dial.py` and `verify_cat_information.py` have their own layouts and write into `outputs/diagnostics/`; use `render_figures.py` for the paper editions.

## Edition and document export

`Preprint.pdf` contains the main text, S1–S10, the finite-certificate instructions and a single bibliography. The shorter reading copies number their references locally. The standalone English DOCX and PDF were saved by the author after the combined preprint was frozen. A paragraph-by-paragraph comparison identified one abstract wording change beyond whitespace and mathematical glyph serialization. This repository preserves those two files and synchronizes their Markdown companion with the later wording. The combined preprint retains its original release text. See the [figure audit](figure-audit.zh-CN.md) and [reference audit](reference-audit.zh-CN.md) for the provenance of the scientific checks.

The Word documents are editable typesetting sources. The Markdown editions provide searchable prose and TeX math. To export a new proof from an included DOCX, use Microsoft Word for Windows with the original fonts installed. This is an optional publishing step, independent of the analysis environment.

```sh
python -m pip install -r scripts/requirements-word.txt
python scripts/export_pdf.py Preprint
```

The exporter writes `outputs/word-export/Preprint.pdf`, restores the source-resolution figure rasters and verifies the embedded pixels. Word build, fonts and PDF timestamp metadata can change pagination or file hashes. The deposited PDFs are the page-reference editions.

## Limits of the evidence

- The classical joint frontier assumes independent fair input signs, a sealed finite message, shared randomness independent of the preparation and an independent late query. An input-dependent side channel changes the task.
- For a single qubit the two- and three-coordinate constructions achieve the bounds given in S5. For four coordinates at half visibility the paper proves an achievable lower bound and a separate upper bound; the exact optimum remains open.
- The cat-box examples are comparisons between specified preparation and readout procedures. A physical implementation would have to establish its phase reference, accessible ports and storage noise.
- The power data are design calculations. The proposed independent acquisitions and held-out trajectory tests require new observations and provenance records. [Prospective protocol](protocol-design.zh-CN.md)

## Release verification record

The local full replay used CPython 3.12.8 on Windows with the pinned packages and Microsoft YaHei for Chinese. The frontier script reported 199 LP comparisons, maximum absolute objective discrepancy $1.78\times10^{-15}$, maximum primal residual $1.06\times10^{-12}$ and maximum absolute duality gap $2.43\times10^{-14}$. All four released datasets matched the regenerated values. All seven rendered figures passed a strict RGB pixel comparison. The Linux workflow is included for execution by GitHub Actions.

The archived [machine-readable replay report](verified-run.json) was produced from an extracted release tree in a fresh virtual environment. The optional Word export was also exercised on that tree and reproduced the 33-page combined edition with the three source raster images intact.
