from pathlib import Path
import warnings

import numpy as np
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    classification_report,
    confusion_matrix
)

from pgmpy.models import DiscreteBayesianNetwork
from pgmpy.estimators import BayesianEstimator
from pgmpy.inference import VariableElimination

warnings.filterwarnings("ignore")

RANDOM_STATE = 42
TARGET = "Class"

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "xAPI-Edu-Data.csv"
RESULTS_DIR = ROOT / "results"
RESULTS_DIR.mkdir(exist_ok=True)


def evaluate_model(name, y_true, y_pred):
    return {
        "model": name,
        "accuracy": accuracy_score(y_true, y_pred),
        "precision_macro": precision_score(
            y_true, y_pred, average="macro", zero_division=0
        ),
        "recall_macro": recall_score(
            y_true, y_pred, average="macro", zero_division=0
        ),
        "f1_macro": f1_score(
            y_true, y_pred, average="macro", zero_division=0
        )
    }


def prepare_bayesian_data(X_train, X_test):
    train = X_train.copy()
    test = X_test.copy()

    for col in train.columns:
        if pd.api.types.is_numeric_dtype(train[col]):
            train_values = train[col].fillna(train[col].median())

            _, bins = pd.qcut(
                train_values,
                q=3,
                retbins=True,
                duplicates="drop"
            )

            bins[0] = -np.inf
            bins[-1] = np.inf

            train[col] = pd.cut(
                train_values,
                bins=bins,
                labels=False,
                include_lowest=True
            ).astype(str)

            test_values = test[col].fillna(train_values.median())

            test[col] = pd.cut(
                test_values,
                bins=bins,
                labels=False,
                include_lowest=True
            ).astype(str)

        else:
            train[col] = train[col].fillna("Missing").astype(str)
            test[col] = test[col].fillna("Missing").astype(str)

        known_values = set(train[col].unique())
        most_common = train[col].mode()[0]

        test[col] = test[col].apply(
            lambda value: value if value in known_values else most_common
        )

    return train, test


def main():
    if not DATA_PATH.exists():
        raise FileNotFoundError(
            f"Dataset not found: {DATA_PATH}\n"
            "Place xAPI-Edu-Data.csv inside the data folder."
        )

    df = pd.read_csv(DATA_PATH)

    if TARGET not in df.columns:
        raise ValueError("The target column 'Class' was not found.")

    df = df.drop_duplicates().reset_index(drop=True)
    df = df.dropna(subset=[TARGET])

    X = df.drop(columns=[TARGET])
    y = df[TARGET].astype(str)

    X_train, X_test, y_train, y_test = train_test_split(
        X,
        y,
        test_size=0.30,
        random_state=RANDOM_STATE,
        stratify=y
    )

    # Model 1: Random Forest
    numeric_features = X.select_dtypes(
        include=["number"]
    ).columns.tolist()

    categorical_features = X.select_dtypes(
        exclude=["number"]
    ).columns.tolist()

    numeric_pipeline = Pipeline([
        ("imputer", SimpleImputer(strategy="median"))
    ])

    categorical_pipeline = Pipeline([
        ("imputer", SimpleImputer(strategy="most_frequent")),
        ("encoder", OneHotEncoder(handle_unknown="ignore"))
    ])

    preprocessor = ColumnTransformer([
        ("numeric", numeric_pipeline, numeric_features),
        ("categorical", categorical_pipeline, categorical_features)
    ])

    rf_model = Pipeline([
        ("preprocessor", preprocessor),
        ("classifier", RandomForestClassifier(
            n_estimators=300,
            random_state=RANDOM_STATE,
            class_weight="balanced"
        ))
    ])

    rf_model.fit(X_train, y_train)
    rf_predictions = rf_model.predict(X_test)

    # Model 2: Bayesian Network
    bn_train, bn_test = prepare_bayesian_data(X_train, X_test)
    bn_train[TARGET] = y_train.values

    edges = [(TARGET, col) for col in X.columns]
    bn_model = DiscreteBayesianNetwork(edges)

    # pgmpy-compatible BDeu parameter estimation
    bn_estimator = BayesianEstimator(bn_model, bn_train)
    bn_model.add_cpds(
        *bn_estimator.get_parameters(
            prior_type="BDeu",
            equivalent_sample_size=5
        )
    )

    inference = VariableElimination(bn_model)
    bn_predictions = []

    for _, row in bn_test.iterrows():
        evidence = row.to_dict()
        result = inference.map_query(
            variables=[TARGET],
            evidence=evidence,
            show_progress=False
        )
        bn_predictions.append(result[TARGET])

    # Evaluation
    results = [
        evaluate_model("Random Forest", y_test, rf_predictions),
        evaluate_model("Bayesian Network", y_test, bn_predictions)
    ]

    results_df = pd.DataFrame(results)
    results_df.to_csv(RESULTS_DIR / "model_comparison.csv", index=False)

    with open(RESULTS_DIR / "classification_reports.txt", "w") as file:
        file.write("RANDOM FOREST\n")
        file.write(classification_report(y_test, rf_predictions))
        file.write("\nBAYESIAN NETWORK\n")
        file.write(classification_report(y_test, bn_predictions))

    labels = sorted(y.unique())

    pd.DataFrame(
        confusion_matrix(y_test, rf_predictions, labels=labels),
        index=labels,
        columns=labels
    ).to_csv(RESULTS_DIR / "rf_confusion_matrix.csv")

    pd.DataFrame(
        confusion_matrix(y_test, bn_predictions, labels=labels),
        index=labels,
        columns=labels
    ).to_csv(RESULTS_DIR / "bn_confusion_matrix.csv")

    print("\nMODEL COMPARISON")
    print(results_df.to_string(index=False))
    print("\nResults saved in:", RESULTS_DIR)


if __name__ == "__main__":
    main()
