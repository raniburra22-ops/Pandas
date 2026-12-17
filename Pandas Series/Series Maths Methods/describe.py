import pandas as pd
df = pd.read_csv('Series using read_csv.py/kohli_ipl.csv', index_col='match_no')
ipl = df.squeeze()
print(ipl.describe())
