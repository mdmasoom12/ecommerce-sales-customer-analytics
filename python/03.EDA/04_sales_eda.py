import pandas as pd

# Read orders data
orders = pd.read_csv(
    r"C:\Users\aprup\Desktop\E-Commerce-Sales-Customer-Analytics-Dashboard\E-Commerce-Analytics\data\cleaned\cleaned_orders.csv"
)

# Read order items data
order_items = pd.read_csv(
    r"C:\Users\aprup\Desktop\E-Commerce-Sales-Customer-Analytics-Dashboard\E-Commerce-Analytics\data\cleaned\cleaned_order_items.csv"
)

print("-------------------------- Sales EDA -------------------------------")

# Merge orders and order_items
df = orders.merge(order_items, on="order_id")

print("\nFirst 5 rows:")
print(df.head())

print("\nShape:")
print(df.shape)

print("\nColumns:")
print(df.columns)

# Calculate revenue
df["revenue"] = df["quantity"] * df["selling_price"]

# Total units sold
print("\nTotal Units Sold:")
print(df["quantity"].sum())

# Total Revenue
print("\nTotal Revenue:")
print(round(df["revenue"].sum(), 2))

# Average selling price
print("\nAverage Selling Price:")
print(round(df["selling_price"].mean(), 2))

# Top selling products
print("\nTop Selling Products:")

top_products = (
    df.groupby("product_id")["quantity"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)

print(top_products)

# Revenue by order status
print("\nRevenue by Order Status:")

revenue_status = (
    df.groupby("order_status")["revenue"]
    .sum()
    .sort_values(ascending=False)
)

print(revenue_status)