from pathlib import Path
import pandas as pd
import streamlit as st
import plotly.express as px

BASE_DIR = Path(__file__).resolve().parents[1]
DATA_DIR = BASE_DIR / "data" / "cleaned"
st.set_page_config(page_title="E-Commerce Analytics", page_icon="🛍️", layout="wide")

@st.cache_data
def load_data():
    required = ["customers", "orders", "order_items", "products", "categories", "payments", "reviews"]
    data = {}
    missing = []
    for name in required:
        path = DATA_DIR / f"cleaned_{name}.csv"
        if not path.exists():
            missing.append(path.name)
        else:
            data[name] = pd.read_csv(path)
    if missing:
        raise FileNotFoundError("Missing cleaned CSV files: " + ", ".join(missing))
    for col in ["order_date"]:
        data["orders"][col] = pd.to_datetime(data["orders"][col], errors="coerce")
    data["payments"]["payment_date"] = pd.to_datetime(data["payments"]["payment_date"], errors="coerce")
    data["reviews"]["review_date"] = pd.to_datetime(data["reviews"]["review_date"], errors="coerce")
    return data

try:
    d = load_data()
except Exception as exc:
    st.error(f"Could not load project data: {exc}")
    st.info("Run the data-cleaning workflow or check E-Commerce-Analytics/data/cleaned/.")
    st.stop()

customers, orders, items = d["customers"], d["orders"], d["order_items"]
products, categories, payments, reviews = d["products"], d["categories"], d["payments"], d["reviews"]

sales = (items.merge(orders, on="order_id", how="left")
         .merge(products, on="product_id", how="left")
         .merge(categories, on="category_id", how="left"))
sales["revenue"] = sales["quantity"].fillna(0) * sales["selling_price"].fillna(0)
sales["cost_total"] = sales["quantity"].fillna(0) * sales["cost"].fillna(0)
sales["profit"] = sales["revenue"] - sales["cost_total"]

st.title("🛍️ E-Commerce Sales & Customer Analytics")
st.caption("Interactive analytics dashboard • Python · Pandas · Streamlit · Plotly")
st.sidebar.header("Dashboard Filters")
min_date = orders["order_date"].min()
max_date = orders["order_date"].max()
if pd.notna(min_date) and pd.notna(max_date):
    date_range = st.sidebar.date_input("Order date range", value=(min_date.date(), max_date.date()),
                                       min_value=min_date.date(), max_value=max_date.date())
else:
    date_range = ()
states = sorted(orders["shipping_state"].dropna().astype(str).unique())
chosen_states = st.sidebar.multiselect("Shipping state", states, default=[])
cats = sorted(categories["category_name"].dropna().astype(str).unique())
chosen_cats = st.sidebar.multiselect("Category", cats, default=[])
statuses = sorted(orders["order_status"].dropna().astype(str).unique())
chosen_status = st.sidebar.multiselect("Order status", statuses, default=[])

filtered = sales.copy()
if len(date_range) == 2:
    start, end = pd.to_datetime(date_range[0]), pd.to_datetime(date_range[1]) + pd.Timedelta(days=1) - pd.Timedelta(seconds=1)
    filtered = filtered[filtered["order_date"].between(start, end)]
if chosen_states:
    filtered = filtered[filtered["shipping_state"].astype(str).isin(chosen_states)]
if chosen_cats:
    filtered = filtered[filtered["category_name"].astype(str).isin(chosen_cats)]
if chosen_status:
    filtered = filtered[filtered["order_status"].astype(str).isin(chosen_status)]

filtered_orders = filtered["order_id"].dropna().nunique()
filtered_revenue = filtered["revenue"].sum()
filtered_units = filtered["quantity"].sum()
filtered_profit = filtered["profit"].sum()
aov = filtered_revenue / filtered_orders if filtered_orders else 0
unique_customers = filtered["customer_id"].nunique() if "customer_id" in filtered.columns else 0

k1,k2,k3,k4,k5 = st.columns(5)
k1.metric("Sales revenue", f"₹{filtered_revenue:,.0f}")
k2.metric("Orders", f"{filtered_orders:,}")
k3.metric("Customers", f"{unique_customers:,}")
k4.metric("Units sold", f"{filtered_units:,.0f}")
k5.metric("Average order value", f"₹{aov:,.0f}")
st.caption("Revenue = quantity × selling price across the selected order items. Profit = revenue − quantity × product cost. Metrics reflect the selected filters.")

