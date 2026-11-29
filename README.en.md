# Predict Pulse · Electoral outlook

**A constituency-level view of seats, possible majorities and decisive electoral margins.**

IANG — Instituto Argentino para una Nueva Geopolítica · CEDESUR — Centro de Estudios del Sur  
Research direction: Facundo Firmenich

[Castellano](README.md) · [Methodology](docs/METHODOLOGY.en.md) · [Reproducibility](docs/REPRODUCIBILITY.en.md) · [Sources](docs/SOURCES.en.md)

## 29N reports

| Edition | PDF | Editable PowerPoint |
|---|---|---|
| Executive report · 6 pages | [Prospectiva electoral 29N corto](reports/Prospectiva%20electoral%2029N%20corto.pdf) | [Short PPTX](reports/Prospectiva%20electoral%2029N%20corto.pptx) |
| Full report · 19 pages | [Prospectiva electoral 29N full](reports/Prospectiva%20electoral%2029N%20full.pdf) | [Full PPTX](reports/Prospectiva%20electoral%2029N%20full.pptx) |

This edition is the prospective exercise dated for **29 November 2026**. It preserves its information cutoff and selected specification; subsequent election results are not incorporated into the frozen release. Reports are in Spanish; technical documentation is available in both languages.

## Four views of the same parliamentary question

| Method | Information included | Right: PP + UPN + Vox | Others, excluding Junts and CC | Junts | CC |
|---|---|---:|---:|---:|---:|
| **Atlas** | Our model derived from raw CIS data, without the final debate | **177 ±3 · 174–180** | 163 ±3 | 8 | 2 |
| **Pulso** | Atlas plus our weighted socioelectoral reading of available trends and the final four-way debate | **172 ±3 · 169–175** | 168 ±3 | 8 | 2 |
| **CIS–GAD3 pair** | CIS–GAD3 contrast with the same selected qualitative weighting | **174 ±3 · 171–177** | 165 ±3 | 9 | 2 |
| **CIS–40dB pair** | CIS–40dB contrast with the same selected qualitative weighting | **183 ±3 · 180–186** | 157 ±3 | 8 | 2 |

The three principal outputs are **Pulso and the two separate paired variants**. Atlas shows the result before the final layer. **176 seats** marks an absolute majority. Junts and Coalición Canaria remain separate: potential investiture support is conditional, not automatically allocated. “Others” is an accounting category, not an assumed unified governing coalition.

**±3 seats** is a presentation scenario band, six seats wide. **Its probabilistic coverage has not been calibrated.** Do not add independently displayed party or group endpoints.

## Where a seat may change hands

The reports include constituency heatmaps, 350-seat hemicycles with a 176-seat reference and provincial results. Approximate heatmap bands are **under 1,000**, **1,000–under 5,000**, **5,000–under 10,000** and **10,000 or more vote equivalents**, alongside relative margins in percentage points.

The calculation asks how much modeled transfer between two candidacies in different groups would change the provincial seat allocation. It measures conditional model sensitivity, not observed outstanding ballots or an exact real-world electoral margin.

## Our methodology

1. **Atlas:** actual CIS respondent profiles, source weights, LLM predictions and translation to legally eligible provincial candidacies.
2. **Paired contrasts:** CIS–GAD3 and CIS–40dB retain separate identities and historical weights. The GAD3 poll used was commissioned by **ABC**; the 40dB poll by **EL PAÍS and Cadena SER**. This attribution does not establish motives or polling bias.
3. **Our weighted socioelectoral reading:** Pulso incorporates trend and final-debate assumptions through an explicit transfer rule. The same selected rule is replayed on each paired input. Qualitative assumptions are distinguished from identified causal effects.

The contribution is the integration and application of these components to CIS data and Spain’s provincial allocation. Matching-LLM is a methodological antecedent, not an exact-replication or proven-superiority claim. [Methods and coefficients](docs/METHODOLOGY.en.md).

## Data and code

[National and provincial results](data/reproduced/) · [Provincial frontiers](data/provincial_frontiers.csv) · [Frozen inputs](data/frozen_payload.json) · [Verification](data/reproduced/verification.json)

```bash
python -m pip install -r requirements.txt
python reproduce.py
```

The command replays the frozen provincial matrices, checks nine turnout scenarios per variant and independently verifies seat allocations using sequential and rational arithmetic. It requires no API, GPU, credentials or new LLM calls. [Exact reproduction scope](docs/REPRODUCIBILITY.en.md).

Third-party material retains its applicable terms and attribution. Public repository access does not change the obligations governing electoral-information dissemination. [Sources and legal reference](docs/SOURCES.en.md).
