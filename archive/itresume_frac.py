import pandas as pd
from pathlib import Path

# --- Чтение данных ---
path = Path(__file__).parent / "itresume-users.csv"
USERS = pd.read_csv(path, parse_dates=["date_joined"])
USERS["period"] = USERS["date_joined"].dt.to_period("Q")

# --- Шаг 1: случайно выбираем кластеры (кварталы) ---
quarter_counts = USERS.groupby("period").size()
clusters = pd.Series(quarter_counts.index).sample(n=2, random_state=42).to_list()
print("Выбранные кластеры:", clusters)

# --- Шаг 2: все пользователи из выбранных кластеров (серийная выборка) ---
serial_sample = USERS[USERS["period"].isin(clusters)].copy()
print("Серийная выборка:", len(serial_sample))

# --- Шаг 3: стратифицированная выборка внутри кластеров, frac ---
cluster_sample = (
    serial_sample
    .groupby("period", group_keys=False)
    .sample(frac=0.5, random_state=42)
)

print("\nКластерная выборка (frac=0.5):", len(cluster_sample))
print(cluster_sample["period"].value_counts().sort_index())
print(cluster_sample.head())