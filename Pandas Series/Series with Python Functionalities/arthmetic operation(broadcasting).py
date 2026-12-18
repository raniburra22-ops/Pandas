import numpy as np
import pandas as pd

marks = {
    'maths' : 67,
    'english' : 57,
    'science' : 89,
    'hindi' : 100
}
marks_series = pd.Series(marks)
print(100 + marks_series)
print(100 - marks_series)
