import numpy as np
import pandas as pd
from pathlib import Path

# --- Чтение данных ---
path = Path(__file__).parent / "itresume-coderun(8).csv"
df = pd.read_csv(path, parse_dates=["created_at"])

print("Полный набор:", df.shape)
print("Колонки:", list(df.columns))

# --- Пропорциональная стратифицированная выборка на N строк ---
N = 1000
total = len(df)
sizes = df["problem_id"].value_counts()

n_per_group = (N * sizes / total).round().astype(int).clip(lower=1)
n_per_group = np.minimum(n_per_group, sizes)

stratified_proportional = (
    df.groupby("problem_id", group_keys=False)
    .apply(
        lambda x: x.sample(n=n_per_group[x.name], random_state=42),
        include_groups=False,
    )
    .reset_index()          # <-- БЕЗ drop=True: problem_id вернётся из индекса
)

# Если после reset_index problem_id остался индексом, переименуем
if "problem_id" not in stratified_proportional.columns:
    stratified_proportional = stratified_proportional.rename(columns={"index": "problem_id"})

print("Запрошено N:", N)
print("Получено строк:", len(stratified_proportional))
print("Групп в ГС:", df["problem_id"].nunique())
print("Групп в выборке:", stratified_proportional["problem_id"].nunique())
print("Дубликатов id:", stratified_proportional["id"].duplicated().sum())

full = df["problem_id"].value_counts(normalize=True)
samp = stratified_proportional["problem_id"].value_counts(normalize=True)
print("Макс. расхождение долей:", (full - samp).abs().max())
print(stratified_proportional.head())