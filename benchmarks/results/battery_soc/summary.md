# Battery SOC — cross-query benchmark summary

Each row = mean over `total_cf = 1..30` (one per method × ontology). All metrics are *lower is better* except `actionability`/`n_ok`.

## qi0_greater

| method | ontology | n_ok / cells | dissim ↓ | implaus ↓ | actionab. | instab. ↓ | gen_time (s) |
|---|---|---|---|---|---|---|---|
| geno-topsis | plain | 5/5 | 0.0678 | 0.0418 | 26.4 | 0.0057 | 25.05 |
| geno-topsis | +onto | 5/5 | 0.0678 | 0.0418 | 26.4 | 0.0057 | 29.97 |
| nsga-ii | plain | 5/5 | 0.0685 | 0.0407 | 26.4 | 0.0146 | 26.92 |
| nsga-ii | +onto | 5/5 | 0.0685 | 0.0407 | 26.4 | 0.0146 | 28.36 |
| gradient | plain | 5/5 | 0.0529 | 0.0345 | 26.4 | 0.0067 | 1.87 |
| gradient | +onto | 5/5 | 0.0423 | 0.0271 | 22.0 | 0.0070 | 28.70 |
| ab-cf | plain | 5/5 | 0.0672 | 0.0000 | 26.4 | 0.0006 | 0.75 |
| comte-ga | plain | 5/5 | 0.0998 | 0.0688 | 22.0 | 0.0960 | 11.37 |

## qi130_greater

| method | ontology | n_ok / cells | dissim ↓ | implaus ↓ | actionab. | instab. ↓ | gen_time (s) |
|---|---|---|---|---|---|---|---|
| geno-topsis | plain | 5/5 | 0.0410 | 0.0248 | 26.4 | 0.0009 | 23.89 |
| geno-topsis | +onto | 5/5 | 0.0410 | 0.0248 | 26.4 | 0.0009 | 26.45 |
| nsga-ii | plain | 5/5 | 0.0449 | 0.0302 | 26.4 | 0.0017 | 28.57 |
| nsga-ii | +onto | 5/5 | 0.0449 | 0.0302 | 26.4 | 0.0017 | 32.42 |
| gradient | plain | 5/5 | 0.0250 | 0.0238 | 26.4 | 0.0052 | 1.76 |
| gradient | +onto | 5/5 | 0.0250 | 0.0238 | 26.4 | 0.0052 | 3.56 |
| ab-cf | plain | 5/5 | 0.0107 | 0.0000 | 26.4 | 0.0003 | 0.84 |
| comte-ga | plain | 5/5 | 0.0297 | 0.0089 | 21.6 | 0.0108 | 13.57 |

## qi477_less

| method | ontology | n_ok / cells | dissim ↓ | implaus ↓ | actionab. | instab. ↓ | gen_time (s) |
|---|---|---|---|---|---|---|---|
| geno-topsis | plain | 5/5 | 0.0528 | 0.0227 | 26.4 | 0.0009 | 25.04 |
| geno-topsis | +onto | 5/5 | 0.0528 | 0.0227 | 26.4 | 0.0009 | 25.88 |
| nsga-ii | plain | 5/5 | 0.0500 | 0.0219 | 26.4 | 0.0010 | 27.49 |
| nsga-ii | +onto | 5/5 | 0.0500 | 0.0219 | 26.4 | 0.0010 | 30.19 |
| gradient | plain | 5/5 | 0.0270 | 0.0259 | 26.4 | 0.0081 | 4.78 |
| gradient | +onto | 5/5 | 0.0270 | 0.0259 | 26.4 | 0.0081 | 6.25 |
| ab-cf | plain | 5/5 | 0.0486 | 0.0382 | 26.4 | 0.0007 | 0.45 |
| comte-ga | plain | 5/5 | 0.1145 | 0.0588 | 22.4 | 0.0805 | 12.09 |

## qi690_less

| method | ontology | n_ok / cells | dissim ↓ | implaus ↓ | actionab. | instab. ↓ | gen_time (s) |
|---|---|---|---|---|---|---|---|
| geno-topsis | plain | 5/5 | 0.0721 | 0.0699 | 17.4 | 0.0011 | 31.68 |
| geno-topsis | +onto | 3/5 | 0.0608 | 0.0585 | 12.8 | 0.0014 | 113.41 |
| nsga-ii | plain | 5/5 | 0.0703 | 0.0681 | 16.2 | 0.0012 | 34.71 |
| nsga-ii | +onto | 4/5 | 0.0608 | 0.0585 | 13.8 | 0.0013 | 117.97 |
| gradient | plain | 5/5 | 0.0288 | 0.0275 | 26.4 | 0.0037 | 1.45 |
| gradient | +onto | 5/5 | 0.0288 | 0.0275 | 26.4 | 0.0037 | 3.00 |
| ab-cf | plain | 5/5 | 0.1844 | 0.0653 | 26.4 | 0.0006 | 0.55 |
| comte-ga | plain | 5/5 | 0.1924 | 0.0682 | 22.4 | 0.0933 | 11.60 |

## ALL (4 queries mean)

| method | ontology | n_ok / cells | dissim ↓ | implaus ↓ | actionab. | instab. ↓ | gen_time (s) |
|---|---|---|---|---|---|---|---|
| geno-topsis | plain | 20/20 | 0.0584 | 0.0398 | 24.1 | 0.0022 | 26.42 |
| geno-topsis | +onto | 18/20 | 0.0553 | 0.0358 | 23.0 | 0.0023 | 48.93 |
| nsga-ii | plain | 20/20 | 0.0584 | 0.0402 | 23.9 | 0.0046 | 29.42 |
| nsga-ii | +onto | 19/20 | 0.0558 | 0.0367 | 23.2 | 0.0048 | 52.24 |
| gradient | plain | 20/20 | 0.0334 | 0.0279 | 26.4 | 0.0059 | 2.46 |
| gradient | +onto | 20/20 | 0.0308 | 0.0261 | 25.3 | 0.0060 | 10.38 |
| ab-cf | plain | 20/20 | 0.0777 | 0.0259 | 26.4 | 0.0005 | 0.65 |
| comte-ga | plain | 20/20 | 0.1091 | 0.0512 | 22.1 | 0.0701 | 12.16 |
