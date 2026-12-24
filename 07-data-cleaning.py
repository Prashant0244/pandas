# Data Cleaning => The process of fixing and removing: incomplete, incorrect, irrelevant data.
#                  75% work done with pandas is data cleaning.

import pandas as pd

df = pd.read_csv("07-data.csv")
print(df)

## 1. Drop irrelevant columns
df = df.drop(columns=["Legendary", "No"])
print(df)

## 2. Handle missing data
df = df.dropna(subset=["Type2"]) # (dropna = drop not available)
print(df.to_string())
df = df.fillna({"Type2": "None"})
print(df.to_string())


## 3. Fix inconsistent values
df["Type1"] = df["Type1"].replace({"Grass": "GRASS", "Fire": "FIRE"})
print(df)

## 4. Standardize text
df["Name"] = df["Name"].str.lower()
print(df)


## 5. Fix data types
df["Legendary"] = df["Legendary"].astype(bool)
print(df)


## 6. Remove duplicate values
df = df.drop_duplicates()
print(df)
