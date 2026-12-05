import pandas as pd
from pathlib import Path

path = Path(__file__).parent / "itresume-coderun(8).csv"
CODE_RUN = pd.read_csv(path, parse_dates=["created_at"])

# Выбираем каждый пятый элемент, начиная с нулевого
sys_sample_0_5 = CODE_RUN.iloc[::5]

# Выбираем каждый пятый элемент, начиная с третьего
sys_sample_3_5 = CODE_RUN.iloc[3::5]

print("Полный набор:", len(CODE_RUN))
print("0::5 →", len(sys_sample_0_5))
print("3::5 →", len(sys_sample_3_5))
print()
print("Первые строки 0::5:")
print(sys_sample_0_5.head())
print()
print("Первые строки 3::5:")
print(sys_sample_3_5.head())
