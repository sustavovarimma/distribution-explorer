import pandas as pd
from pathlib import Path

path = Path(__file__).parent / "itresume-coderun(8).csv"
CODE_RUN = pd.read_csv(path, parse_dates=["created_at"])

# По дате: от старых к новым
sorted_by_date = CODE_RUN.sort_values(by="created_at", ascending=True)
print(sorted_by_date.head())

# По user_id: от большего к меньшему
sorted_by_user = CODE_RUN.sort_values(by="user_id", ascending=False)
print(sorted_by_user.head())
