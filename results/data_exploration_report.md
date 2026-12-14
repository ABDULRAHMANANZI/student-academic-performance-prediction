# Dataset Understanding and Initial Exploration

## Dataset inspected

- File: \`xAPI-Edu-Data.csv\`
- Original rows: **480**
- Columns: **17**
- Input features: **16**
- Target: \`Class\`
- Missing cells in the inspected CSV: **0**
- Exact duplicate rows: **2**
- Rows after exact-duplicate removal: **478**

## Target distribution in the original CSV

| Class | Count | Percentage |
|---|---:|---:|
| L | 127 | 26.46% |
| M | 211 | 43.96% |
| H | 142 | 29.58% |

The class distribution is not uniform; \`M\` is the largest class. Macro-averaged precision, recall, and F1 should therefore be reported alongside accuracy.

## Data types and features

The inspected CSV contains 13 object-typed categorical columns and 4 integer-valued columns, based on pandas inference. The target has three labels: \`L\`, \`M\`, and \`H\`, making this a three-class classification task.

Activity variables include \`raisedhands\`, \`VisITedResources\`, \`AnnouncementsView\`, and \`Discussion\`. Their precise measurement windows and definitions should be verified against the dataset documentation. \`StudentAbsenceDays\` has two observed categories: \`Under-7\` and \`Above-7\`.

## Preprocessing and evaluation used by the current training script

1. Remove exact duplicate rows, leaving 478 records in this dataset.
2. Remove rows with a missing target, if any.
3. Keep \`Class\` as the target and exclude it from the predictor matrix.
4. Split the data using a stratified 70/30 train/test split and random seed 42.
5. Fit preprocessing only on the training partition.
6. For Random Forest, median-impute numeric columns; most-frequent-impute and one-hot encode categorical columns.
7. For the Bayesian Network, discretize numeric predictors into up to three quantile bins using training data only; unseen test categories are mapped to the most frequent training category.
8. Report accuracy, macro precision, macro recall, macro F1, per-class classification reports, and confusion matrices.

## Potential temporal leakage

Some activity variables may summarize student behavior over a period that overlaps with, or follows, the academic outcome being predicted. The feature measurement timing has not been established from the material reviewed. Until it is verified, describe the task as classification using the available recorded attributes, not as a confirmed early-warning prediction system. Discuss temporal leakage as a limitation.

## Reproducibility

The counts above describe the inspected source CSV before duplicate removal. The model training script removes the two exact duplicates before splitting, so its modeling dataset contains 478 rows. Verified predictive metrics and the status of each model are documented separately in \`model_evaluation.md\`.