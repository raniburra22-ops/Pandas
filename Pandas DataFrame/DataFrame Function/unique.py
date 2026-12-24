import numpy as np
import pandas as pd

temp = pd.Series([1,1,2,2,3,3,4,4,5,5,np.nan,np.nan])
print(temp.unique())

ipl = pd.read_csv("Pandas DataFrame/Create DataFrame/ipl-matches.csv")
print(len(ipl['Season'].unique())) #unique count nan value
print(ipl['Season'].nunique()) #nunique not count the nan value
