# Find the genre with highest avg IMDB rating

import pandas as pd

movies = pd.read_csv("GroupBy/imdb-top-1000.csv")
print(movies.groupby('Genre')['IMDB_Rating'].mean().sort_values(ascending=False).head(1))