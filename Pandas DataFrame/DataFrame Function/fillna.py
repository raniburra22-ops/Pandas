import numpy as np
import pandas as pd

student_info = {
    'name': ['nitish','ankit','rupesh',np.nan,'mntyunjay',np.nan,'rishab',np.nan,'aditya',np.nan],
    'college': ['bit','iit','vit',np.nan,np.nan,'vsi','ssit',np.nan,np.nan,'git'],
    'branch': ['eee','it','cse',np.nan,'me','ce','civ','cse','bio',np.nan],
    'cgpa': [6.66,8.25,6.41,np.nan,5.60,9.00,7.40,10.00,7.40,np.nan],
    'package': [4.0,5.0,6.0,np.nan,6.0,7.0,8.0,9.0,np.nan,np.nan]
}

students = pd.DataFrame(student_info)
print(students['name'].fillna('unknown')) # series
print(students.fillna(0)) # dataframe
print(students['package'].fillna(students['package'].mean()))
#print(students['name'].fillna())