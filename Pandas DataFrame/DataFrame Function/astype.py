import numpy as np
import pandas as pd

ipl = pd.read_csv("Pandas DataFrame/Create DataFrame/ipl-matches.csv")
#print(ipl.info())
ipl['ID'] = ipl['ID'].astype('int32')
ipl['Season'] = ipl['Season'].astype('category')
ipl['Team1'] = ipl['Team1'].astype('category')
ipl['Team2'] = ipl['Team2'].astype('category')

print(ipl.info())
