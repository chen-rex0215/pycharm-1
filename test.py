import pandas as pd

df = pd.read_csv('Grocery_Inventory_and_Sales_Dataset.csv')
df['Unit_Price_Clean'] = df['Unit_Price'].replace(r'[\$,]', '', regex=True).astype(float)

# 1. 計算每個商品的總庫存價值
df['Total_Inventory_Value'] = df['Stock_Quantity'] * df['Unit_Price_Clean']
print("=== 1. 每個商品的總庫存價值 (前 10 筆) ===")
print(df[['Product_Name', 'Stock_Quantity', 'Unit_Price_Clean', 'Total_Inventory_Value']].head(10))
print("\n" + "="*40 + "\n")

# 2. 找出最暢銷商品
best_selling = df.sort_values(by='Sales_Volume', ascending=False).iloc[0]
print("=== 2. 最暢銷商品 ===")
print(f"商品名稱：{best_selling['Product_Name']}")
print(f"銷售數量：{best_selling['Sales_Volume']}")
print("\n" + "="*40 + "\n")

# 3. 計算 9 折後的收入
df['Original_Revenue'] = df['Sales_Volume'] * df['Unit_Price_Clean']
df['Discounted_Revenue_90'] = df['Original_Revenue'] * 0.9

print("=== 3. 各商品 9 折後收入 (前 10 筆) ===")
print(df[['Product_Name', 'Original_Revenue', 'Discounted_Revenue_90']].head(10))
print(f"\n所有商品 9 折後總收入：${df['Discounted_Revenue_90'].sum():,.2f}")