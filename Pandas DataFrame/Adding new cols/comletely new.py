import numpy as np
import pandas as pd

movies = pd.read_csv("Pandas DataFrame/Create DataFrame/movies (1).csv")
movies['Country'] = 'India'
print(movies.head(2))