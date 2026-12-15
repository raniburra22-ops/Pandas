import pandas as pd
df = pd.read_csv('Series using read_csv.py/kohli_ipl.csv', index_col='match_no')
# Head gives top 5 rows
print(df.head())
# Tail gives last 5 rows
print(df.tail())
