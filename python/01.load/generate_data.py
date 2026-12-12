import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta
from pathlib import Path


# =========================================================
# SETTINGS
# =========================================================

np.random.seed(42)
random.seed(42)

BASE_DIR = Path(__file__).resolve().parent.parent
RAW_DATA_DIR = BASE_DIR / "data" / "raw"

RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)


# =========================================================
# MASTER DATA
# =========================================================

categories = [
    "Electronics",
    "Fashion",
    "Home & Kitchen",
    "Beauty",
    "Sports",
    "Books",
    "Toys",
    "Grocery",
    "Furniture",
    "Footwear",
    "Accessories",
    "Automotive",
    "Mobile Accessories",
    "Stationery",
    "Health"
]

brands = [
    "Nova",
    "TechPro",
    "UrbanStyle",
    "HomeMax",
    "SmartLife",
    "Prime",
    "Elite",
    "NextGen",
    "Vision",
    "ProLine"
]

first_names = [
    "Aarav", "Aditi", "Arjun", "Ananya", "Rahul",
    "Priya", "Rohan", "Sneha", "Vikram", "Neha",
    "Karan", "Pooja", "Aditya", "Simran", "Nikhil",
    "Kavya", "Raj", "Ishita", "Aman", "Meera"
]

last_names = [
    "Sharma", "Patel", "Singh", "Kumar", "Gupta",
    "Verma", "Joshi", "Shah", "Mehta", "Mishra",
    "Yadav", "Nair", "Rao", "Desai", "Malhotra"
]

cities_states = {
    "Ahmedabad": "Gujarat",
    "Surat": "Gujarat",
    "Vadodara": "Gujarat",
    "Mumbai": "Maharashtra",
    "Pune": "Maharashtra",
    "Nagpur": "Maharashtra",
    "Delhi": "Delhi",
    "Jaipur": "Rajasthan",
    "Lucknow": "Uttar Pradesh",
    "Kanpur": "Uttar Pradesh",
    "Bengaluru": "Karnataka",
    "Mysuru": "Karnataka",
    "Hyderabad": "Telangana",
    "Chennai": "Tamil Nadu",
    "Kolkata": "West Bengal",
    "Bhopal": "Madhya Pradesh",
    "Indore": "Madhya Pradesh",
    "Patna": "Bihar",
    "Ranchi": "Jharkhand",
    "Bhubaneswar": "Odisha"
}

payment_methods = [
    "UPI",
    "Credit Card",
    "Debit Card",
    "Net Banking",
    "Cash on Delivery",
    "Wallet"
]

order_statuses = [
    "Delivered",
    "Delivered",
    "Delivered",
    "Delivered",
    "Shipped",
    "Processing",
    "Cancelled",
    "Returned"
]


# =========================================================
# 1. CATEGORIES
# =========================================================

category_df = pd.DataFrame({
    "category_id": range(1, len(categories) + 1),
    "category_name": categories
})

category_df.to_csv(
    RAW_DATA_DIR / "categories.csv",
    index=False
)


# =========================================================
# 2. CUSTOMERS
# =========================================================

NUM_CUSTOMERS = 5000

customers = []

start_date = datetime(2023, 1, 1)

for customer_id in range(1, NUM_CUSTOMERS + 1):

    first_name = random.choice(first_names)
    last_name = random.choice(last_names)

    name = f"{first_name} {last_name}"

    email = (
        f"{first_name.lower()}."
        f"{last_name.lower()}"
        f"{customer_id}@example.com"
    )

    gender = random.choice([
        "Male",
        "Female",
        "Other"
    ])

    age = random.randint(18, 65)

    city = random.choice(list(cities_states.keys()))
    state = cities_states[city]

    signup_date = start_date + timedelta(
        days=random.randint(0, 1200)
    )

    customers.append([
        customer_id,
        name,
        email,
        gender,
        age,
        city,
        state,
        signup_date.date()
    ])

customers_df = pd.DataFrame(
    customers,
    columns=[
        "customer_id",
        "customer_name",
        "email",
        "gender",
        "age",
        "city",
        "state",
        "signup_date"
    ]
)


# =========================================================
# INTENTIONAL DATA QUALITY ISSUES
# =========================================================

# Missing emails
missing_email_indices = np.random.choice(
    customers_df.index,
    size=100,
    replace=False
)

customers_df.loc[
    missing_email_indices,
    "email"
] = np.nan


# Inconsistent city names
for index in np.random.choice(
    customers_df.index,
    size=100,
    replace=False
):
    city = customers_df.loc[index, "city"]

    if random.random() < 0.5:
        customers_df.loc[index, "city"] = city.lower()
    else:
        customers_df.loc[index, "city"] = f" {city} "


