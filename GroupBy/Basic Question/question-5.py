# Find number of movies done by each actor

import pandas as pd

movies = pd.read_csv("GroupBy/imdb-top-1000.csv")
print(movies.groupby('Star1')['Series_Title'].count().sort_values(ascending=False))