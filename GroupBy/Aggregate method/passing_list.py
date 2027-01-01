import pandas as pd
movies = pd.read_csv("GroupBy/imdb-top-1000.csv")
genres = movies.groupby('Genre')
print(genres.agg(['min','max','sum']))