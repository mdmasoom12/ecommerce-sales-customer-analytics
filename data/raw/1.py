import pandas as pd

df = pd.read_csv(
    r"C:\Users\aprup\Desktop\PRJT\E-Commerce-Analytics\data\raw\customers.csv"
)

print(df.head())
print(df.shape)
df.info()
print(df.isnull().sum())