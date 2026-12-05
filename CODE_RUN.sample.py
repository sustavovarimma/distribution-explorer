import pandas as pd
from pathlib import Path

path = Path(__file__).parent / "itresume-coderun(8).csv"
CODE_RUN = pd.read_csv(path, parse_dates=["created_at"])

sample = CODE_RUN.sample(frac=0.25, random_state=42)

print("Полный набор:", CODE_RUN.shape)
print("Выборка 25%:", sample.shape)
print(sample.head())