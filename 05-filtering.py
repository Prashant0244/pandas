# Filtering = Keeps the row that match the condition

import pandas as pd

df = pd.read_csv("03-pokemon.csv")
print(df)

high_hp = df["HP"] > 100
high_speed = df["Speed"] > 100
legendary = df["Legendary"] == True

print(df[high_hp])
print(df[high_speed])

print(df[(high_hp) & (high_speed) & (legendary)])

print(df[df["Generation"] == 1])
print(df[df["Generation"] == True])
