import pandas as pd

df = pd.read_csv('03-pokemon.csv')
print(df)
print(df.to_string())

df = pd.read_json('03-sample.json')
print(df)
print(df.to_string())