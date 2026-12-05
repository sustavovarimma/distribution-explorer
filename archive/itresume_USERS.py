import numpy as np
import pandas as pd
from pathlib import Path

# --- Чтение данных ---
path = Path(__file__).parent / "itresume-users.csv"
USERS = pd.read_csv(path, parse_dates=["date_joined"])

# --- Шаг 1: случайно выбираем 3 компании ---
company_counts = USERS["company_id"].value_counts()
selected_companies = company_counts.sample(n=3, random_state=42).index.to_list()
print("Выбранные компании:", selected_companies)
print("Их размеры в ГС:")
print(company_counts.loc[selected_companies])

# --- Шаг 2: пропорции этих компаний между собой ---
sizes = company_counts.loc[selected_companies]
shares = sizes / sizes.sum()
print("\nДоли внутри выбранных компаний:")
print(shares.round(3))

# --- Шаг 3: сколько взять из каждой компании (в сумме 20) ---
N = 20
n_per_company = (shares * N).round().astype(int)

# Корректировка суммы до ровно N
diff = N - n_per_company.sum()
if diff != 0:
    n_per_company[n_per_company.idxmax()] += diff

# Защита: не больше, чем есть в компании
n_per_company = np.minimum(n_per_company, sizes)
print("\nСколько берём из каждой компании:")
print(n_per_company)

# --- Шаг 4: кластерная выборка через groupby.apply ---
cluster_sample = (
    USERS[USERS["company_id"].isin(selected_companies)]
    .groupby("company_id", group_keys=False)
    .apply(lambda x: x.sample(n=int(n_per_company[x.name]), random_state=42))
    .reset_index(drop=True)
)

# --- Запасной вариант, если company_id потерялся (pandas 3.0) ---
if "company_id" not in cluster_sample.columns:
    print("\n[!] company_id потерялся в groupby.apply — используем цикл")
    parts = []
    for comp in selected_companies:
        group = USERS[USERS["company_id"] == comp]
        parts.append(group.sample(n=int(n_per_company[comp]), random_state=42))
    cluster_sample = pd.concat(parts, ignore_index=True)

# --- Проверки ---
print("\nРазмер выборки:", len(cluster_sample))
print("Компаний в выборке:", cluster_sample["company_id"].nunique())
print("Дубликатов id:", cluster_sample["id"].duplicated().sum())
print("\nРаспределение по компаниям:")
print(cluster_sample["company_id"].value_counts().sort_index())
print("\nПервые строки:")
print(cluster_sample.head())