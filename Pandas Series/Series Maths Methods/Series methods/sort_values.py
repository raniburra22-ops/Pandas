import pandas as pd
df = pd.read_csv('Series using read_csv.py/kohli_ipl.csv', index_col='match_no')
vk = df.squeeze()

# Ascending
print(vk.sort_values())

# Descending
print(vk.sort_values(ascending=False))


# Method chaining
print(vk.sort_values(ascending=False).head(1).values[0])
