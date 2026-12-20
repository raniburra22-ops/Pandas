import numpy as np
import pandas as pd

# Action movies with rating higher than 7.5
movies = pd.read_csv("Pandas DataFrame/Create DataFrame/movies (1).csv")
mask1 = movies['genres'].str.split('|').apply(lambda x:'Action' in x)
mask2 = movies['imdb_rating'] > 7.5
print(movies[mask1 & mask2])