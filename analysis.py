# analyze sales data from csv file and calculate total sales, category-wise sales, top product and region-wise distribution

import pandas as pd

try:
    df = pd.read_csv("sales.csv")
except FileNotFoundError:
    print("Error: sales.csv file not found.")
    exit(1)
except Exception as e:
    print(f"Error reading CSV file: {e}")
    exit(1)

df["Sales"] = df["Quantity"] * df["Price"]

total_sales = df["Sales"].sum()

category_sales = df.groupby("Category")["Sales"].sum()

product_sales = df.groupby("Product")["Sales"].sum()
top_product = product_sales.idxmax()
top_product_sales = product_sales.max()

region_sales = df.groupby("Region")["Sales"].sum()

orders_above_200 = df[df["Sales"] > 200]

print(f"Total Sales: ${total_sales:.2f}")

print("\nTotal Sales by Category:")
for category, sales in category_sales.items():
    print(f"{category}: ${sales:.2f}")

print(f"\nTop-Selling Product: {top_product} - ${top_product_sales:.2f}")

print("\nRegion-wise Sales Distribution:")
for region, sales in region_sales.items():
    print(f"{region}: ${sales:.2f}")

print("\nOrders where sales > $200:")
print(orders_above_200.to_string(index=False))