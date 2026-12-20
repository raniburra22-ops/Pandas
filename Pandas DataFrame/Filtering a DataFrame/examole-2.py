import numpy as np
import pandas as pd

# How many super over finishes have occured.
ipl = pd.read_csv("Pandas DataFrame/Create DataFrame/ipl-matches.csv")
print(ipl[ipl['SuperOver'] == 'Y'].shape[0])