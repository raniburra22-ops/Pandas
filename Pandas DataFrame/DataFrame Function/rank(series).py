import numpy as np
import pandas as pd
# rank(only for series)
batsman = pd.read_csv("Pandas DataFrame/Create DataFrame/batsman_runs_ipl.csv")
batsman['batting_rank'] = batsman['batsman_run'].rank(ascending=False)
print(batsman.sort_values('batting_rank'))