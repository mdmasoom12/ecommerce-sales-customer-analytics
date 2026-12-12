# How many payments are there?
# How many payments were successful?
# How many payments failed?
# Which payment method is most popular?
# How much revenue came from each payment method?
# What is the payment success rate?

import pandas as pd
payments=pd.read_csv(r"C:\Users\aprup\Desktop\E-Commerce-Sales-Customer-Analytics-Dashboard\E-Commerce-Analytics\data\cleaned\cleaned_payments.csv")

print("------------------------ Payments Analysis   -------------------------")

# Total payments
print("\nTotal Payments : ")
total_payments = payments["payment_id"].nunique()
print(total_payments)

# Payments Status
payment_status = payments["payment_status"].value_counts()
print(payment_status)

# Successful Payments 
print("\nSuccessful Payments :---")
successful_payments = payments[payments["payment_status"]== "Success"]
print(successful_payments["payment_id"].nunique())

# Failed Payments
print("\nFailed Payments :---")
failed_payments = payments[payments["payment_status"]=="Failed"]
print(failed_payments["payment_id"].nunique())

# Payment Method Usage

print("\Payment Method Usage : ---")
payment_method = (payments["payment_method"].value_counts())
print(payment_method)

# Revenue by Payment Method 
print("\n------Revenue by payment method:------ ")
successful_payments = payments[payments["payment_status"]=="success"]
revenue_by_method = (successful_payments.groupby("payment_method")["payment_amount"].sum().sort_values(ascending=False))
print(round(revenue_by_method,2))

# Payment Success Rate

print("\nPayment Success rate :---")
success_count = len(successful_payments)
success_rate = (success_count/ total_payments)*100

print(round(success_rate , 2),"%")









































