# SkillCraft Player Analysis

## Dataset
SkillCraft1 Master Table Dataset (StarCraft 2 players), from the UCI Machine Learning Repository.
Link: https://archive.ics.uci.edu/dataset/272/skillcraft1+master+table+dataset
The file is in data/SkillCraft1_Dataset.csv.

## How to run
1. Install the libraries: pip install pandas numpy
2. Run: python analysis.py

## Findings
The dataset has 3,395 StarCraft 2 players and 20 columns. Age, HoursPerWeek and TotalHours had about 55 to 57 missing values each, which I filled with the median. Players in higher leagues are much faster: the mean APM rises from about 59.5 in league 1 to about 267.3 in league 8. The fastest player has an APM of about 389.8 and is only 16 years old. In total, 734 players have an APM above 150.

## Limitation
Leagues 7 and 8 contain only 35 and 55 players, so their averages are less reliable than the averages of the other leagues.

## About the columns
APM means actions per minute, and LeagueIndex is the player's league level from 1 to 8.