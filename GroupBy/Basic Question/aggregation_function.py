import pandas as pd
import numpy as np

movies = pd.read_csv("GroupBy/imdb-top-1000.csv")

# Group BY apply for categorical data
genres = movies.groupby('Genre')

# Applying builtin aggregation function on groupby objects
print(genres.min())