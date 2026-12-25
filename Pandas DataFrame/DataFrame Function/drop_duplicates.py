import numpy as np
import pandas as pd

student_dict = {
    "iq" : [100, 90, 120, 80, 80],
    "marks" : [80, 70, 100, 70, 70],
    "package" : [10, 7, 14, 14, 14]
}
marks = pd.DataFrame(student_dict)
print(marks.duplicated().sum())

temp = pd.Series([1,1,1,2,3,3,4,4])
print(temp.drop_duplicates())

print(marks.drop_duplicates(keep='last'))

# Find the last match played by virat kohli in Delhi.

ipl = pd.read_csv("Pandas DataFrame/Create DataFrame/ipl-matches.csv")
ipl['all_players'] = ipl['Team1Players'] + ipl['Team2Players']
print(ipl.head())

def did_kohli_play(players_list):
    return 'V Kohli' in players_list

# print(did_kohli_play(['V Kohli', 'R Sharma', 'S Dhawan']))
# print(ipl['all_players'].apply(did_kohli_play))
ipl['did_kohli_play'] = ipl['all_players'].apply(did_kohli_play)
print(ipl[(ipl['City'] == 'Delhi') & (ipl['did_kohli_play'] == True)].drop_duplicates(subset=['City','did_kohli_play'],keep='first'))
