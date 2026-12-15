import pandas as pd

# 1. 讀取資料
df = pd.read_csv("Grocery_Inventory_and_Sales_Dataset.csv")

# 2. 清理 Unit_Price ("$4.50 " -> 4.5)
df["Unit_Price"] = (
    df["Unit_Price"].str.replace("$", "", regex=False).str.strip().astype(float)
)

# 3. 每個產品的庫存總價值 = 庫存量 * 單價
df["Inventory_Value"] = df["Stock_Quantity"] * df["Unit_Price"]
inventory_by_product = (
    df.groupby("Product_Name")["Inventory_Value"].sum().sort_values(ascending=False)
)
print("=== 各產品庫存總價值 ===")
print(inventory_by_product)

# 4. 最暢銷的產品(銷量最高)
sales_by_product = df.groupby("Product_Name")["Sales_Volume"].sum()
best_seller = sales_by_product.idxmax()
print("\n=== 最暢銷產品 ===")
print(best_seller, sales_by_product.max())

# 5. 打 9 折後的營收 = 銷量 * 單價 * 0.9
df["Revenue_After_Discount"] = df["Sales_Volume"] * df["Unit_Price"] * 0.9
print("\n=== 9 折後總營收 ===")
print(round(df["Revenue_After_Discount"].sum(), 2))
