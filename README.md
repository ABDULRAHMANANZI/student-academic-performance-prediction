# Student Academic Performance Prediction

**MSC 520 — Artificial Intelligence | Fall 2026**

This project compares two models for three-class prediction of students' academic performance (Class: L, M, H) using the xAPI-Edu-Data dataset:

1. **Random Forest** — scikit-learn pipeline with median imputation for numeric features, most-frequent imputation and one-hot encoding for categorical features, and class-balanced training.
2. **Bayesian Network** — discrete Naive-Bayes-style network with Class as parent of each predictor, training-set quantile discretization for numeric predictors, and BDeu parameter estimation.

## Repository contents

- `RUN_GUIDE.md` — step-by-step instructions to prepare data, install dependencies, run the scripts, and inspect generated outputs.
- `data/README.md` — dataset source and download instructions. The CSV is not committed.
- `data_dictionary.md` — column descriptions and inferred data types.
- `src/explore_data.py` — initial dataset inspection.
- `src/train_models.py` — training and evaluation pipeline for both models, including pgmpy-compatible BDeu parameter estimation.
- `results/data_exploration_report.md` — dataset checks and preprocessing considerations.
- `results/model_evaluation.md` — verified metrics, classification reports, confusion matrices, interpretation, and limitations.
- `results/model_comparison.csv` — recorded overall metrics from the verified run.
- `results/classification_reports.txt` — recorded per-class reports.
- `results/rf_confusion_matrix.csv` and `results/bn_confusion_matrix.csv` — recorded confusion matrices.

## Dataset setup

1. Download `xAPI-Edu-Data.csv` from the Kaggle source documented in `data/README.md`.
2. Place the CSV at `data/xAPI-Edu-Data.csv`.
3. Install dependencies:

```bash
python -m pip install -r requirements.txt
```

## Run

```bash
python src/explore_data.py
python src/train_models.py
```

The training script writes the model comparison, classification reports, and confusion matrices into `results/`. See [RUN_GUIDE.md](RUN_GUIDE.md) for complete instructions.

## Verified result

Both models were run on the same stratified 70/30 holdout split (random seed 42) after removing two exact duplicate rows from the 480-row source dataset. The test set contains 144 records.

| Model | Accuracy | Macro F1 |
|---|---:|---:|
| Random Forest | **77.78%** | **78.53%** |
| Bayesian Network | 62.50% | 63.49% |

The CSV metrics and confusion matrices from this run are included under `results/`. See [results/model_evaluation.md](results/model_evaluation.md) for per-class metrics and interpretation.

## Important interpretation note

The dataset contains activity and attendance-related predictors. Their exact measurement windows relative to the final academic class are not established here. Do not describe this as guaranteed early prediction; discuss possible temporal leakage as a limitation.

## Dataset source

Students' Academic Performance Dataset (xAPI-Edu-Data): https://www.kaggle.com/datasets/aljarah/xAPI-Edu-Data

Check the dataset's license and terms before redistributing the CSV.