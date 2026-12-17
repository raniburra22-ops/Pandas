import pandas as pd
df = pd.read_csv('Series using read_csv.py/bollywood.csv', index_col='movie')
movies = df.squeeze()
print(movies.sort_index(inplace=True))