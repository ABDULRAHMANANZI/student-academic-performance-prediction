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
- Random Forest: 300 trees, \`class_weight="balanced"\`, and the preprocessing pipeline in \`src/train_models.py\`.

## Random Forest results

The following result was reproduced from the uploaded CSV using the repository's Random Forest preprocessing, split, and estimator settings.

| Class | Precision | Recall | F1-score | Support |
|---|---:|---:|---:|---:|
| H | 0.7500 | 0.6977 | 0.7229 | 43 |
| L | 0.8718 | 0.8947 | 0.8831 | 38 |
| M | 0.7385 | 0.7619 | 0.7500 | 63 |
| **Macro average** | **0.7868** | **0.7848** | **0.7853** | **144** |
| **Weighted average** | **0.7771** | **0.7778** | **0.7770** | **144** |

- **Accuracy:** 0.7778 (77.78%)
- **Macro precision:** 0.7868
- **Macro recall:** 0.7848
- **Macro F1:** 0.7853

Confusion matrix (rows = actual class, columns = predicted class; label order: H, L, M):

| Actual / Predicted | H | L | M |
|---|---:|---:|---:|
| H | 30 | 0 | 13 |
| L | 0 | 34 | 4 |
| M | 10 | 5 | 48 |

The model performs best on class L by F1-score (0.8831). Class H has the lowest recall (0.6977), with 13 of its 43 test examples classified as M. This indicates that aggregate accuracy alone does not describe performance equally across classes.

## Bayesian Network status

The Bayesian Network training code is present in \`src/train_models.py\`. It defines a network with \`Class\` as the parent of every predictor, which is a Naive-Bayes-style network structure. Numeric predictors are discretized using quantile boundaries estimated from the training partition, and parameters are fitted with a BDeu prior (equivalent sample size 5).

**No verified Bayesian Network metrics are reported in this document.** The execution environment used for this verification did not have \`pgmpy\` installed, and package installation could not complete because the environment could not reach the package index. Do not interpret previous unverified screenshots or values from a different split/configuration as results from this run. Install the requirements and run \`python src/train_models.py\` to produce directly comparable metrics for both models.

## Limitations

1. The Bayesian Network result is pending a successful run in an environment with the required dependency.
2. The single stratified holdout split gives one estimate; repeated stratified cross-validation would provide a more stable assessment.
3. Activity and attendance variables may have temporal overlap with the outcome. Their measurement timing needs confirmation before claiming early prediction.
4. The dataset is relatively small (478 records after duplicate removal), so results may vary across splits.
5. Predictive performance does not establish causality and should not be used as the sole basis for consequential student decisions.