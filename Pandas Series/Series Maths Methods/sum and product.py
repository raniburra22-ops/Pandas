import pandas as pd
df = pd.read_csv('Series using read_csv.py/subs.csv')
subs = df.squeeze()
print(subs.sum())
print(subs.product())
