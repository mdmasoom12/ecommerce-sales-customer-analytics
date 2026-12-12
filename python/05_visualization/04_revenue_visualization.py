import pandas as pd
import matplotlib.pyplot as plt

# Read data
products = pd.read_csv(
    r"C:\Users\aprup\Desktop\E-Commerce-Sales-Customer-Analytics-Dashboard\E-Commerce-Analytics\data\cleaned\cleaned_products.csv"
)

order_items = pd.read_csv(
    r"C:\Users\aprup\Desktop\E-Commerce-Sales-Customer-Analytics-Dashboard\E-Commerce-Analytics\data\cleaned\cleaned_order_items.csv"
)

# Merge data
df = products.merge(
    order_items,
    on="product_id"
)

# Calculate revenue
df["revenue"] = (
    df["quantity"] *
    df["selling_price"]
)

# Revenue by category
category_revenue = (
    df.groupby("category_id")["revenue"]
    .sum()
    .sort_values(ascending=False)
)

# Create chart
category_revenue.plot(
    kind="bar"
)

plt.title("Revenue by Category")
plt.xlabel("Category")
plt.ylabel("Revenue")

plt.xticks(rotation=0)
plt.tight_layout()

plt.show()