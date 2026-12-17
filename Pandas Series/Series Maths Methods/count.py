import pandas as pd
df = pd.read_csv("Series using read_csv.py/kohli_ipl.csv")
vk = df.squeeze()
print(vk.count())