# Battery SOH — multi-cell benchmark summary

Each row = mean over the `total_cf` sweep (1,5,10,20,30) for one (cell × config × method × ontology) combination. Lower is better for every column except `actionability` / `n_ok`.

## cell9-45 × config 1_1

| method | ontology | n_ok / cells | dissim ↓ | implaus ↓ | actionab. | instab. ↓ | gen_time (s) |
|---|---|---|---|---|---|---|---|
| geno-topsis | plain | 5/5 | 0.0501 | 0.0446 | 14.2 | 0.0632 | 2.30 |
| geno-topsis | +onto | 5/5 | 0.0460 | 0.0370 | 26.4 | 0.0506 | 1.99 |
| nsga-ii | plain | 5/5 | 0.1097 | 0.0975 | 14.2 | 0.0607 | 0.25 |
| nsga-ii | +onto | 5/5 | 0.0378 | 0.0294 | 25.0 | 0.0470 | 6.13 |
| gradient | plain | 5/5 | 0.1403 | 0.1392 | 26.4 | 0.0354 | 0.51 |
| gradient | +onto | 5/5 | 0.1136 | 0.1124 | 26.4 | 0.0337 | 2.30 |
| ab-cf | plain | 5/5 | 0.0029 | 0.0030 | 26.4 | 0.0009 | 0.17 |
| comte-ga | plain | 5/5 | 0.0801 | 0.0741 | 22.4 | 0.0854 | 3.80 |

## cell9-45 × config 25_25

| method | ontology | n_ok / cells | dissim ↓ | implaus ↓ | actionab. | instab. ↓ | gen_time (s) |
|---|---|---|---|---|---|---|---|
| geno-topsis | plain | 5/5 | 0.1191 | 0.1210 | 26.4 | 0.0049 | 3.34 |
| geno-topsis | +onto | 5/5 | 0.0964 | 0.0994 | 25.0 | 0.0030 | 18.51 |
| nsga-ii | plain | 5/5 | 0.1190 | 0.1211 | 26.4 | 0.0049 | 3.37 |
| nsga-ii | +onto | 5/5 | 0.0963 | 0.0993 | 26.0 | 0.0125 | 11.88 |
| gradient | plain | 5/5 | 0.0774 | 0.0775 | 26.4 | 0.1527 | 8.91 |
| gradient | +onto | 5/5 | 0.0772 | 0.0773 | 26.4 | 0.1521 | 10.50 |
| ab-cf | plain | 5/5 | 0.0186 | 0.0234 | 26.4 | 0.0103 | 1.32 |
| comte-ga | plain | 5/5 | 0.0807 | 0.0793 | 22.4 | 0.0711 | 15.43 |

## ALL cells × configs (6 sweeps aggregated)

| method | ontology | n_ok / cells | dissim ↓ | implaus ↓ | actionab. | instab. ↓ | gen_time (s) |
|---|---|---|---|---|---|---|---|
| geno-topsis | plain | 10/10 | 0.0846 | 0.0828 | 20.3 | 0.0340 | 2.82 |
| geno-topsis | +onto | 10/10 | 0.0712 | 0.0682 | 25.7 | 0.0268 | 10.25 |
| nsga-ii | plain | 10/10 | 0.1144 | 0.1093 | 20.3 | 0.0328 | 1.81 |
| nsga-ii | +onto | 10/10 | 0.0671 | 0.0644 | 25.5 | 0.0297 | 9.00 |
| gradient | plain | 10/10 | 0.1088 | 0.1083 | 26.4 | 0.0941 | 4.71 |
| gradient | +onto | 10/10 | 0.0954 | 0.0948 | 26.4 | 0.0929 | 6.40 |
| ab-cf | plain | 10/10 | 0.0107 | 0.0132 | 26.4 | 0.0056 | 0.75 |
| comte-ga | plain | 10/10 | 0.0804 | 0.0767 | 22.4 | 0.0783 | 9.62 |
