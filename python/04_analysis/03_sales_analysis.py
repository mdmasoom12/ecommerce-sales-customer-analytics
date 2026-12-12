# 1. How many orders are there?
# 2. How many orders were delivered?
# 3. How many orders were cancelled?
# 4. How many units were sold?
# 5. What is the total sales amount?
# 6. What is the average order value?

import pandas as pd
orders=pd.read_csv(r"C:\Users\aprup\Desktop\E-Commerce-Sales-Customer-Analytics-Dashboard\E-Commerce-Analytics\data\cleaned\cleaned_orders.csv")
print(orders.head())

order_items = pd.read_csv(r"C:\Users\aprup\Desktop\E-Commerce-Sales-Customer-Analytics-Dashboard\E-Commerce-Analytics\data\cleaned\cleaned_order_items.csv")
print("------------------------ Sales Analysis -------------------------")
# Total Order 
print("\nTotal Orders")
total_orders = orders["order_id"].nunique()
print(total_orders)

print("\nOrder Status")
print(orders["order_status"].value_counts())

# Delivered Orders
print("\nDelivered Orders : ----")
delivered_orders= orders[orders["order_status"]=="Delivered"
]

print(delivered_orders["order_id"].nunique())

# Cancelled Orders
print("\nCancelled Orders :------")
cancelled_orders = orders[orders["order_status"]== "Cancelled"]
print(cancelled_orders["order_id"].nunique)


# merge orders and Order Items
df = orders.merge(order_items,on = "order_id")

# Calculate sales
df["sales"] = (df["quantity"]* df["selling_price"])

# Total Units Sold
print("\nTotal Units Sold :------")
print(df["quantity"].sum())

# Total Sales
print("\nTotal sales :--------")
print(round(df["sales"].sum(),2))

# Average Order value
print("\nAverage Order value :----")
order_sales = (df.groupby("order_id")["sales"].sum())
average_order_value = order_sales.mean()
print(round(average_order_value,2))


