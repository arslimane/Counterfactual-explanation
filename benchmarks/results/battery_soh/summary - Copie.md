# Battery SOH — multi-cell benchmark summary

Each row = mean over the `total_cf` sweep (1,5,10,20,30) for one (cell × config × method × ontology) combination. Lower is better for every column except `actionability` / `n_ok`.

## cell25 × config 1_1

| method | ontology | n_ok / cells | dissim ↓ | implaus ↓ | actionab. | instab. ↓ | gen_time (s) |
|---|---|---|---|---|---|---|---|
| geno-topsis | plain | 5/5 | 0.2344 | 0.2734 | 26.4 | 0.2797 | 0.36 |
| geno-topsis | +onto | 0/5 | 0.0336 | 0.0022 | 13.2 | — | 6.15 |
| nsga-ii | plain | 5/5 | 0.2302 | 0.2732 | 26.4 | 0.2793 | 0.30 |
| nsga-ii | +onto | 0/5 | 0.0254 | 0.0018 | 13.2 | — | 6.07 |
| gradient | plain | 5/5 | 0.1455 | 0.3573 | 26.4 | 0.3605 | 5.68 |
| gradient | +onto | 0/5 | 0.0074 | 0.0069 | 13.2 | — | 44.87 |
| ab-cf | plain | 5/5 | 0.2558 | 0.4032 | 26.4 | 0.4119 | 0.24 |
| comte-ga | plain | 5/5 | 0.5404 | 0.1500 | 22.4 | 0.1102 | 5.47 |

## cell25 × config 25_25

| method | ontology | n_ok / cells | dissim ↓ | implaus ↓ | actionab. | instab. ↓ | gen_time (s) |
|---|---|---|---|---|---|---|---|
| geno-topsis | plain | 5/5 | 0.0486 | 0.0655 | 26.4 | 0.0962 | 3.67 |
| geno-topsis | +onto | 5/5 | 0.0486 | 0.0655 | 26.4 | 0.0962 | 6.02 |
| nsga-ii | plain | 5/5 | 0.0488 | 0.0656 | 26.4 | 0.0964 | 3.90 |
| nsga-ii | +onto | 5/5 | 0.0488 | 0.0656 | 26.4 | 0.0964 | 6.02 |
| gradient | plain | 5/5 | 0.0313 | 0.0793 | 26.4 | 0.1187 | 1.38 |
| gradient | +onto | 5/5 | 0.0310 | 0.0790 | 26.4 | 0.1187 | 5.48 |
| ab-cf | plain | 5/5 | 0.0329 | 0.0761 | 0.0 | 0.0827 | 1.11 |
| comte-ga | plain | 5/5 | 0.1780 | 0.1259 | 0.0 | 0.1414 | 20.12 |

## cell35 × config 1_1

| method | ontology | n_ok / cells | dissim ↓ | implaus ↓ | actionab. | instab. ↓ | gen_time (s) |
|---|---|---|---|---|---|---|---|
| geno-topsis | plain | 5/5 | 0.0536 | 0.0061 | 26.4 | 0.0009 | 0.31 |
| geno-topsis | +onto | 0/5 | — | — | 0.0 | — | 9.68 |
| nsga-ii | plain | 5/5 | 0.0547 | 0.0061 | 26.4 | 0.0009 | 0.32 |
| nsga-ii | +onto | 0/5 | — | — | 0.0 | — | 9.58 |
| gradient | plain | 5/5 | 0.0026 | 0.0073 | 26.4 | 0.0112 | 14.75 |
| gradient | +onto | 5/5 | 0.0026 | 0.0073 | 26.4 | 0.0112 | 19.48 |
| ab-cf | plain | 5/5 | 0.0054 | 0.0091 | 26.4 | 0.0103 | 0.24 |
| comte-ga | plain | 5/5 | 0.0699 | 0.0078 | 22.4 | 0.0019 | 7.06 |

## cell35 × config 25_25

