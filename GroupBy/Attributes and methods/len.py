# Find total number of groups -> len
import pandas as pd
movies = pd.read_csv("GroupBy/imdb-top-1000.csv")
print(len(movies.groupby('Genre')))