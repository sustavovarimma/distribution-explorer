import pandas as pd
from pathlib import Path

# --- Чтение данных ---
path = Path(__file__).parent / "itresume-coderun(8).csv"
CODE_RUN = pd.read_csv(path, parse_dates=["created_at"])

print("Полный набор:", CODE_RUN.shape)


# ============================================================
# Вариант 1. Ровно 3 строки из каждой группы, с повторами
# (то, что было в вашей строке, но без предупреждений в pandas 3.0)
# ============================================================
stratified_sample = (
    CODE_RUN.groupby("problem_id", group_keys=False)
    .sample(n=3, replace=True, random_state=42)
)

# ============================================================
# Вариант 2. Пропорциональная стратификация: 20% из каждой группы
# (пропорции групп сохраняются как в генеральной совокупности)
# ============================================================
# stratified_sample = (
#     CODE_RUN.groupby("problem_id", group_keys=False)
#     .sample(frac=0.2, random_state=42)
# )

# ============================================================
# Вариант 3. Фиксированный общий размер N с сохранением пропорций
# ============================================================
# N = 5000
# sizes = CODE_RUN["problem_id"].value_counts()
# n_per_group = (sizes / sizes.sum() * N).round().astype(int).clip(lower=1)
#
# stratified_sample = (
#     CODE_RUN.groupby("problem_id", group_keys=False)
#     .apply(lambda x: x.sample(n=min(n_per_group[x.name], len(x)), random_state=42),
#            include_groups=False)
#     .reset_index(drop=True)
# )

# ============================================================
# Вариант 4. До 3 уникальных строк из каждой группы (без повторов)
# ============================================================
# stratified_sample = (
#     CODE_RUN.groupby("problem_id", group_keys=False)
#     .apply(lambda x: x.sample(n=min(3, len(x)), random_state=42),
#            include_groups=False)
#     .reset_index(drop=True)
# )


# --- Проверка результата ---
print("\nРазмер выборки:", len(stratified_sample))
print("Уникальных problem_id в ГС:", CODE_RUN["problem_id"].nunique())
print("Уникальных problem_id в выборке:", stratified_sample["problem_id"].nunique())
print("Дубликатов id в выборке:", stratified_sample["id"].duplicated().sum())

counts = stratified_sample["problem_id"].value_counts()
print("Строк в группе — мин/макс:", counts.min(), counts.max())

# Сравнение долей групп (для варианта 2 расхождение должно быть ~0)
full = CODE_RUN["problem_id"].value_counts(normalize=True)
samp = stratified_sample["problem_id"].value_counts(normalize=True)
print("Макс. расхождение долей:", (full - samp).abs().max())

print("\nПервые строки выборки:")
print(stratified_sample.head())