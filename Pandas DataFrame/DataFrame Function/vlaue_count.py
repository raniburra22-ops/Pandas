import numpy as np
import pandas as pd

marks = pd.DataFrame([
    [100,80,10],
    [90,70,7],
    [120,100,14],
    [80,70,14],
    [80,70,14]
],columns=['iq', 'marks', 'package'])

print(marks.value_counts())

ipl = pd.read_csv("Pandas DataFrame/Create DataFrame/ipl-matches.csv")

# 1. Find which player has won most pote -> in finals and qualifiers.
print(ipl[~ipl['MatchNumber'].str.isdigit()]['MatchNumber'].value_counts())

# 2. Toss decision plot.
print(ipl['TossDecision'].value_counts().plot(kind='pie'))

# 3. How many matches each team has played
print((ipl['Team2'].value_counts() + ipl['Team1'].value_counts()).sort_values(ascending=False))
