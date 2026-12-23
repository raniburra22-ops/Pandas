import numpy as np
import pandas as pd

batsman = pd.read_csv("Pandas DataFrame/Create DataFrame/batsman_runs_ipl.csv")
batsman['batting_rank'] = batsman['batsman_run'].rank(ascending=False)
print(batsman.set_index('batter',inplace=True))
print(batsman.reset_index())
print(batsman)

# How to replace existing index without loosing
print(batsman.reset_index().set_index('batting_rank'))

# Series to dataFrame using reset_index
# marks_series.reset_index()