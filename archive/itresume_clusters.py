import pandas as pd
from pathlib import Path

# --- Чтение данных ---
path = Path(__file__).parent / "itresume-users.csv"
USERS = pd.read_csv(path, parse_dates=["date_joined"])

# --- Столбец с кварталом ---
USERS["period"] = USERS["date_joined"].dt.to_period("Q")

# --- Распределение по кварталам ---
quarter_counts = USERS.groupby("period").size()
print("Распределение по кварталам:")
print(quarter_counts)

# --- Случайно выбираем 2 периода ---
periods = quarter_counts.index.to_list()
selected_periods = pd.Series(periods).sample(n=2, random_state=42).to_list()
print("\nВыбранные периоды:", selected_periods)

# --- Берём ВСЕХ пользователей из выбранных периодов ---
selected_users = USERS[USERS["period"].isin(selected_periods)].copy()

print("\nВсего пользователей в выбранных периодах:", len(selected_users))
print("\nРаспределение внутри выборки:")
print(selected_users["period"].value_counts().sort_index())

print("\nПервые строки:")
print(selected_users[["id", "username", "date_joined", "company_id", "period"]].head())