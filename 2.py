import pandas as pd

s = pd.Series([10, 20, 30, 40])

print(s)

import pandas as pd

s = pd.Series([10, 20, 30, 40], index=["a", "b", "c", "d"])

print(s)

import pandas as pd

s = pd.Series({"Amy": 88, "Bob": 92, "Cathy": 79})#字典記得用大括號

print(s)

import pandas as pd

a = pd.Series([10, 20],index=["A", "B"])

print(a.to_dict())

import pandas as pd

s = pd.read_csv("data.csv")

print(s)