import pandas as pd
movies = pd.read_csv("GroupBy/imdb-top-1000.csv")
genres = movies.groupby('Genre')
print(genres.agg(
    {
        'Runtime' : 'mean',
        'IMDB_Rating' : 'mean',
        'No_of_Votes' : 'sum',
        'Gross' : 'sum',
        'Metascore' : 'min'
}
))