| method | ontology | n_ok / cells | dissim ↓ | implaus ↓ | actionab. | instab. ↓ | gen_time (s) |
|---|---|---|---|---|---|---|---|
| geno-topsis | plain | 5/5 | 0.0088 | 0.0086 | 26.4 | 0.0004 | 3.70 |
| geno-topsis | +onto | 5/5 | 0.0088 | 0.0086 | 26.4 | 0.0004 | 5.92 |
| nsga-ii | plain | 5/5 | 0.0088 | 0.0086 | 26.4 | 0.0004 | 3.99 |
| nsga-ii | +onto | 5/5 | 0.0088 | 0.0086 | 26.4 | 0.0004 | 6.00 |
| gradient | plain | 5/5 | 0.0058 | 0.0056 | 26.4 | 0.0004 | 10.70 |
| gradient | +onto | 5/5 | 0.0058 | 0.0056 | 26.4 | 0.0004 | 14.97 |
| ab-cf | plain | 5/5 | 0.0034 | 0.0033 | 26.4 | 0.0008 | 1.06 |
| comte-ga | plain | 5/5 | 0.0498 | 0.0445 | 22.4 | 0.0000 | 17.60 |

## cell45 × config 1_1

| method | ontology | n_ok / cells | dissim ↓ | implaus ↓ | actionab. | instab. ↓ | gen_time (s) |
|---|---|---|---|---|---|---|---|
| geno-topsis | plain | 5/5 | 0.2088 | 0.2491 | 26.4 | 0.2642 | 0.44 |
| geno-topsis | +onto | 0/5 | 0.0131 | 0.0011 | 13.2 | — | 7.62 |
| nsga-ii | plain | 5/5 | 0.2089 | 0.2491 | 26.4 | 0.2642 | 0.45 |
| nsga-ii | +onto | 0/5 | 0.0132 | 0.0011 | 13.2 | — | 7.02 |
| gradient | plain | 5/5 | 0.1406 | 0.3398 | 26.4 | 0.3560 | 4.40 |
| gradient | +onto | 0/5 | 0.0107 | 0.0106 | 13.2 | — | 10.24 |
| ab-cf | plain | 5/5 | 0.0840 | 0.4366 | 21.6 | 0.4621 | 0.07 |
| comte-ga | plain | 5/5 | 0.4455 | 0.0673 | 22.0 | 0.0662 | 3.82 |

## cell45 × config 25_25

| method | ontology | n_ok / cells | dissim ↓ | implaus ↓ | actionab. | instab. ↓ | gen_time (s) |
|---|---|---|---|---|---|---|---|
| geno-topsis | plain | 5/5 | 0.0427 | 0.0597 | 26.4 | 0.0945 | 4.54 |
| geno-topsis | +onto | 5/5 | 0.0429 | 0.0603 | 26.4 | 0.0944 | 8.73 |
| nsga-ii | plain | 5/5 | 0.0428 | 0.0596 | 26.4 | 0.0945 | 3.51 |
| nsga-ii | +onto | 5/5 | 0.0428 | 0.0602 | 21.8 | 0.0944 | 11.14 |
| gradient | plain | 5/5 | 0.0258 | 0.0698 | 26.4 | 0.1129 | 8.39 |
| gradient | +onto | 0/5 | 0.0055 | 0.0068 | 13.2 | — | 25.40 |
| ab-cf | plain | 5/5 | 0.0124 | 0.0862 | 25.4 | 0.0903 | 0.59 |
| comte-ga | plain | 5/5 | 0.0989 | 0.0168 | 22.4 | 0.0172 | 14.96 |

## ALL cells × configs (6 sweeps aggregated)

| method | ontology | n_ok / cells | dissim ↓ | implaus ↓ | actionab. | instab. ↓ | gen_time (s) |
|---|---|---|---|---|---|---|---|
| geno-topsis | plain | 30/30 | 0.0995 | 0.1104 | 26.4 | 0.1227 | 2.17 |
| geno-topsis | +onto | 15/30 | 0.0294 | 0.0275 | 17.6 | 0.0637 | 7.35 |
| nsga-ii | plain | 30/30 | 0.0990 | 0.1103 | 26.4 | 0.1226 | 2.08 |
| nsga-ii | +onto | 15/30 | 0.0278 | 0.0274 | 16.8 | 0.0637 | 7.64 |
| gradient | plain | 30/30 | 0.0586 | 0.1432 | 26.4 | 0.1600 | 7.55 |
| gradient | +onto | 15/30 | 0.0105 | 0.0194 | 19.8 | 0.0434 | 20.07 |
| ab-cf | plain | 30/30 | 0.0657 | 0.1691 | 21.0 | 0.1763 | 0.55 |
| comte-ga | plain | 30/30 | 0.2304 | 0.0687 | 18.6 | 0.0561 | 11.50 |
