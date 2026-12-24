import pandas as pd
import numpy as np
# The dataset marks missing values with "?"
df = pd.read_csv("data/SkillCraft1_Dataset.csv", na_values="?")

print(df.head())
print(df.shape)
print(df.dtypes)
print(df.isna().sum())

# Age: filled with the median because it is not affected by very old or very young players
df["Age"] = df["Age"].fillna(df["Age"].median())

# HoursPerWeek: filled with the median because a few players play far more hours than the rest
df["HoursPerWeek"] = df["HoursPerWeek"].fillna(df["HoursPerWeek"].median())

# TotalHours: filled with the median because some values are very large and would pull the mean up
df["TotalHours"] = df["TotalHours"].fillna(df["TotalHours"].median())

print(df.isna().sum())

# loc: select rows 0 to 4 and two columns by name
print(df.loc[0:4, ["Age", "APM"]])

# iloc: select the first 5 rows and the first 3 columns by position
print(df.iloc[0:5, 0:3])

# Filter: players older than 25 whose APM is above 100
fast_players = df[(df["Age"] > 25) & (df["APM"] > 100)]
print(fast_players.shape)
print(fast_players[["Age", "APM"]].head())

# New column: APM divided by hours per week, to compare speed with how much a player plays
df["APM_per_hour"] = df["APM"] / df["HoursPerWeek"]
print(df[["APM", "HoursPerWeek", "APM_per_hour"]].head())

# Sort players by APM from highest to lowest and show the top 5
top_players = df.sort_values("APM", ascending=False)
print(top_players[["GameID", "LeagueIndex", "Age", "APM"]].head(5))

# Group players by league level and calculate the mean APM and the number of players
league_stats = df.groupby("LeagueIndex")["APM"].agg(["mean", "count"])
print(league_stats)

# Convert the APM column to a NumPy array and calculate basic statistics
apm = df["APM"].to_numpy()
print("Mean:", apm.mean())
print("Std:", apm.std())
print("Max:", apm.max())
print("Position of max:", apm.argmax())

# Label players with APM above 150 as "fast" and the rest as "normal"
labels = np.where(apm > 150, "fast", "normal")
print(labels[:10])
print("Fast players:", (labels == "fast").sum())

# Normalize APM with broadcasting: subtract the mean and divide by the std
apm_norm = (apm - apm.mean()) / apm.std()
print(apm_norm[:5])
print(apm_norm.mean(), apm_norm.std())

# Pandas std is slightly larger because it divides by n-1 (ddof=1), while NumPy divides by n (ddof=0). With 3395 rows the difference is tiny.
print("Pandas std:", df["APM"].std())
print("NumPy std:", apm.std())
