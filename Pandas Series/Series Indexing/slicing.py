import pandas as pd
df = pd.read_csv("Pandas Series/Series Maths Methods/Series using read_csv.py/kohli_ipl.csv")
vk = df.squeeze()
print(vk[5:16])
print(vk[::2])
