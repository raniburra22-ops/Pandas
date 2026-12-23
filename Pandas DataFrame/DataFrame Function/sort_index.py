import numpy as np
import pandas as pd

marks = {
    'maths':67,
    'english':57,
    'science':89,
    'hindi':100
}
marks_series = pd.Series(marks)
print(marks_series.sort_index(ascending=False))

movies = pd.read_csv("Pandas DataFrame/Create DataFrame/movies (1).csv")
print(movies.sort_index(ascending=False))