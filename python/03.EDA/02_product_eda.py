#  Important questions

# This helps you understand:

# How many products exist?
# Which categories have the most products?
# Which brands appear most often?
# What is the average product price?
# What is the cheapest/most expensive product?
import pandas as pd
df = pd.read_csv(r"C:\Users\aprup\Desktop\E-Commerce-Sales-Customer-Analytics-Dashboard\E-Commerce-Analytics\data\cleaned\cleaned_products.csv")

print ("Product Data")
print(df.head())

# print("\nShape:")
# print(df.shape())
print("\nInformation:")
print(df.info())

#Missing value
print("\Missing value :")
print(df.isnull().sum())

# Total Product 
print("\Total Products :")
print(len(df))

#categories
print("\product by categories :")
print(df['category_id'].value_counts())

# Brands
print("\Product by Brands:")
print(df['brand'].value_counts())

# Price Statistics
print("\Price Statistics :")
print(df['price'].value_counts())