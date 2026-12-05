import pandas as pd
from pathlib import Path

path = Path(__file__).parent / "itresume-coderun(8).csv"

CODE_RUN = pd.read_csv(path, parse_dates=["created_at"])

print("Всего строк:", len(CODE_RUN))
print("Колонки:", list(CODE_RUN.columns))
print(CODE_RUN.head())

sample = CODE_RUN.sample(n=10000, random_state=42)
print("Размер выборки:", sample.shape)
print(sample.head())