import pandas as pd
from pathlib import Path
from random import randint, seed

seed(42)  # для воспроизводимости; уберите, если нужен случайный старт каждый раз

path = Path(__file__).parent / "itresume-coderun(8).csv"
CODE_RUN = pd.read_csv(path, parse_dates=["created_at"])

k = randint(0, 4)
n = 5
sys_sample_k_5 = CODE_RUN.iloc[k::n]

print(f"k = {k}, n = {n}")
print("Полный набор:", len(CODE_RUN))
print("Выборка:", len(sys_sample_k_5))
print(sys_sample_k_5.head())