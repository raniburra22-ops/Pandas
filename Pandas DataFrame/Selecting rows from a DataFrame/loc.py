import numpy as np
import pandas as pd

student_dict = {
    "name" : ['nitish', 'ankit', 'akshanshu', 'amit', 'ankita', 'praveen'],
    "iq" : [100, 90, 120, 80, 0, 0],
    "marks" : [80, 70, 100, 50, 0, 0],
    "package" : [10, 7, 14, 2, 0, 0]
}
students = pd.DataFrame(student_dict)
print(students.set_index('name', inplace=True))

# loc -> searches using index labels
print(students.loc['nitish'])
print(students.loc['nitish': 'amit':2])
