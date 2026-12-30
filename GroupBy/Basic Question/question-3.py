# Find director with most popularity

import pandas as pd

movies = pd.read_csv("GroupBy/imdb-top-1000.csv")

print(movies.groupby('Director')['No_of_Votes'].sum().sort_values(ascending=False).head(1))