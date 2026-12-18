import pandas as pd
df = pd.read_csv('Pandas Series/Series Maths Methods/Series using read_csv.py/bollywood.csv', index_col='movie')
movies = df.squeeze()
print(movies['2 States (2014 film)'])