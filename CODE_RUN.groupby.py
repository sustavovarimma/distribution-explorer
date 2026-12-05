import pandas as pd
from pathlib import Path

path = Path(__file__).parent / "itresume-coderun(8).csv"
CODE_RUN = pd.read_csv(path, parse_dates=["created_at"])

stratified_sample = (
    CODE_RUN.groupby("problem_id", group_keys=False)
    .sample(frac=0.5, random_state=42)
)

print("Полный набор:", CODE_RUN.shape)
print("Выборка 50%:", stratified_sample.shape)
print("Уникальных problem_id в ГС:", CODE_RUN["problem_id"].nunique())
print("Уникальных problem_id в выборке:", stratified_sample["problem_id"].nunique())

# Пропорции групп должны совпадать с ГС (расхождение ~0)
full = CODE_RUN["problem_id"].value_counts(normalize=True)
samp = stratified_sample["problem_id"].value_counts(normalize=True)
print("Макс. расхождение долей:", (full - samp).abs().max())

print(stratified_sample.head())