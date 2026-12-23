import numpy as np
import pandas as pd

x = pd.Series([12,14,1,56,89])
print(x.sort_values(ascending=False))

movies = pd.read_csv("Pandas DataFrame/Create DataFrame/movies (1).csv")
print(movies.sort_values('title_x', ascending=False))
# na_position'first', inplace=True-> parmanentally change
print(movies.sort_values(['year_of_release', 'title_x'],ascending=[True,False]))