# Invalid ages
invalid_age_indices = np.random.choice(
    customers_df.index,
    size=20,
    replace=False
)

customers_df.loc[
    invalid_age_indices[:10],
    "age"
] = -5

customers_df.loc[
    invalid_age_indices[10:],
    "age"
] = 120


# Duplicate customers
duplicate_customers = customers_df.sample(
    20,
    random_state=42
)

customers_df = pd.concat(
    [customers_df, duplicate_customers],
    ignore_index=True
)

customers_df.to_csv(
    RAW_DATA_DIR / "customers.csv",
    index=False
)


# =========================================================
# 3. PRODUCTS
# =========================================================

NUM_PRODUCTS = 500

product_names = [
    "Laptop",
    "Smartphone",
    "Headphones",
    "Smart Watch",
    "Bluetooth Speaker",
    "Keyboard",
    "Mouse",
    "Monitor",
    "Tablet",
    "Camera",
    "Backpack",
    "T-Shirt",
    "Jeans",
    "Shoes",
    "Jacket",
    "Sofa",
    "Chair",
    "Table",
    "Mixer",
    "Cookware Set",
    "Face Wash",
    "Shampoo",
    "Perfume",
    "Cricket Bat",
    "Football",
    "Yoga Mat",
    "Novel",
    "Notebook",
    "Toy Car",
    "Building Blocks"
]

products = []

for product_id in range(1, NUM_PRODUCTS + 1):

    category_id = random.randint(
        1,
        len(categories)
    )

    product_base = random.choice(product_names)

    product_name = (
        f"{product_base} "
        f"{random.choice(['Pro', 'Plus', 'Max', 'Elite', 'X', ''])}"
    ).strip()

    price = round(
        random.uniform(200, 100000),
        2
    )

    cost = round(
        price * random.uniform(0.45, 0.80),
        2
    )

    brand = random.choice(brands)

    products.append([
        product_id,
        product_name,
        category_id,
        brand,
        price,
        cost
    ])

products_df = pd.DataFrame(
    products,
    columns=[
        "product_id",
        "product_name",
        "category_id",
        "brand",
        "price",
        "cost"
    ]
)


# Missing prices
missing_price_indices = np.random.choice(
    products_df.index,
    size=10,
    replace=False
)

products_df.loc[
    missing_price_indices,
    "price"
] = np.nan


# Invalid prices
invalid_price_indices = np.random.choice(
    products_df.index,
    size=5,
    replace=False
)

products_df.loc[
    invalid_price_indices,
    "price"
] = -100


products_df.to_csv(
    RAW_DATA_DIR / "products.csv",
    index=False
)


# =========================================================
# 4. ORDERS
# =========================================================

NUM_ORDERS = 20000

orders = []

order_start_date = datetime(2024, 1, 1)
order_end_date = datetime(2025, 12, 31)

date_difference = (
    order_end_date - order_start_date
).days

for order_id in range(1, NUM_ORDERS + 1):

    customer_id = random.randint(
        1,
        NUM_CUSTOMERS
    )

    order_date = order_start_date + timedelta(
        days=random.randint(0, date_difference),
        hours=random.randint(0, 23),
        minutes=random.randint(0, 59)
    )

    status = random.choice(order_statuses)

    city = random.choice(
        list(cities_states.keys())
    )

    state = cities_states[city]

    orders.append([
        order_id,
        customer_id,
        order_date,
        status,
        city,
        state
    ])

orders_df = pd.DataFrame(
    orders,
    columns=[
        "order_id",
        "customer_id",
        "order_date",
        "order_status",
        "shipping_city",
        "shipping_state"
    ]
)


# Duplicate orders
duplicate_orders = orders_df.sample(
    25,
    random_state=42
)

orders_df = pd.concat(
    [orders_df, duplicate_orders],
    ignore_index=True
)

orders_df.to_csv(
    RAW_DATA_DIR / "orders.csv",
    index=False
)


# =========================================================
# 5. ORDER ITEMS
# =========================================================

order_items = []

order_item_id = 1

for order_id in range(1, NUM_ORDERS + 1):

    number_of_items = random.randint(1, 4)

    selected_products = random.sample(
        range(1, NUM_PRODUCTS + 1),
        number_of_items
    )

    for product_id in selected_products:

        product_row = products_df[
            products_df["product_id"] == product_id
        ].iloc[0]

        base_price = product_row["price"]

        if pd.isna(base_price):
            base_price = random.uniform(
                500,
                50000
            )

        quantity = random.randint(1, 5)

        discount = round(
            random.uniform(0, 30),
            2
        )

        selling_price = round(
            base_price * (1 - discount / 100),
            2
        )

        order_items.append([
            order_item_id,
            order_id,
            product_id,
            quantity,
            selling_price,
            discount
        ])

        order_item_id += 1


