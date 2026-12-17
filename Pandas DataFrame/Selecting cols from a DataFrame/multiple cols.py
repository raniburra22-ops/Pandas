import numpy as np
import pandas as pd
movies = pd.read_csv("Pandas DataFrame/Create DataFrame/movies (1).csv")
print(type(movies[['title_x', 'year_of_release', 'actors']])) #user decide the order of columns 
print(movies[['title_x', 'year_of_release', 'actors']])


