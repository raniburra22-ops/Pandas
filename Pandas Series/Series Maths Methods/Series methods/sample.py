import pandas as pd
df = pd.read_csv('Series using read_csv.py/bollywood.csv', index_col='movie')
bolly = df.squeeze()
print(bolly.sample(5))