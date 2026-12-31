import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Superstore Sales EDA",
    layout="wide"
)

st.title("Superstore Sales Dashboard")

@st.cache_data
def load_data():
    df = pd.read_csv("superstore.csv", encoding="latin1")
    df.columns = df.columns.str.strip()
    df["Order Date"] = pd.to_datetime(
        df["Order Date"], errors="coerce"
    )
    return df

df = load_data()

st.sidebar.header("Filters")

regions = st.sidebar.multiselect(
    "Region", df["Region"].unique(),
    default=list(df["Region"].unique())
)

categories = st.sidebar.multiselect(
    "Category", df["Category"].unique(),
    default=list(df["Category"].unique())
)

df = df[
    df["Region"].isin(regions) &
    df["Category"].isin(categories)
]

c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Sales", f"${df['Sales'].sum():,.2f}")
c2.metric("Total Profit", f"${df['Profit'].sum():,.2f}")
c3.metric("Total Orders", df["Order ID"].nunique())
c4.metric("Customers", df["Customer ID"].nunique())

st.sidebar.download_button(
    "Export CSV",
    df.to_csv(index=False),
    "filtered_sales.csv",
    "text/csv"
)

left, right = st.columns(2)

with left:
    st.subheader("1. Sales by Category")
    st.plotly_chart(px.pie(
        df, names="Category", values="Sales"
    ), use_container_width=True)

    st.subheader("3. Monthly Sales Trend")
    monthly = df.groupby(
        df["Order Date"].dt.to_period("M")
    )["Sales"].sum().reset_index()
    monthly["Order Date"] = monthly["Order Date"].astype(str)
    st.plotly_chart(px.line(
        monthly, x="Order Date", y="Sales"
    ), use_container_width=True)

    st.subheader("5. Sales vs Profit")
    st.plotly_chart(px.scatter(
        df, x="Sales", y="Profit", color="Category"
    ), use_container_width=True)

    st.subheader("7. Profit Distribution")
    st.plotly_chart(px.histogram(
        df, x="Profit"
    ), use_container_width=True)

with right:
    st.subheader("2. Sales by Region")
    st.plotly_chart(px.bar(
        df.groupby("Region")["Sales"].sum().reset_index(),
        x="Region", y="Sales"
    ), use_container_width=True)

    st.subheader("4. Top 10 Sub-Categories")
    top = df.groupby("Sub-Category")["Sales"].sum()
    top = top.nlargest(10).reset_index()
    st.plotly_chart(px.bar(
        top, x="Sales", y="Sub-Category", orientation="h"
    ), use_container_width=True)

    st.subheader("6. Profit by Category")
    st.plotly_chart(px.box(
        df, x="Category", y="Profit"
    ), use_container_width=True)

    st.subheader("8. Discount vs Profit")
    st.plotly_chart(px.scatter(
        df, x="Discount", y="Profit", color="Category"
    ), use_container_width=True)

st.subheader("Filtered Dataset")
st.dataframe(df, use_container_width=True)
