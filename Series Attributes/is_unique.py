import numpy as np
import pandas as pd

marks = {
    'maths' : 67,
    'english' : 57,
    'science' : 89,
    'hindi' : 100
}
marks_series = pd.Series(marks, name = 'Rani ke marks')
print(marks_series.is_unique)

print(pd.Series([1,1,2,3,4,5,5]).is_unique)