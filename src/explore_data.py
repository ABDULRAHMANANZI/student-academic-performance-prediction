
from pathlib import Path
import pandas as pd

DATA = Path(__file__).resolve().parents[1] / "data" / "xAPI-Edu-Data.csv"

df = pd.read_csv(DATA)

print("Shape:", df.shape)
print("Missing cells:", int(df.isna().sum().sum()))
print("Exact duplicate rows:", int(df.duplicated().sum()))
print("Target counts:\n", df["Class"].value_counts())
print("Target proportions:\n", df["Class"].value_counts(normalize=True).round(4))
