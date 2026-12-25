import pandas as pd
import numpy as np
temp = pd.Series([10,20,30,40,50])
print(temp)

def sigmoid(value):
    return 1/1+np.exp(-value)
print(temp.apply(sigmoid))

points_df = pd.DataFrame (
    {
        '1st point' : [(3,4),(-6,5),(0,0),(-10,1),(4,5)],
        '2nd point' : [(-3,4),(0,0),(2,2),(10,10),(1,1)]
    }
)
print(points_df)

def euclidean(row):
    pt_A = row['1st point']
    pt_B = row['2nd point']
    return ((pt_A[0] - pt_B[1])**2 + (pt_A[1] - pt_B[1])**2)**0.5

points_df['distance'] =  points_df.apply(euclidean,axis=1)
print(points_df)