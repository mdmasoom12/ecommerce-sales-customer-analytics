import pandas as pd 

df=pd.read_csv(r"C:\Users\aprup\Desktop\E-Commerce-Sales-Customer-Analytics-Dashboard\E-Commerce-Analytics\data\cleaned\cleaned_customers.csv")

print("Customer Data") 
print(df.head()) 

print("\n Number of Customers: ") 
print(len(df)) 

print("\nAge statistics :") 
print(df["age"].describe()) 

print("\nGender distribution :") 
print(df["gender"].value_counts()) 


print("\nCustomer by city:") 
print(df["city"].value_counts()) 

print("\nCustomer by State:") 
print(df['state'].value_counts())