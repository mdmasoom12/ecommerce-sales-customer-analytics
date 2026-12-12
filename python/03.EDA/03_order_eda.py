import pandas as pd 
df = pd.read_csv(
    r"C:\Users\aprup\Desktop\E-Commerce-Sales-Customer-Analytics-Dashboard\E-Commerce-Analytics\data\cleaned\cleaned_orders.csv"
)
# First 5 rows
print("\nFirst 5 rows:")
print(df.head())

# Shape
print("\nShape:")
print(df.shape)

# Information
print("\nInformation:")
print(df.info())

# Missing values
print("\nMissing values:")
print(df.isnull().sum())

# Total orders
print("\nTotal Orders:")
print(len(df))

# Order status
print("\nOrder Status:")
print(df["order_status"].value_counts())

# Orders by city
print("\nOrders by City:")
print(df["shipping_city"].value_counts().head(10))

# Convert order date
df["order_date"] = pd.to_datetime(df["order_date"])

# Date range
print("\nFirst Order Date:")
print(df["order_date"].min())

print("\nLast Order Date:")
print(df["order_date"].max())
# These become very useful when we start time-series analysis.
