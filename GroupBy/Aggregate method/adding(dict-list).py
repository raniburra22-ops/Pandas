import pandas as pd
movies = pd.read_csv("GroupBy/imdb-top-1000.csv")
genres = movies.groupby('Genre')
print(genres.agg(
    {
        'Runtime' : ['min','mean'],
        'IMDB_Rating' : 'mean',
        'No_of_Votes' : ['sum','max'],
        'Gross' : 'sum',
        'Metascore' : 'min'
}
))