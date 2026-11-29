# Data and reproducibility

## Run

Use Python 3.12 or later and NumPy 2.x. From the repository root:

```bash
python -m pip install -r requirements.txt
python reproduce.py
```

Outputs are written to `reproduced/`. Choose another destination with:

```bash
python reproduce.py --output my_reproduction
```

No network, API, credentials or GPU are used. The computation is deterministic and needs no random seed. It does not rerun F0 individual inference: it reproduces **provincial translation and selected weighting from frozen matrices**. F0 provenance is recorded separately.

## Files and interpretation

| File | Contents |
|---|---|
| `data/frozen_payload.json` | Candidacies, electorates, magnitudes, Atlas/paired matrices and trend windows |
| `data/TREND_ARCHIVE.json` | Window dependence and frozen historical coefficients |
| `data/selected_archive.json` | Selected vectors archived on 27 November and Atlas reference |
| `data/expected_results.json` | Expected results for the three variants and provincial frontiers |
| `data/reproduced/results.json` | Reproduced national/provincial results for nine cases per variant, plus Atlas |
| `data/reproduced/provincial_results.csv` | Every candidacy in every constituency for the four selected results |
| `data/provincial_frontiers.csv` | 156 frontiers: Pulso, CIS–GAD3 and CIS–40dB, 52 constituencies each |
| `data/spain_nuts3.geojson` | GISCO 2024 territorial geometry |
| `provenance/` | Source provenance and historical paired-estimation panels |
| `reports/` | Final PDFs and editable PowerPoint files |
| `MANIFEST.sha256` | File integrity for this edition |

`code` identifies the constituency; `district_seats` its magnitude; `legal_list` the candidacy; `party_index` the matrix grouping; `vote_pct` modeled vote share in percent; and `seats` integer allocation. Blank votes count in the valid-vote denominator and receive no seats. Map vote equivalents are not observed counts.

## Checks performed

The run checks **1,404 provincial vectors**: three variants × nine turnout combinations × 52 constituencies. All nine Pulso national vectors and provincial matrices match the selected archived issue. **208 central provincial allocations** across the four principal cases are independently checked using sequential and rational arithmetic. **312 frontier sides**, two per provincial frontier, are verified.

Each selected result totals 350 seats. Vote-share equality uses an absolute tolerance below `1e-11` percentage points; seats are compared as exact integers. This is computational precision, not polling uncertainty.

`PASS` is returned only when these conditions hold. It establishes numerical reproducibility of this specification, not predictive validation, band calibration or new interviewing. The nine turnout cases and the ±3 presentation band are distinct objects.

## Integrity and versioning

Original dates remain in the inputs. The public commit date identifies technical publication and does not backdate public availability of the files. Hashes identify bytes, not scientific truth. Execution requires no conversations, credentials or personal paths.

PDF/PPTX reports are final artifacts. The command reproduces their figures and matrices; **it does not automatically rebuild every slide's graphic composition**.
