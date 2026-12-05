import pandas as pd
from pathlib import Path

path = Path(__file__).parent / "itresume-coderun(8).csv"
CODE_RUN = pd.read_csv(path, parse_dates=["created_at"])

sample = CODE_RUN.sample(n=10000, replace=True, random_state=42)

print("Исходный размер:", CODE_RUN.shape)
print("Размер выборки:", sample.shape)
print(sample.head())
