# Find no. of 50's and 100's scored by kohli.

import pandas as pd
df = pd.read_csv("Pandas Series/Series Maths Methods/Series using read_csv.py/kohli_ipl.csv", index_col='match_no')
vk = df.squeeze()
print(vk[vk >= 50].size)