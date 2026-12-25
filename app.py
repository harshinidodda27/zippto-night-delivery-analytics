mport streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Zippto Night Delivery Analytics",
    page_icon="🌙",
    layout="wide"
)

st.title("🌙 Zippto Night Delivery Analytics")
st.caption("Night delivery performance | 00:00–04:00 IST")

# Load data
orders = pd.read_csv("zippto_dashboard/delivered_orders.csv")
city_data = pd.read_csv("zippto_dashboard/city_night_profitability.csv")
experiment = pd.read_csv("zippto_dashboard/experiment_assignment.csv")

orders["created_at_ist"] = pd.to_datetime(orders["created_at_ist"])
orders["week"] = (
    orders["created_at_ist"]
    .dt.to_period("W-SUN")
    .astype(str)
)

# Join experiment assignments
orders = orders.merge(
    experiment[["customer_id", "experiment_group"]],
    on="customer_id",
    how="left"
)

# Sidebar filters
st.sidebar.header("Dashboard Filters")

cities = ["All"] + sorted(orders["city_clean"].dropna().unique())
selected_city = st.sidebar.selectbox("City", cities)

time_bands = ["All", "Day", "Night"]
selected_band = st.sidebar.selectbox("Time Band", time_bands)

weeks = ["All"] + sorted(orders["week"].dropna().unique())
selected_week = st.sidebar.selectbox("Week", weeks)

groups = ["All"] + sorted(
    orders["experiment_group"].dropna().unique()
)
selected_group = st.sidebar.selectbox("Experiment Group", groups)

# Apply filters
filtered = orders.copy()

if selected_city != "All":
    filtered = filtered[filtered["city_clean"] == selected_city]

if selected_band != "All":
    filtered = filtered[filtered["hour_band"] == selected_band]

if selected_week != "All":
    filtered = filtered[filtered["week"] == selected_week]

if selected_group != "All":
    filtered = filtered[
        filtered["experiment_group"] == selected_group
    ]

# KPIs
total_orders = filtered["order_id"].nunique()
total_gmv = filtered["gmv"].sum()
aov = filtered["gmv"].mean() if total_orders else 0

on_time = (
    filtered["delivered_minutes"] <= filtered["promised_minutes"]
).mean() * 100 if total_orders else 0

# Night repeat rate
night_customer_orders = filtered[
    filtered["hour_band"] == "Night"
].groupby("customer_id")["order_id"].nunique()

night_repeat_rate = (
    (night_customer_orders >= 2).sum()
    / len(night_customer_orders) * 100
    if len(night_customer_orders) else 0
)

# Contribution margin
night_orders = filtered[
    filtered["hour_band"] == "Night"
]["order_id"].nunique()

variable_cm = filtered["variable_cm"].sum()

# Fixed cost allocation only for the selected date window.
if selected_band == "Day" or night_orders == 0:
    fixed_cost = 0
else:
    start_date = orders["created_at_ist"].min().normalize()
    end_date = orders["created_at_ist"].max().normalize()

    if selected_week != "All":
        week_start = pd.Timestamp(selected_week.split("/")[0])
        week_end = week_start + pd.Timedelta(days=6)
        start_date = max(start_date, week_start)
        end_date = min(end_date, week_end)

    number_of_nights = max(
        0, (end_date - start_date).days + 1
    )

    enabled_stores = 16 if selected_city == "All" else 4
    fixed_cost = enabled_stores * number_of_nights * 2300

total_cm = variable_cm - fixed_cost
cm_per_order = total_cm / total_orders if total_orders else 0

# KPI display
st.subheader("Key Performance Indicators")

c1, c2, c3 = st.columns(3)
c1.metric("Delivered Orders", f"{total_orders:,}")
c2.metric("Gross GMV", f"₹{total_gmv:,.0f}")
c3.metric("Average Order Value", f"₹{aov:,.2f}")

c4, c5, c6 = st.columns(3)
c4.metric("On-time Delivery", f"{on_time:.2f}%")
c5.metric("CM per Order", f"₹{cm_per_order:,.2f}")
c6.metric("Night Repeat Rate", f"{night_repeat_rate:.2f}%")

st.caption(
    "CM includes allocated night-store fixed costs. "
    "When filtering by experiment group, this is a subset view, "
    "not a standalone experiment-group profitability estimate."
)

st.divider()

# Weekly trend
st.subheader("Weekly Order Trend")

weekly = (
    filtered.groupby(["week", "hour_band"])
    .size()
    .reset_index(name="orders")
)

if not weekly.empty:
    weekly_pivot = weekly.pivot(
        index="week",
        columns="hour_band",
        values="orders"
    ).fillna(0)

    st.line_chart(weekly_pivot)
else:
    st.info("No orders for the selected filters.")

# City profitability
st.subheader("Night Profitability by City")
st.bar_chart(
    city_data.set_index("city_clean")["cm_per_order"]
)

# Experiment summary
st.subheader("Free Delivery Experiment")

experiment_summary = (
    filtered.groupby("experiment_group")
    .agg(
        assigned_customers=("customer_id", "nunique"),
        delivered_orders=("order_id", "nunique"),
        average_gmv=("gmv", "mean")
    )
    .reset_index()
)

st.dataframe(experiment_summary, use_container_width=True)

# Privacy-safe aggregate detail
st.subheader("Order Summary by City and Time Band")

summary = (
    filtered.groupby(["city_clean", "hour_band"])
    .agg(
        delivered_orders=("order_id", "nunique"),
        gross_gmv=("gmv", "sum"),
        average_gmv=("gmv", "mean")
    )
    .reset_index()
)

st.dataframe(summary, use_container_width=True)

st.caption("Zippto Analytics | Competition Project")

