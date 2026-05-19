import os
import tkinter as tk
from tkinter import filedialog
import pandas as pd

root = tk.Tk()
root.withdraw()

print("請在彈出的視窗中，選擇你的 Grocery_Inventory_and_Sales_Dataset.csv 檔案...")
file_path = filedialog.askopenfilename(
    title="請選擇 Kaggle 下載的 CSV 檔案",
    filetypes=[("CSV Files", "*.csv")]
)

if not file_path:
    print("你沒有選擇任何檔案，程式結束。")
else:
    print(f"成功讀取檔案：{file_path}\n")
    df = pd.read_csv(file_path)

    # 🛠️ 1. 徹底清洗與轉換「單價」欄位
    df['Unit_Price'] = df['Unit_Price'].astype(str).str.replace('$', '', regex=False).str.strip()
    df['Unit_Price'] = pd.to_numeric(df['Unit_Price'], errors='coerce')

    # 🛠️ 2. 徹底清洗與轉換「銷售量」欄位 (防止它變成字串)
    df['Sales_Volume'] = df['Sales_Volume'].astype(str).str.replace(',', '', regex=False).str.strip()
    df['Sales_Volume'] = pd.to_numeric(df['Sales_Volume'], errors='coerce')

    # 🛠️ 3. 徹底清洗與轉換「庫存量」欄位
    df['Stock_Quantity'] = df['Stock_Quantity'].astype(str).str.replace(',', '', regex=False).str.strip()
    df['Stock_Quantity'] = pd.to_numeric(df['Stock_Quantity'], errors='coerce')

    # 剔除可能因為格式錯誤產生的空值（NaN），確保計算不報錯
    df = df.dropna(subset=['Unit_Price', 'Sales_Volume', 'Stock_Quantity'])

    print("--- 數據集前五行預覽 ---")
    print(df.head())
    print("\n" + "="*50 + "\n")

    # (1) 計算每個商品的總庫存價值
    df['Total_Inventory_Value'] = df['Stock_Quantity'] * df['Unit_Price']

    print("(1) 每個商品的總庫存價值（前五筆）：")
    print(df[['Product_Name', 'Stock_Quantity', 'Unit_Price', 'Total_Inventory_Value']].head())
    print("\n" + "="*50 + "\n")

    # (2) 找出最暢銷的商品
    best_selling_product = df.loc[df['Sales_Volume'].idxmax()]

    print(f"(2) 最暢銷的商品是：")
    print(f"    商品名稱: {best_selling_product['Product_Name']}")
    print(f"    總銷售量: {int(best_selling_product['Sales_Volume'])} 件")
    print("\n" + "="*50 + "\n")

    # (3) 計算 9 折後的收入
    df['Original_Revenue'] = df['Sales_Volume'] * df['Unit_Price']
    df['Discounted_Revenue'] = df['Original_Revenue'] * 0.9

    print("(3) 計算 9 折後的收入（前五筆）：")
    print(df[['Product_Name', 'Sales_Volume', 'Unit_Price', 'Original_Revenue', 'Discounted_Revenue']].head())

    total_discounted_revenue = df['Discounted_Revenue'].sum()
    print(f"\n所有商品 9 折後的總收入為: ${total_discounted_revenue:,.2f}")

    output_dir = os.path.dirname(file_path)
    output_path = os.path.join(output_dir, 'grocery_analysis_results.csv')
    df.to_csv(output_path, index=False, encoding='utf-8-sig')
    print(f"\n分析結果已成功儲存！檔案路徑：{output_path}")