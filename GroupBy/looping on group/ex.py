import pandas as pd
movies = pd.read_csv("GroupBy/imdb-top-1000.csv")
genres = movies.groupby('Genre')

# Find the highest rated movie of each genre

df = pd.DataFrame(columns=movies.columns)
for group,data in genres:
    #print(type(group),type(data))
    #print(data['IMDB_Rating'].max())
    #print(data[data['IMDB_Rating'] == data['IMDB_Rating'].max()])
    df = df.conc(data[data['IMDB_Rating'] == data['IMDB_Rating'].max()])
print(df)
 