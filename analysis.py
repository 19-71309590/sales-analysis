# analyze sales data from csv file and calculate total sales, category-wise sales, top product and region-wise distribution

import pandas as pd

df = pd.read_csv("sales.csv")

df["Sales"] = df["Quantity"] * df["Price"]

total_sales = df["Sales"].sum()

category_sales = df.groupby("Category")["Sales"].sum()

product_sales = df.groupby("Product")["Sales"].sum()
top_product = product_sales.idxmax()
top_product_sales = product_sales.max()

region_sales = df.groupby("Region")["Sales"].sum()

orders_above_200 = df[df["Sales"] > 200]

print("Total Sales:")
print(total_sales)

print("\nTotal Sales by Category:")
print(category_sales)

print("\nTop-Selling Product:")
print(top_product, "-", top_product_sales)

print("\nRegion-wise Sales Distribution:")
print(region_sales)

print("\nOrders where sales > $200:")
print(orders_above_200)