from pathlib import Path
import csv

path = Path(__file__).parent / "itresume-users.csv"
print("Путь:", path)
print("Существует:", path.exists())

with open(path, newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    rows = list(reader)

print("Прочитано строк:", len(rows))
for row in rows[:3]:
    print(row)
