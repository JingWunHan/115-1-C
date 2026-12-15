import pandas as pd

# 1. 先用 list 建立資料
stock1 = [120, 80, None, 60, 95, None, 110]

# 2. 轉為 pandas Series
s_stock1 = pd.Series(stock1)

# 3. 加入索引
s_stock1.index = ["Apple", "Banana", "Orange", "Mango", "Grape", "Peach", "Melon"]

print(s_stock1)