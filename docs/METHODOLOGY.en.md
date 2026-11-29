# Methodology · 29N edition

## What each result measures

Seats are allocated in **52 Congressional constituencies**: 50 provinces, Ceuta and Melilla. Legally eligible candidacies, district magnitudes and blank ballots are retained. Seats are grouped after allocation. PP, UPN and Vox form the right-hand accounting group; Junts and Coalición Canaria remain separate from both principal groups.

Atlas is our model derived from raw CIS data **without the final debate**. Pulso adds our weighted socioelectoral reading. CIS–GAD3 and CIS–40dB remain separate paired contrasts, each replayed with the same selected qualitative specification. No joint pair is presented.

## 1. Actual respondent profiles and provincial geography: Atlas

The source individual-inference issue is F0, dated 9 November 2026, based on **5,024 actual interviews from CIS study 3582**, whose fieldwork ended on 6 October. Official source weights, `PESO`, are used. Prediction covariates cover autonomous community, sex, grouped age, education, employment status, municipality size and province. Education, employment and municipality size provide socioeconomic information; unobserved individual income is not imputed.

The recorded model is `gpt-6.1-sol`, with `medium` reasoning effort. Its outputs are predictions conditional on observed profiles, **not additional human interviews**. Issue identity and hashes are retained in [profile_inference.json](../provenance/profile_inference.json).

Aggregate CIS updates, including study 3587 with fieldwork on 10–17 November, update the national signal while inheriting the original provincial geography. An aggregate refresh is therefore not a new set of individual observations in each province. Smaller candidacies retain the frozen local ratios in their respective inputs.

The method integrates profile prediction, human evidence, weighting and electoral translation. Matching-LLM is acknowledged as an antecedent in [Sources](SOURCES.en.md); this Spanish CIS application is not presented as a literal replication.

## 2. Separate CIS–GAD3 and CIS–40dB pairs

For the national PP, PSOE and Vox anchors, the archived combination is:

\[
t_{p,f}=c_p+w_f(s_{p,f}-c_p).
\]

`c` is the published CIS estimate, `s` the private poll estimate and `w` the historical weight shared by those parties within a pair. Frozen weights are approximately **0.626375534489 for GAD3** and **0.882464559085 for 40dB**. Historical estimation/evaluation panels and their code are preserved in [provenance](../provenance/). Targets are projected over inherited provincial geography while preserving legal candidacies.

The GAD3 poll was commissioned by **ABC**, with fieldwork on 16–19 November and a main technical fiche reporting 1,501 interviews. The 40dB poll was commissioned by **EL PAÍS/Cadena SER**, with fieldwork on 10–21 November and 7,500 interviews. These are the commissioners of the studies used, not a revenue-ranked list of each firm's largest customers. Different field periods and interview modes remain relevant.

Weights use earlier electoral history and are not refitted to the 29N outcome. The chronological Congressional contrast has only one election evaluable outside its fitting history; this cannot establish general predictive superiority.

## 3. Our weighted socioelectoral reading: Pulso

Pulso performs two explicit operations on frozen provincial shares: transporting the available trend and applying a qualitative transfer associated with the final four-way debate.

### Trend

The specification uses the **five latest available 40dB windows**, which overlap. Their dependence is represented by the shared-sample matrix in [TREND_ARCHIVE.json](../data/TREND_ARCHIVE.json). These are neither five independent samples nor five newly observed days after fieldwork ended on 21 November.

An absolute-change GLS fit transports the PP decline over the selected observed horizon: **0.4061689146 percentage points** nationally. Provincial exposure follows the local PP+UPN share relative to its resident-electorate-weighted mean. The share transferred to Frente Amplio depends on the relative positive PSOE/Frente Amplio slopes; where no legal Frente Amplio candidacy exists, that part goes to PSOE. A flat Vox trend in this step is an imposed assumption.

### Debate: qualitative interpretation and numerical implementation

The report's adopted qualitative synthesis is expressed in Spanish as **“Según el consenso de las principales consultoras políticas y de los principales medios de información no facciosos”** — according to the consensus of leading political consultancies and leading non-partisan information outlets. It reads the debate as negative for PP, slightly positive for Vox, positive for PSOE and more clearly positive for Frente Amplio and smaller left parties. It considers left mobilisation, Ada Colau's performance, progressive-coalition coherence and coordination difficulties for a potential right-wing government.

This is the qualitative synthesis adopted for the scenario. The calculation does not measure how widely that view is shared across consultancies/outlets or identify party-specific causal debate effects. Podemos and possible indirect spillovers to ERC belong to the political interpretation; **the code assigns them no separate direct numerical premium**.

The selected coefficients are uncertain share `u = 0.10`, PP affinity `a = 0.40` and response `r = 0.25`. For constituency `j`:

\[
m_j=u\,r\,\min(1,a\,p_j/\bar p),
\]

where `p_j` is the initial PP+UPN share and `p̄` its resident-electorate-weighted mean. **Two thirds of redirected mass go to Frente Amplio and one third to Vox.** If no legal Frente Amplio list exists, its two thirds stay with PP+UPN. Local donor-list proportions are maintained.

PSOE can gain in the trend step; **it receives no additional transfer in the numerical debate step**. This distinguishes the breadth of the political reading from the implemented transfer rule. Coefficients are analyst-selected scenario magnitudes, not causal estimates fitted to debate observations.

Selected turnout is **0.77922 for resident electors** and **0.18 for external electors**. External composition retains the initial provincial matrix without a debate premium. Preferences are reallocated inside modeled mass; no interviews or voters are added.

## Seats, majorities and bands

Provincial allocation uses D’Hondt, the 3% valid-vote threshold including blank ballots in its denominator, and a single winning candidacy in each autonomous city. Magnitudes and the **350-seat** total are checked. No electoral draw is observed; a different application producing an exact tie requiring a draw must handle it explicitly.

Hemicyle graphics retain the **176-seat** mark and change composition across scenarios. Junts and CC are not automatically placed in either coalition. Support-dependent sums are political conditions, not predicted agreements.

Presentation uses **±3 seats**, a six-seat-wide band. This communication choice is distinct from the nine reproduced turnout combinations: resident `{0.75, 0.77922, 0.80}` and external `{0.09, 0.18, 0.36}`. Neither has calibrated predictive coverage. Source, model, geographic and turnout errors are not reduced to a validated probability.

## Constituency heatmap

Among bilateral transfers between candidacies in different groups, the calculation seeks the first one changing the constituency's right-group seat count. Numerical bisection expresses this frontier as modeled vote share, percentage points and vote equivalents at selected turnout.

Approximate bands are **<1,000**, **1,000–<5,000**, **5,000–<10,000** and **≥10,000**. A low frontier indicates sensitivity to that particular transfer. It does not reveal how many actual votes a party lacks. Both sides of all 156 Pulso/paired frontiers are checked using sequential and rational allocation. Numerical precision does not improve the empirical precision of the vote prediction.

## What this edition establishes

Reproduction confirms that the frozen specification produces the published selected results: Atlas 177, Pulso 172, CIS–GAD3 174 and CIS–40dB 183 seats for PP+UPN+Vox. It also confirms provincial consistency and sensitivity arithmetic. Electoral accuracy and band coverage require evaluation against independent outcomes while preserving cutoffs and versions.
