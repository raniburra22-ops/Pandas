import numpy as np
import pandas as pd

# Toss winner is match winner in percentage.
ipl = pd.read_csv("Pandas DataFrame/Create DataFrame/ipl-matches.csv")
print((ipl[ipl['TossWinner'] == ipl['WinningTeam']].shape[0]/ipl.shape[0])*100)