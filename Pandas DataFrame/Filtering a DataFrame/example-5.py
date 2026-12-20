import numpy as np
import pandas as pd

# Movies with rating higher than 8 and votes > 10000.
movies = pd.read_csv("Pandas DataFrame/Create DataFrame/movies (1).csv")
print(movies[(movies['imdb_rating'] > 8) & (movies['imdb_votes'] > 10000)].shape[0])