import pandas as pd

df = pd.read_csv("03-pokemon.csv")
# print(df)

## SELECTION BY COLUMN

# print(df['Name'])
# print(df['Name'].to_string())
# print(df["Type 1"].to_string())
# print(df[["Name", "Type 1", "Type 2"]].to_string())

## SELECTION BY ROW/S

# print(df.loc[50])
df = pd.read_csv("03-pokemon.csv", index_col="Name")
# print(df)
# print(df.loc["Pikachu"])
# print(df.loc["Pikachu", ["Type 1", "Type 2"]])
# print(df.loc["Pikachu":"Golduck", ["Type 1", "Type 2"]])
# print(df.iloc[1:10:2])
# print(df.iloc[1:10:2, 1:3])


pokemon = input("Enter pokemon name:- ")
try:
    pokemon = pokemon[0].upper() + pokemon[1:]
    print(df.loc[pokemon])
except KeyError:
    print(f"{pokemon} not found")
