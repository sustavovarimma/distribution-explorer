import random
import numpy as np
import pandas as pd
from pathlib import Path

# --- Воспроизводимость ---
random.seed(42)
np.random.seed(42)

path = Path(__file__).parent

# --- Чтение данных ---
USERS = pd.read_csv(path / "itresume-users.csv", sep=",")
CODE_RUN = pd.read_csv(path / "itresume-coderun(8).csv", sep=",", parse_dates=["created_at"])

# --- 3 случайные компании ---
clusters = random.sample(USERS["company_id"].unique().tolist(), 3)
print("Компании:", clusters)

# --- Все пользователи из этих компаний ---
USERS_clusters = USERS[USERS["company_id"].isin(clusters)].copy()
print("Пользователей в кластерах:", len(USERS_clusters))

# --- Пропорциональная выборка на N=20 ---
N = 20
sizes = USERS_clusters["company_id"].value_counts()
n_per_company = (N * sizes / sizes.sum()).round().astype(int).clip(lower=1)
n_per_company = np.minimum(n_per_company, sizes)

parts = []
for comp in clusters:
    group = USERS_clusters[USERS_clusters["company_id"] == comp]
    parts.append(group.sample(n=int(n_per_company[comp]), random_state=42))
new_sample = pd.concat(parts, ignore_index=True)
print("Размер new_sample:", len(new_sample))
print(new_sample["company_id"].value_counts().sort_index())

# --- Запуски выбранных пользователей ---
CODE_RUN_new = CODE_RUN[CODE_RUN["user_id"].isin(new_sample["id"])].copy()
print("Запусков у выбранных клиентов:", len(CODE_RUN_new))

# --- Дата (календарный день) ---
CODE_RUN_new["date"] = CODE_RUN_new["created_at"].dt.date

# --- По 1 случайной строке на каждую дату ---
sample = (
    CODE_RUN_new
    .groupby("date", group_keys=False)
    .sample(n=1, random_state=42)
)
print("Уникальных дат:", CODE_RUN_new["date"].nunique())
print("Строк в выборке:", len(sample))
print(sample.head())