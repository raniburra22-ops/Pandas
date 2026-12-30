# first()/last() -> nth item
import pandas as pd
movies = pd.read_csv("GroupBy/imdb-top-1000.csv")
genres = movies.groupby('Genre')
print(genres.first())
print(genres.last())
print(genres.nth(6))