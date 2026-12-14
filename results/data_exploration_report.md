# Phase 1 — Data Understanding and Initial Exploration

## Dataset inspected
- File: `xAPI-Edu-Data.csv`
- Rows: **480**
- Columns: **17**
- Input features: **16**
- Target: `Class`
- Missing cells: **0**
- Exact duplicate rows: **2**

## Target distribution
| Class | Count | Percentage |
|---|---:|---:|
| L | 127 | 26.46% |
| M | 211 | 43.96% |
| H | 142 | 29.58% |

## Initial observations
- The target contains three labels: `L`, `M`, and `H`; this is a multi-class classification task.
- The CSV contains 13 categorical columns and 4 integer-valued columns (based on pandas-inferred types).
- There are no missing cells in the inspected CSV.
- Two rows are exact duplicates. We should inspect and remove exact duplicates before model evaluation, documenting the operation.
- The target is not evenly distributed: the `M` class is the largest. Macro-averaged precision, recall, and F1 should therefore be reported alongside accuracy.
- `raisedhands`, `VisITedResources`, `AnnouncementsView`, and `Discussion` are integer-valued activity measures. Their precise measurement windows and definitions should be verified from the dataset documentation.
- `StudentAbsenceDays` has two observed categories: `Under-7` and `Above-7`.

## Potential validity and leakage concern
Some activity variables may summarize student behavior over a period that overlaps with, or follows, the academic outcome being predicted. Before describing the task as early prediction, establish when each feature was recorded relative to the target. If this timing cannot be established, describe the task conservatively as classification from the available recorded attributes and discuss temporal leakage as a limitation.

## Recommended preprocessing decisions (to be confirmed)
1. Remove exact duplicate rows and report the resulting row count.
2. Keep `Class` as the target; do not encode it as an input feature.
3. One-hot encode categorical predictors for Random Forest in a reproducible pipeline.
4. Retain integer-valued activity columns as numeric initially; inspect their distributions and outliers before deciding on scaling or discretization for the Bayesian Network.
5. Use a stratified split and a fixed random seed. Fit all preprocessing only on the training partition.
6. Report accuracy, macro precision, macro recall, macro F1, and a confusion matrix.

## Reproducibility note
These findings were computed directly from the uploaded CSV. No machine-learning model has been trained yet, and no predictive performance results are available at this stage.