order_items_df = pd.DataFrame(
    order_items,
    columns=[
        "order_item_id",
        "order_id",
        "product_id",
        "quantity",
        "selling_price",
        "discount"
    ]
)


# Invalid quantities
invalid_quantity_indices = np.random.choice(
    order_items_df.index,
    size=20,
    replace=False
)

order_items_df.loc[
    invalid_quantity_indices[:10],
    "quantity"
] = 0

order_items_df.loc[
    invalid_quantity_indices[10:],
    "quantity"
] = -2


order_items_df.to_csv(
    RAW_DATA_DIR / "order_items.csv",
    index=False
)


# =========================================================
# 6. PAYMENTS
# =========================================================

payments = []

for payment_id, order_id in enumerate(
    range(1, NUM_ORDERS + 1),
    start=1
):

    order_row = orders_df[
        orders_df["order_id"] == order_id
    ].iloc[0]

    payment_date = order_row["order_date"]

    payment_method = random.choice(
        payment_methods
    )

    payment_status = random.choice([
        "Success",
        "Success",
        "Success",
        "Failed",
        "Pending"
    ])

    payments.append([
        payment_id,
        order_id,
        payment_method,
        payment_status,
        payment_date
    ])

payments_df = pd.DataFrame(
    payments,
    columns=[
        "payment_id",
        "order_id",
        "payment_method",
        "payment_status",
        "payment_date"
    ]
)

payments_df.to_csv(
    RAW_DATA_DIR / "payments.csv",
    index=False
)


# =========================================================
# 7. INVENTORY
# =========================================================

inventory = []

for inventory_id, product_id in enumerate(
    range(1, NUM_PRODUCTS + 1),
    start=1
):

    stock_quantity = random.randint(
        0,
        500
    )

    reorder_level = random.randint(
        20,
        100
    )

    last_updated = datetime.now()

    inventory.append([
        inventory_id,
        product_id,
        stock_quantity,
        reorder_level,
        last_updated
    ])

inventory_df = pd.DataFrame(
    inventory,
    columns=[
        "inventory_id",
        "product_id",
        "stock_quantity",
        "reorder_level",
        "last_updated"
    ]
)

inventory_df.to_csv(
    RAW_DATA_DIR / "inventory.csv",
    index=False
)


# =========================================================
# 8. REVIEWS
# =========================================================

NUM_REVIEWS = 10000

reviews = []

for review_id in range(
    1,
    NUM_REVIEWS + 1
):

    customer_id = random.randint(
        1,
        NUM_CUSTOMERS
    )

    product_id = random.randint(
        1,
        NUM_PRODUCTS
    )

    rating = random.choices(
        [1, 2, 3, 4, 5],
        weights=[
            5,
            10,
            20,
            30,
            35
        ]
    )[0]

    review_date = (
        order_start_date
        + timedelta(
            days=random.randint(
                0,
                date_difference
            )
        )
    )

    review_text = random.choice([
        "Good product",
        "Very useful",
        "Excellent quality",
        "Average product",
        "Not satisfied",
        "Worth the money",
        "Good value",
        "Could be better"
    ])

    reviews.append([
        review_id,
        customer_id,
        product_id,
        rating,
        review_text,
        review_date.date()
    ])

reviews_df = pd.DataFrame(
    reviews,
    columns=[
        "review_id",
        "customer_id",
        "product_id",
        "rating",
        "review_text",
        "review_date"
    ]
)

reviews_df.to_csv(
    RAW_DATA_DIR / "reviews.csv",
    index=False
)


# =========================================================
# FINAL SUMMARY
# =========================================================

print("\n======================================")
print(" E-COMMERCE DATA GENERATION COMPLETE ")
print("======================================")

print(
    f"Categories : {len(category_df)}"
)

print(
    f"Customers  : {len(customers_df)}"
)

print(
    f"Products   : {len(products_df)}"
)

print(
    f"Orders     : {len(orders_df)}"
)

print(
    f"Order Items: {len(order_items_df)}"
)

print(
    f"Payments   : {len(payments_df)}"
)

print(
    f"Inventory  : {len(inventory_df)}"
)

print(
    f"Reviews    : {len(reviews_df)}"
)

print("\nFiles saved in:")

print(RAW_DATA_DIR)