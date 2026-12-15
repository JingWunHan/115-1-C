import pandas as pd

# 1. 方法一：使用「字典」建立 DataFrame（key 為欄位名稱，value 為各欄資料列表）
data_dict = {
    "Product": ["Apple", "Banana", "Orange", "Mango", "Grape", "Guava"],
    "Price": [30, 20, 25, 60, 45, 35],
    "Sales": [100, 150, 80, 60, 90, 54],
}
df_from_dict = pd.DataFrame(data_dict)

# 2. 方法二：使用「列表（子列表）」建立 DataFrame（每個子列表代表一筆資料，需指定 columns）
data_list = [
    ["Apple", 30, 100],
    ["Banana", 20, 150],
    ["Orange", 25, 80],
    ["Mango", 60, 60],
    ["Grape", 45, 90],
    ["Guava", 35, 54],
]
df_from_list = pd.DataFrame(data_list, columns=["Product", "Price", "Sales"])

# 3. 觀察前 5 筆與後 5 筆內容（以 df_from_dict 為例，df_from_list 結果相同）
print(df_from_dict.head())
print(df_from_dict.tail())

# 4. 計算數值欄位統計資訊並四捨五入至小數點後 2 位
describe = df_from_dict.describe().round(2)
print(describe)