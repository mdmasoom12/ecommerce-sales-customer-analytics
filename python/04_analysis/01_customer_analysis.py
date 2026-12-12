# How many customers do we have?
# How many orders were placed?
# Who are our top customers?
# Which states have the most customers?
# What is the average customer age?
import pandas as pd
# Read
customers = pd.read_csv(r"C:\Users\aprup\Desktop\E-Commerce-Sales-Customer-Analytics-Dashboard\E-Commerce-Analytics\data\cleaned\cleaned_customers.csv")
orders = pd.read_csv(r"C:\Users\aprup\Desktop\E-Commerce-Sales-Customer-Analytics-Dashboard\E-Commerce-Analytics\data\cleaned\cleaned_orders.csv")
order_items = pd.read_csv(r"C:\Users\aprup\Desktop\E-Commerce-Sales-Customer-Analytics-Dashboard\E-Commerce-Analytics\data\cleaned\cleaned_order_items.csv")
print("------------------ Customer Analysis ---------------------")
# Merge customers and orders
df=customers.merge(orders,on="customer_id")

# Merge with order_items
df= df.merge(order_items, on ="order_id")

# Calculate revenue
df["revenue"] = df["quantity"] * df["selling_price"]
print("\nTotal Customer")
print(customers["customer_id"].nunique())

# Total orders
print("\nTotal Orders")
print(orders["order_id"].nunique())

# Top 10 customer by revenue
print("Top 10 customer by revenue")
top_customers = (
    df.groupby(["customer_id", "customer_name"])["revenue"]
    .sum()
    .sort_values(ascending=False)
    .head(10)
)
print(top_customers)
# Customers by State
print("\nCustomers by States : ")
customers_state = (customers["state"].value_counts().head(10))
print(customers_state)

# Average customer age 
print("\nAverage Customer Age:")
print(round(customers["age"].mean(),2))