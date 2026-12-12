import pandas as pd 
import matplotlib.pyplot as plt

# Read customer data
customers = pd.read_csv(r"C:\Users\aprup\Desktop\E-Commerce-Sales-Customer-Analytics-Dashboard\E-Commerce-Analytics\data\cleaned\cleaned_customers.csv")

# Count customers by states
state_count = (
    customers["state"].value_counts().head(10)
)

# Create Chart
state_count.plot(kind="bar")
plt.title("Top 10 States by Number of Customers  ")
plt.xlabel("State")
plt.ylabel("Number of Customers")
plt.show()

























