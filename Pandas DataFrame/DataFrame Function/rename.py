import numpy as np
import pandas as pd

movies = pd.read_csv("Pandas DataFrame/Create DataFrame/movies (1).csv")
print(movies.set_index('title_x',inplace=True))
print(movies.rename(columns={'imdb_id':'imdb', 'poster_path':'link'},inplace=True))
print(movies.rename(index={'Uri: The Surgical Strike':'Uri', 'Battalion 609':'Battalion'}))