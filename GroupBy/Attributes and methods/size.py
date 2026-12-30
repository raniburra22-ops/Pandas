# Find items in each groups -> size
import pandas as pd
movies = pd.read_csv("GroupBy/imdb-top-1000.csv")
print(movies.groupby('Genre').size())
print(movies['Genre'].value_counts())