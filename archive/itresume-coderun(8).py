from pathlib import Path
import csv

path = Path(__file__).parent / "itresume-coderun(8).csv"
print("Путь:", path)
print("Существует:", path.exists())

with open(path, newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    rows = list(reader)

print("Прочитано строк:", len(rows))
print(rows[0])
