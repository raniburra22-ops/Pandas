import pandas as pd
df = pd.read_csv('Series using read_csv.py/subs.csv')
subs = df.squeeze()
print(subs.mean())

df = pd.read_csv("Series using read_csv.py/kohli_ipl.csv")
vk = df.squeeze()
print(vk.median())

df = pd.read_csv('Series using read_csv.py/bollywood.csv', index_col='movie')
bolly = df.squeeze()
print(bolly.mode())

print(subs.std())
print(vk.var())

