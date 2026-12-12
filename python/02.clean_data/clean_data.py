import pandas as pd
import numpy as np

# # ==============================
# # Read CSV
# # ==============================

# df = pd.read_csv(r"C:\Users\aprup\Desktop\PRJT\E-Commerce-Analytics\data\raw\customers.csv")

# print("Before Cleaning:")
# print(df.head())

# print("\nShape Before Cleaning:")
# print(df.shape)

# print("\nMissing Values Before Cleaning:")
# print(df.isnull().sum())

# print("\nDuplicates Before Cleaning:")
# print(df.duplicated().sum())


# # ==============================
# # 1. Remove Duplicate Rows
# # ==============================

# df = df.drop_duplicates()

# print("\nDuplicates After Cleaning:")
# print(df.duplicated().sum())


# # ==============================
# # 2. Fix Missing Email
# # ==============================

# df["email"] = df["email"].fillna("unknown@example.com")


# # ==============================
# # 3. Fix Age
# # ==============================

# # Replace invalid ages with NaN

# df.loc[
#     (df["age"] < 18) | (df["age"] > 65),
#     "age"
# ] = np.nan

# # Fill invalid ages with median

# df["age"] = df["age"].fillna(
#     df["age"].median()
# )


# # ==============================
# # 4. Clean City Names
# # ==============================

# df["city"] = df["city"].str.strip()

# df["city"] = df["city"].str.title()


# # ==============================
# # 5. Clean State Names
# # ==============================

# df["state"] = df["state"].str.strip()

# df["state"] = df["state"].str.title()


# # ==============================
# # 6. Convert Date
# # ==============================

# df["signup_date"] = pd.to_datetime(
#     df["signup_date"]
# )


# # ==============================
# # 7. Check After Cleaning
# # ==============================

# print("\n==============================")
# print("AFTER CLEANING")
# print("==============================")

# print("\nShape:")
# print(df.shape)

# print("\nMissing Values:")
# print(df.isnull().sum())

# print("\nDuplicates:")
# print(df.duplicated().sum())

# print("\nData Information:")
# df.info()


# # ==============================
# # 8. Save Clean Data
# # ==============================

# df.to_csv(
#     r"C:\Users\aprup\Desktop\PRJT\E-Commerce-Analytics\data\cleaned\cleaned_customers.csv",
#     index=False
  
# )

# print("\nClean customer data saved successfully!")

# df=pd.read_csv(r"C:\Users\aprup\Desktop\PRJT\E-Commerce-Analytics\data\raw\products.csv")
# print("\nBefore Cleaning Products Data:")
# print(df.head())

# print(df.isnull().sum())
# print(df.duplicated().sum())


# df = df.drop_duplicates()

# print("\nDuplicates After Cleaning:")
# print(df.duplicated().sum())


# ## fix the missing value

# df["product_name"] = df["product_name"].fillna("Unknown Product")

# df["price"] = df["price"].fillna(df["price"].median())
# df["cost"]=df["cost"].fillna(df["cost"].median())

# df.loc[
#     (df["cost"] < 10000) | (df["cost"] > 200000),
#     "cost"
# ] = np.nan
# df["cost"] = df["cost"].fillna(df["cost"].median())


# df.loc[
#     (df["price"] < 1000) | (df["price"] > 20000000),
#     "price"
# ] = np.nan
# df["price"] = df["price"].fillna(df["price"].median())

# print("\n==============================")
# print("AFTER CLEANING")
# print("==============================")

# print("\nShape:")
# print(df.shape)

# print("\nMissing Values:")
# print(df.isnull().sum())

# print("\nDuplicates:")
# print(df.duplicated().sum())

# print("\nData Information:")
# df.info()

# df.to_csv(r"C:\Users\aprup\Desktop\PRJT\E-Commerce-Analytics\data\cleaned\cleaned_products.csv", index=False)
# print("\nClean product data saved successfully!")
# df=pd.read_csv(r"C:\Users\aprup\Desktop\PRJT\E-Commerce-Analytics\data\raw\inventory.csv")
# df.to_csv(r"C:\Users\aprup\Desktop\PRJT\E-Commerce-Analytics\data\cleaned\cleaned_inventory.csv", index=False)
# print("\nClean inventory data saved successfully!")
# df=pd.read_csv(r"C:\Users\aprup\Desktop\PRJT\E-Commerce-Analytics\data\raw\inventory.csv")
# df.to_csv(r"C:\Users\aprup\Desktop\PRJT\E-Commerce-Analytics\data\cleaned\cleaned_inventory.csv", index=False)
# print("\nClean inventory data saved successfully!")
df=pd.read_csv(r"C:\Users\aprup\Desktop\PRJT\E-Commerce-Analytics\data\raw\reviews.csv")
df.to_csv(r"C:\Users\aprup\Desktop\PRJT\E-Commerce-Analytics\data\cleaned\cleaned_reviews.csv", index=False)
print("\nClean review data saved successfully!")
df=pd.read_csv(r"C:\Users\aprup\Desktop\PRJT\E-Commerce-Analytics\data\raw\payments.csv")
df.to_csv(r"C:\Users\aprup\Desktop\PRJT\E-Commerce-Analytics\data\cleaned\cleaned_payments.csv", index=False)
print("\nClean payments data saved successfully!")
df=pd.read_csv(r"C:\Users\aprup\Desktop\PRJT\E-Commerce-Analytics\data\raw\orders.csv")
df.to_csv(r"C:\Users\aprup\Desktop\PRJT\E-Commerce-Analytics\data\cleaned\cleaned_orders.csv", index=False)
print("\nClean orders data saved successfully!")
df=pd.read_csv(r"C:\Users\aprup\Desktop\PRJT\E-Commerce-Analytics\data\raw\order_items.csv")
df.to_csv(r"C:\Users\aprup\Desktop\PRJT\E-Commerce-Analytics\data\cleaned\cleaned_order_items.csv", index=False)
print("\nClean Order_ites data saved successfully!")
df=pd.read_csv(r"C:\Users\aprup\Desktop\PRJT\E-Commerce-Analytics\data\raw\categories.csv")
df.to_csv(r"C:\Users\aprup\Desktop\PRJT\E-Commerce-Analytics\data\cleaned\cleaned_categories.csv", index=False)
print("\nClean categories data saved successfully!")
