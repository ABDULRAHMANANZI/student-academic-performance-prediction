# Student Academic Performance Prediction

**MSC 520 — Artificial Intelligence | Fall 2026**

This project studies three-class prediction of students' academic performance (Class: L, M, H) using the xAPI-Edu-Data dataset. It implements two approaches:

1. **Random Forest** — a scikit-learn pipeline with median imputation for numeric features, most-frequent imputation and one-hot encoding for categorical features, and class-balanced training.
2. **Bayesian Network** — a discrete Bayesian network with Class as the parent of the observed predictors (a Naive-Bayes-style structure), quantile discretization for numeric predictors, and BDeu parameter estimation.

## Repository contents

- \`data/README.md\` — dataset source and download instructions. The CSV is not committed.
- \`data_dictionary.md\` — column descriptions and inferred data types.
- \`src/explore_data.py\` — initial dataset inspection.
- \`src/train_models.py\` — training and evaluation pipeline for both models.
- \`results/data_exploration_report.md\` — dataset checks and preprocessing considerations.
- \`results/model_evaluation.md\` — verified Random Forest metrics and Bayesian Network execution status.

## Dataset setup

1. Download \`xAPI-Edu-Data.csv\` from the Kaggle source documented in \`data/README.md\`.
2. Place the CSV at \`data/xAPI-Edu-Data.csv\`.
3. Install dependencies:

\`\`\`bash
python -m pip install -r requirements.txt
\`\`\`

## Run

Inspect the dataset:

\`\`\`bash
python src/explore_data.py
\`\`\`

Train and evaluate both models:

\`\`\`bash
python src/train_models.py
\`\`\`

The training script writes the model comparison, classification reports, and confusion matrices into \`results/\`.

## Current verification status

The Random Forest result documented in \`results/model_evaluation.md\` was independently reproduced using the repository's preprocessing, split, and estimator settings. The Bayesian Network implementation is present, but its result is not yet reported as verified; run the training script in an environment where the pinned \`pgmpy\` dependency is installed.

## Important interpretation note

The dataset contains activity and attendance-related predictors. Their exact measurement windows relative to the final academic class are not established here. Therefore, do not describe this as guaranteed early prediction; discuss possible temporal leakage as a limitation.

## Dataset source

Students' Academic Performance Dataset (xAPI-Edu-Data): https://www.kaggle.com/datasets/aljarah/xAPI-Edu-Data

Check the dataset's license and terms before redistributing the CSV.