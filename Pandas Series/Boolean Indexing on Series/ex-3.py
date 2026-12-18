# Count the number of day when I had more than 200 subs a day.

import pandas as pd
df = pd.read_csv('Pandas Series/Series Maths Methods/Series using read_csv.py/subs.csv')
subs = df.squeeze()
print(subs[subs > 200].size)