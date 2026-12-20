import numpy as np
import pandas as pd

movies = pd.read_csv("Pandas DataFrame/Create DataFrame/movies (1).csv")
movies.dropna(inplace=True)

movies['lead actor'] = movies['actors'].str.split('|').apply(lambda x:x[0])
print(movies.head(2))