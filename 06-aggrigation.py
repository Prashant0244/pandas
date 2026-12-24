# Aggregate Function => Reduces a set of values into a single summary value
#                       Used to summarize and analyze data
#                       Often used with groupby() function

import pandas as pd

df = pd.read_csv("06-data.csv")

## Whole DataFrame
print(df.mean(numeric_only=True))
print(df.sum(numeric_only=True))
print(df.min(numeric_only=True))
print(df.max(numeric_only=True))
print(df.count())


## Single Column
print(df['Height'].mean())
print(df["Weight"].sum())
print(df['Legendary'].min())
print(df["Legendary"].max())
print(df["Type2"].count())


## groupby() + aggregate function
group = df.groupby("Type1")
print(group)
print(group.count())
print(group['Height'].mean())
print(group["Height"].sum())
print(group["Weight"].min())
print(group["Weight"].max())
