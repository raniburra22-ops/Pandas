import numpy as np
import pandas as pd
movies = pd.read_csv("Pandas DataFrame/Create DataFrame/movies (1).csv")
print(movies.duplicated())
ipl = pd.read_csv("Pandas DataFrame/Create DataFrame/ipl-matches.csv")
print(ipl.duplicated().sum())
