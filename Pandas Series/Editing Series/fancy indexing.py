import pandas as pd
runs = [13,24,56,78,100]
runs_ser = pd.Series(runs)
print(runs_ser[[0,3,4]] == [0,0,0])
print(runs_ser)