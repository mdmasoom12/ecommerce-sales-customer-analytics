# 1. What is the total revenue?
# 2. What is the revenue from delivered orders?
# 3. Which products generate the most revenue?
# 4. Which categories generate the most revenue?
# 5. Which customers generate the most revenue?

import pandas as pd
# Read CSV files
customers = pd.read_csv(
    r"C:\Users\aprup\Desktop\E-Commerce-Sales-Customer-Analytics-Dashboard\E-Commerce-Analytics\data\cleaned\cleaned_customers.csv"
)
orders = pd.read_csv(
    r"C:\Users\aprup\Desktop\E-Commerce-Sales-Customer-Analytics-Dashboard\E-Commerce-Analytics\data\cleaned\cleaned_orders.csv"
)
order_items = pd.read_csv(
    r"C:\Users\aprup\Desktop\E-Commerce-Sales-Customer-Analytics-Dashboard\E-Commerce-Analytics\data\cleaned\cleaned_order_items.csv"
)
products = pd.read_csv(
    r"C:\Users\aprup\Desktop\E-Commerce-Sales-Customer-Analytics-Dashboard\E-Commerce-Analytics\data\cleaned\cleaned_products.csv"
)
print("----------------- Revenue Analysis -----------------------")
# Merge the orders and order_items 
df = orders.merge(order_items, on = "order_id")

# Total Revenue
print("\nCalculate Revenue:---")
df["revenue"] = (df["quantity"] * df["selling_price"])

total_revenue = df["revenue"].sum()
print(round(total_revenue ,2 ))

delivered_orders=df[df["order_status"] == "Delivered"]
delivered_revenue = delivered_orders["revenue"].sum()
print(round(delivered_revenue , 2))

print("\nTop 10 Products by Revenue:---")
product_revenue=df.groupby("product_id")["revenue"].sum().sort_values(ascending=False).head(10)
print(product_revenue)
df = df.merge(
    products[
        ["product_id", "product_name", "category_id"]
    ],
    on="product_id"
)


# ------------------------------------------------
# 7. Revenue by Product Name
# ------------------------------------------------

print("\nTop 10 Products by Revenue:")

product_revenue = (
    df.groupby(
        ["product_id", "product_name"]
    )["revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print(product_revenue)


# ------------------------------------------------
# 8. Revenue by Category
# ------------------------------------------------

print("\nRevenue by Category:")

category_revenue = (
    df.groupby("category_id")["revenue"]
    .sum()
    .sort_values(ascending=False)
)

print(category_revenue)


# ------------------------------------------------
# 9. Revenue by Customer
# ------------------------------------------------

print("\nTop 10 Customers by Revenue:")

customer_revenue = (
    df.groupby("customer_id")["revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print(customer_revenue)



















