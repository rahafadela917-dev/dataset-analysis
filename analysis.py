import pandas as pd

# The dataset marks missing values with "?"
df = pd.read_csv("data/SkillCraft1_Dataset.csv", na_values="?")

print(df.head())
print(df.shape)
print(df.dtypes)
print(df.isna().sum())