import numpy as np
import pandas as pd

# How many matches has csk won in kolkata.
ipl = pd.read_csv("Pandas DataFrame/Create DataFrame/ipl-matches.csv")
print(ipl[(ipl['City'] == 'Kolkata') & (ipl['WinningTeam'] == 'Chennai Super Kings')].shape[0])