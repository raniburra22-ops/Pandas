# get_group -> vs filtering
import pandas as pd
movies = pd.read_csv("GroupBy/imdb-top-1000.csv")
genres = movies.groupby('Genre')
print(genres.get_group('Horror'))
print(genres.get_group('Mystery'))