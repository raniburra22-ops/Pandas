import numpy as np
import pandas as pd

# String
country = ['India', 'Pakistan', 'USA', 'Nepal', 'Srilanka']
print(pd.Series(country))

# Integers
runs = [13,24,56,78,100]
print(pd.Series(runs))

# Custom index
marks = [67,57,89,100]
subjects = ['maths', 'english', 'science', 'hindi']
print(pd.Series(marks, index=subjects))

# Setting a name
marks = pd.Series(marks, index=subjects, name='Rani ke marks')
print(marks)
