import numpy as np
import pandas as pd

marks = {
    'maths' : 67,
    'english' : 57,
    'science' : 89,
    'hindi' : 100
}
marks_series = pd.Series(marks)
marks_series['sst'] = 90
print(list(marks_series))
print(dict(marks_series))
