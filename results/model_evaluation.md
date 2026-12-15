# Model Evaluation — Verified Run

## Experimental setup

- Dataset: Students' Academic Performance Dataset (xAPI-Edu-Data).
- Original dataset size: 480 rows.
- Exact duplicate rows removed: 2.
- Modeling dataset: 478 rows.
- Target: \`Class\` with labels \`H\`, \`L\`, and \`M\`.
- Train/test split: stratified 70% / 30%.
- Random seed: 42.
- Test set: 144 rows.
- Random Forest: 300 trees, \`class_weight="balanced"\`.
- Bayesian Network: discrete Naive-Bayes-style structure with \`Class\` as parent of each predictor; BDeu prior with equivalent sample size 5.

Both models were evaluated on the same held-out test partition.

## Overall comparison

| Model | Accuracy | Macro precision | Macro recall | Macro F1 |
|---|---:|---:|---:|---:|
| Random Forest | **0.7778** | **0.7868** | **0.7848** | **0.7853** |
| Bayesian Network | 0.6250 | 0.6251 | 0.6550 | 0.6349 |

Random Forest exceeded Bayesian Network by 15.28 percentage points in accuracy and approximately 15.05 percentage points in macro F1 on this particular holdout split.

## Random Forest — per-class report

| Class | Precision | Recall | F1-score | Support |
|---|---:|---:|---:|---:|
| H | 0.75 | 0.70 | 0.72 | 43 |
| L | 0.87 | 0.89 | 0.88 | 38 |
| M | 0.74 | 0.76 | 0.75 | 63 |
| Macro average | 0.79 | 0.78 | 0.79 | 144 |
| Weighted average | 0.78 | 0.78 | 0.78 | 144 |

### Random Forest confusion matrix

Rows are actual labels; columns are predicted labels. Label order: H, L, M.

| Actual / Predicted | H | L | M |
|---|---:|---:|---:|
| H | 30 | 0 | 13 |
| L | 0 | 34 | 4 |
| M | 10 | 5 | 48 |

The best F1-score is for class L (0.88). Class H has the lowest recall (0.70); 13 of 43 actual H examples were predicted as M.

## Bayesian Network — per-class report

| Class | Precision | Recall | F1-score | Support |
|---|---:|---:|---:|---:|
| H | 0.57 | 0.60 | 0.58 | 43 |
| L | 0.70 | 0.87 | 0.78 | 38 |
| M | 0.61 | 0.49 | 0.54 | 63 |
| Macro average | 0.63 | 0.66 | 0.63 | 144 |
| Weighted average | 0.62 | 0.62 | 0.62 | 144 |

### Bayesian Network confusion matrix

Rows are actual labels; columns are predicted labels. Label order: H, L, M.

| Actual / Predicted | H | L | M |
|---|---:|---:|---:|
| H | 26 | 2 | 15 |
| L | 0 | 33 | 5 |
| M | 20 | 12 | 31 |

The Bayesian Network's highest F1-score is for class L (0.78). Its lowest recall is for class M (0.49); 20 of 63 actual M examples were predicted as H and 12 as L.

## Interpretation

On this 144-record test partition, Random Forest provides stronger overall classification performance than the implemented Bayesian Network. The difference is especially visible for class M: Random Forest recalls 0.76 of class M, compared with 0.49 for the Bayesian Network. Both models perform comparatively better on class L than on the other classes.

These results support choosing Random Forest as the stronger of the two models for this experimental setup. They do not prove that it will always outperform Bayesian Networks on other datasets or splits.

## Limitations and ethical considerations

1. The evaluation uses one stratified holdout split. Repeated stratified cross-validation would provide a more stable estimate.
2. The dataset is small (478 records after duplicate removal), so estimates may vary across splits.
3. Activity and attendance variables may overlap temporally with the outcome. Their measurement timing needs confirmation before claiming early prediction; temporal leakage is a possible limitation.
4. The Bayesian Network structure is a Naive-Bayes-style structure selected for this comparison, not a learned causal graph.
5. Predictive associations do not establish causality. Predictions should support, not replace, educator judgment; errors may affect students unequally, and student data must be handled with privacy and fairness safeguards.
