# State
#   ↓
# Number of customers
#   ↓
# Compare customer distribution

import pandas as pd
import matplotlib.pyplot as plt

# Read payment data
payments = pd.read_csv(
    r"C:\Users\aprup\Desktop\E-Commerce-Sales-Customer-Analytics-Dashboard\E-Commerce-Analytics\data\cleaned\cleaned_payments.csv"
)

# Count payment methods
payment_methods = (
    payments["payment_method"]
    .value_counts()
)

# Create chart
payment_methods.plot(
    kind="bar"
)
plt.title("Payment Method Usage")
plt.xlabel("Payment Method")
plt.ylabel("Number of Payments")

plt.xticks(rotation=45)
plt.tight_layout()

plt.show()
































