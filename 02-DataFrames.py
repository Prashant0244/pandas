# DataFrames => A tabular data structure with rows and columns (2 Dimensional).
#               Similar to an Excel spreadsheet.

import pandas as pd

data = {"Name": ["Nick", "Pam", "Mike"], "Age": [20, 22, 23]}

df = pd.DataFrame(data)
print(df)
df = pd.DataFrame(data, index=["Emp_1", "Emp_2", "Emp_3"])
print(df)
print(df.loc["Emp_2"])
print(df.loc["Emp_2", ["Name"]])
print(df.iloc[3])
print(df.iloc[3, 1])

## Add a new column
df["Job"] = ["Manager", "Cashier", "Staff"]
# print(df)

## Add a new row
new_row = pd.DataFrame([
    {"Name": "Joy", "Age": 25, "Job": "Engineer"},
    {"Name": "Kathy", "Age": 29, "Job": "HR"}
], index=["Emp_4","Emp_5"])
df = pd.concat([df, new_row])
print(df)