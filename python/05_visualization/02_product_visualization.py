# we will visualize the top 10 product
import pandas as pd
import matplotlib.pyplot as plt

# Read the file 

products = pd.read_csv(r"C:\Users\aprup\Desktop\E-Commerce-Sales-Customer-Analytics-Dashboard\E-Commerce-Analytics\data\cleaned\cleaned_products.csv")
order_items = pd.read_csv(r"C:\Users\aprup\Desktop\E-Commerce-Sales-Customer-Analytics-Dashboard\E-Commerce-Analytics\data\cleaned\cleaned_order_items.csv")

#calculate total quantity sold
df= products.merge(order_items,on = "product_id")
top_products = (df.groupby("product_name")["quantity"].sum().head(10))

# Chart
top_products.plot(kind="bar")
plt.title("Top 10 selling product")
plt.xlabel("Product")
plt.ylabel("Quantity Sold")

plt.xticks(rotation = 45)
plt.show()












