# Product Analysis
# Questions:
# 1. How many products do we have?
# 2. What is the average product price?
# 3. Which categories have the most products?
# 4. Which products sell the most?
# 5. Which products generate the most revenue?

import pandas as pd
# Read
products = pd.read_csv(r"C:\Users\aprup\Desktop\E-Commerce-Sales-Customer-Analytics-Dashboard\E-Commerce-Analytics\data\cleaned\cleaned_products.csv")
order_items = pd.read_csv(r"C:\Users\aprup\Desktop\E-Commerce-Sales-Customer-Analytics-Dashboard\E-Commerce-Analytics\data\cleaned\cleaned_order_items.csv")
print("----------------- Product Analysis ------------------")
print("\nTotal Products :")
print(products["product_id"].nunique())

print("\naverage product price")

print(round(products["price"].mean(),2))

print("\nProducts by Category:")

products_category = (
    products["category_id"]
    .value_counts()
)

print(products_category)




print("\nTop 10 Selling Products:")

top_products = (
    order_items.groupby("product_id")["quantity"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print(top_products)



print("\nTop 10 Products by Revenue:")

order_items["revenue"] = (
    order_items["quantity"]
    * order_items["selling_price"]
)

top_revenue_products = (
    order_items.groupby("product_id")["revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print(top_revenue_products)