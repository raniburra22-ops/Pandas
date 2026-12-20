import numpy as np
import pandas as pd

# Find all the final winners.
ipl = pd.read_csv("Pandas DataFrame/Create DataFrame/ipl-matches.csv")
print(ipl.head(2))
mask = ipl['MatchNumber'] == 'Final'
new_df = ipl[mask]
print(new_df[['Season', 'WinningTeam']])

                # OR #

#print(ipl[ipl['MatchNumber'] == 'Final'][['Season', 'WinningTeam']])