# Series => A Pandas is a 1-Dimensional labeled array that can hold any data type
#           Think of it like single column in a spreadsheet (1-Dimensional)

import pandas as pd

data = [1, 10, 100, 1000]
series = pd.Series(data)
print(series)

data2 = ['A', 'B', 'C', 'D']
series2 = pd.Series(data2)
print(series2)

data3 = [True, False, False, True]
series3 = pd.Series(data3)
print(series3)

data4 = [1, 'B', True, 10.2]
series4 = pd.Series(data4)
print(series4)

data = [10, 100, 300, 500, 1000]
series = pd.Series(data, index=["a", "b", "c", "d", "e"])
print(series)

print(series.loc["b"])  # loc[] for index name
series.loc["b"] = 200
print(series)

print(series.iloc[1]) # iloc[] for integer index number

# Filter
print(series[series >= 300])


calories = {"Day 1": 1200, "Day 2": 1500, "Day 3": 1300}

series = pd.Series(calories)

print(series)
series.loc["Day 2"] += 500
print(series.loc["Day 2"])
print(series[series < 1500])