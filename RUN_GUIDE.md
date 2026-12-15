# Reproduction and Run Guide

## 1. Requirements

- Python environment compatible with the packages listed in `requirements.txt`.
- The dataset CSV downloaded from the original Kaggle source:
  https://www.kaggle.com/datasets/aljarah/xAPI-Edu-Data

The dataset is not stored in this repository. Check its license and terms before redistribution.

## 2. Prepare the dataset

Download `xAPI-Edu-Data.csv` and place it at:

```text
data/xAPI-Edu-Data.csv
```

## 3. Install dependencies

From the repository root:

```bash
python -m pip install -r requirements.txt
```

## 4. Run the project

Inspect the dataset:

```bash
python src/explore_data.py
```

Train and evaluate both classifiers:

```bash
python src/train_models.py
```

## 5. Generated outputs

The training script writes these files to `results/`:

- `model_comparison.csv` — accuracy, macro precision, macro recall, and macro F1.
- `classification_reports.txt` — per-class precision, recall, F1-score, and support.
- `rf_confusion_matrix.csv` — Random Forest confusion matrix.
- `bn_confusion_matrix.csv` — Bayesian Network confusion matrix.

## 6. Experiment configuration

- Exact duplicate rows are removed before modeling.
- Target variable: `Class` (H, L, M).
- Stratified train/test split: 70% / 30%.
- Random state: 42.
- Random Forest: 300 trees and balanced class weights.
- Bayesian Network: discrete Naive-Bayes-style structure; BDeu parameter estimation with equivalent sample size 5.

## 7. Verified run recorded in this repository

The recorded run used 480 source rows, removed two exact duplicate rows, and modeled 478 records. The test partition contained 144 records.

| Model | Accuracy | Macro F1 |
|---|---:|---:|
| Random Forest | 77.78% | 78.53% |
| Bayesian Network | 62.50% | 63.49% |

These are results from one holdout split, not a guarantee of performance on other samples. Review `results/model_evaluation.md` for the full interpretation and limitations.
