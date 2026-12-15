import pandas as pd

# 1. 用 list 建立原始資料並轉為 Series（stock1）
data = [120, 80, None, 60, 95, None, 110]
stock1 = pd.Series(data)

# 2. 加入水果索引建立 stock2
fruits = ["Apple", "Banana", "Orange", "Mango", "Grape", "Peach", "Melon"]
stock2 = pd.Series(data, index=fruits)

# 3. 將 stock2 轉為字典 stock3
stock3 = stock2.to_dict()

# 4. 依序輸出各項結果
print("stock1")
print(stock1)

print("\nstock2")
print(stock2)

print("\nstock3")
print(stock3)

print(f"\nBanana 庫存：{stock2['Banana']}")

print("\n缺失值檢查：")
print(stock2.isna())

print(f"\n缺失值數量：{stock2.isna().sum()}")