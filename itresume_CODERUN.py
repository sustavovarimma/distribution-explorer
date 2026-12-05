import numpy as np
import pandas as pd
from pathlib import Path

path = Path(__file__).parent

# --- 1. Читаем USERS и строим cluster_sample (20 клиентов из 3 компаний) ---
USERS = pd.read_csv(path / "itresume-users.csv", parse_dates=["date_joined"])

company_counts = USERS["company_id"].value_counts()
selected_companies = company_counts.sample(n=3, random_state=42).index.to_list()

sizes = company_counts.loc[selected_companies]
shares = sizes / sizes.sum()
N = 20
n_per_company = (shares * N).round().astype(int)
diff = N - n_per_company.sum()
if diff != 0:
    n_per_company[n_per_company.idxmax()] += diff
n_per_company = np.minimum(n_per_company, sizes)

parts = []
for comp in selected_companies:
    group = USERS[USERS["company_id"] == comp]
    parts.append(group.sample(n=int(n_per_company[comp]), random_state=42))
cluster_sample = pd.concat(parts, ignore_index=True)

print("cluster_sample:", len(cluster_sample), "строк")

# --- 2. Читаем CODERUN и фильтруем по выбранным клиентам ---
CODERUN = pd.read_csv(path / "itresume-coderun(8).csv", parse_dates=["created_at"])
selected_ids = cluster_sample["id"].tolist()
CODERUN_subset = CODERUN[CODERUN["user_id"].isin(selected_ids)].copy()
print("Запусков у выбранных клиентов:", len(CODERUN_subset))

# --- 3. Стратифицированная выборка: по 1 строке на каждый день ---
CODERUN_subset["date"] = CODERUN_subset["created_at"].dt.date
stratified_by_day = (
    CODERUN_subset
    .groupby("date", group_keys=False)
    .sample(n=1, random_state=42)
)

print("\nУникальных дней:", CODERUN_subset["date"].nunique())
print("Строк в выборке:", len(stratified_by_day))
print(stratified_by_day.head())