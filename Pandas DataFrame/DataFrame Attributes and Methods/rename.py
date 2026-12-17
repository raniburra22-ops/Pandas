import numpy as np
import pandas as pd

student_data = [
    [100, 80, 10],
    [90, 70, 7],
    [120, 100, 14],
    [80, 50, 2]
]

df = pd.DataFrame(student_data, columns=["iq", "marks", "package"])
print(df.rename(columns={'marks' :'percentage', 'package' : 'lpa'},inplace=True))