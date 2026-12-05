import pandas as pd
from pathlib import Path

# --- Чтение данных ---
path = Path(__file__).parent / "itresume-users.csv"
USERS = pd.read_csv(path, parse_dates=["date_joined"])

# --- Создаём столбец с кварталом ---
USERS["period"] = USERS["date_joined"].dt.to_period("Q")

# --- Группируем по кварталам и считаем строки ---
quarter_counts = USERS.groupby("period").size()

print(quarter_counts)