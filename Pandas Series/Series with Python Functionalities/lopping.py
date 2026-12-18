import pandas as pd
df = pd.read_csv("Pandas Series/Series Maths Methods/Series using read_csv.py/bollywood.csv", index_col='movie')
bolly = df.squeeze()
for i in bolly.index:
    print(i)