import pandas as pd
import matplotlib.pyplot as plt

# Read orders
orders = pd.read_csv(
    r"C:\Users\aprup\Desktop\E-Commerce-Sales-Customer-Analytics-Dashboard\E-Commerce-Analytics\data\cleaned\cleaned_orders.csv"
)

# Count order status
status_counts = orders["order_status"].value_counts()

# Create chart
status_counts.plot(
    kind="bar"
)

plt.title("Order Status Distribution")
plt.xlabel("Order Status")
plt.ylabel("Number of Orders")

plt.xticks(rotation=45)
plt.tight_layout()

plt.show()