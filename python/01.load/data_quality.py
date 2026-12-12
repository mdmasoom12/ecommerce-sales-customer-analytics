import pandas as pd

# Read CSV file
df = pd.read_csv(r"C:\Users\aprup\Desktop\PRJT\E-Commerce-Analytics\data\raw\customers.csv")

# Show first 5 rows
print("First 5 Rows:")
print(df.head())

# Show number of rows and columns
print("\nShape:")
print(df.shape)

# Show information about columns
print("\nInformation:")
df.info()

# Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# Check duplicate rows
print("\nDuplicate Rows:")
print(df.duplicated().sum())

# Basic statistics
print("\nStatistics:")
print(df.describe())