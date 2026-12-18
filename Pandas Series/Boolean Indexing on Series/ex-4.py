# Find actors who have done more than 20 movies.

import pandas as pd
df = pd.read_csv("Pandas Series/Series Maths Methods/Series using read_csv.py/bollywood.csv", index_col='movie')
bolly = df.squeeze()
num_movies = bolly.value_counts()
print(num_movies[num_movies > 20])