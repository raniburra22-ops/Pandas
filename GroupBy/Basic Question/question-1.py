# Find the top 3 genres by total earning

import pandas as pd

movies = pd.read_csv("GroupBy/imdb-top-1000.csv")
print(movies.groupby("Genre").sum()['Gross'].sort_values(ascending=False).head(3))

#                                      OR

print(movies.groupby('Genre')['Gross'].sum().sort_values(ascending=False).head(3))