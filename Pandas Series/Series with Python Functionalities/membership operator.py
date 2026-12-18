import pandas as pd
df = pd.read_csv("Pandas Series/Series Maths Methods/Series using read_csv.py/bollywood.csv", index_col='movie')
bolly = df.squeeze()
print('2 States (2014 film)' in bolly)
# membership operator works on only index not value
print('Alia Bhatt' in bolly.values)