tab1,tab2,tab3,tab4,tab5 = st.tabs(["Overview", "Sales & Products", "Customers", "Payments", "Data Explorer"])
with tab1:
    left,right = st.columns(2)
    monthly = filtered.dropna(subset=["order_date"]).groupby(filtered["order_date"].dt.to_period("M").astype(str), as_index=False)["revenue"].sum()
    monthly.columns = ["Month","Revenue"]
    left.subheader("Monthly revenue")
    if monthly.empty: left.info("No sales in this filter selection.")
    else: left.plotly_chart(px.line(monthly, x="Month", y="Revenue", markers=True), use_container_width=True)
    status = filtered.drop_duplicates("order_id")["order_status"].value_counts().rename_axis("Status").reset_index(name="Orders")
    right.subheader("Order status")
    if status.empty: right.info("No orders in this filter selection.")
    else: right.plotly_chart(px.pie(status, names="Status", values="Orders", hole=.45), use_container_width=True)
    st.subheader("Revenue by category")
    cat_rev = filtered.groupby("category_name", dropna=False)["revenue"].sum().sort_values(ascending=False).reset_index()
    if cat_rev.empty: st.info("No category data available.")
    else: st.plotly_chart(px.bar(cat_rev, x="category_name", y="revenue", color="revenue"), use_container_width=True)
with tab2:
    left,right = st.columns(2)
    top = filtered.groupby("product_name")["quantity"].sum().nlargest(10).sort_values().reset_index()
    left.subheader("Top 10 products by units")
    if top.empty: left.info("No product data.")
    else: left.plotly_chart(px.bar(top, x="quantity", y="product_name", orientation="h"), use_container_width=True)
    cat_profit = filtered.groupby("category_name")["profit"].sum().sort_values(ascending=False).reset_index()
    right.subheader("Profit by category")
    if cat_profit.empty: right.info("No profit data.")
    else: right.plotly_chart(px.bar(cat_profit, x="category_name", y="profit"), use_container_width=True)
    st.subheader("Product performance")
    product_table = filtered.groupby(["product_name","category_name"], dropna=False).agg(units=("quantity","sum"), revenue=("revenue","sum"), profit=("profit","sum")).sort_values("revenue", ascending=False).reset_index()
    st.dataframe(product_table, use_container_width=True, hide_index=True)
with tab3:
    customer_sales = filtered.groupby("customer_id", as_index=False).agg(revenue=("revenue","sum"), orders=("order_id","nunique"), units=("quantity","sum"))
    customer_sales = customer_sales.merge(customers[["customer_id","customer_name","city","state","gender","age"]], on="customer_id", how="left")
    left,right = st.columns(2)
    left.subheader("Top customers by revenue")
    left.dataframe(customer_sales.sort_values("revenue", ascending=False).head(10), use_container_width=True, hide_index=True)
    right.subheader("Customer age distribution")
    if customers["age"].dropna().empty: right.info("Age data is not available.")
    else: right.plotly_chart(px.histogram(customers, x="age", nbins=20), use_container_width=True)
    st.subheader("Customers by state")
    state_counts = customers["state"].value_counts().head(10).rename_axis("State").reset_index(name="Customers")
    st.plotly_chart(px.bar(state_counts, x="State", y="Customers"), use_container_width=True)
with tab4:
    p = payments.copy()
    if chosen_status:
        # Payment status is a separate dimension from order status; do not apply order-status filter here.
        pass
    left,right = st.columns(2)
    p_status = p["payment_status"].value_counts().rename_axis("Payment status").reset_index(name="Count")
    left.subheader("Payment status")
    left.plotly_chart(px.pie(p_status, names="Payment status", values="Count", hole=.45), use_container_width=True)
    p_method = p["payment_method"].value_counts().rename_axis("Method").reset_index(name="Payments")
    right.subheader("Payment methods")
    right.plotly_chart(px.bar(p_method, x="Method", y="Payments"), use_container_width=True)
    success = (p["payment_status"].astype(str).str.lower() == "success").sum()
    total = p["payment_id"].nunique()
    st.metric("Payment success rate", f"{(success/total*100 if total else 0):.1f}%")
    st.caption("Payment metrics use the full payments dataset and are not changed by sales filters.")
with tab5:
    st.subheader("Filtered order-item records")
    st.dataframe(filtered, use_container_width=True, hide_index=True)
    st.download_button("Download filtered sales CSV", filtered.to_csv(index=False).encode("utf-8"),
                       "filtered_sales.csv", "text/csv")
    st.subheader("Dataset health")
    health = pd.DataFrame([{"Dataset": name, "Rows": len(frame), "Columns": len(frame.columns),
                            "Missing cells": int(frame.isna().sum().sum()),
                            "Duplicate rows": int(frame.duplicated().sum())} for name,frame in d.items()])
    st.dataframe(health, use_container_width=True, hide_index=True)
