import pandas as pd
runs = [13,24,56,78,100]
runs_ser = pd.Series(runs)
print(runs_ser[2:4] == [100, 100])
print(runs_ser)