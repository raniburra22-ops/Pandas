import numpy as np
import pandas as pd
movies = pd.read_csv("Pandas DataFrame/Create DataFrame/movies (1).csv")
print(movies.iloc[0:3,0:3])