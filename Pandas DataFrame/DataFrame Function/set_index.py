import numpy as np
import pandas as pd

batsman = pd.read_csv("Pandas DataFrame/Create DataFrame/batsman_runs_ipl.csv")
print(batsman.set_index('batter',inplace=True))
print(batsman)