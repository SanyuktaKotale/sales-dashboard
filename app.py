import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

st.set_page_config(page_title="Sales Dashboard", layout="wide")

st.markdown("""
<style>
.stApp {
    background: linear-gradient(to right, #e3f2fd, #bbdefb);
}
</style>
""", unsafe_allow_html=True)

st.title("Sales Performance Dashboard")

df = pd.read_csv("sales_data.csv")

df["Date"] = pd.to_datetime(df["Date"], errors="coerce")

df["Units Sold"] = df["Units Sold"].fillna(df["Units Sold"].mean())
df["Unit Price"] = df["Unit Price"].fillna(df["Unit Price"].mean())
df["Total Revenue"] = df["Total Revenue"].fillna(df["Total Revenue"].mean())

df["Product Category"] = df["Product Category"].fillna("Unknown")
df["Product Name"] = df["Product Name"].fillna("Unknown")
df["Region"] = df["Region"].fillna("Unknown")
df["Payment Method"] = df["Payment Method"].fillna("Unknown")

df["Total Revenue"] = np.round(df["Units Sold"] * df["Unit Price"], 2)

st.sidebar.header("Filter Data")
st.sidebar.markdown("""
Use the filter below to explore sales data by region.
Charts will update automatically.
""")

selected_region = st.sidebar.selectbox(
    "Select Region",
    ["All"] + list(df["Region"].unique())
)


filtered_df = df.copy()

if selected_region != "All":
    filtered_df = filtered_df[filtered_df["Region"] == selected_region]

total_revenue = filtered_df["Total Revenue"].sum()
total_transactions = filtered_df["Transaction ID"].nunique()
total_units = filtered_df["Units Sold"].sum()
average_revenue = filtered_df["Total Revenue"].mean()

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Revenue", f"{total_revenue:,.0f}")
col2.metric("Transactions", total_transactions)
col3.metric("Units Sold", int(total_units))
col4.metric("Average Revenue", f"{average_revenue:,.0f}")

st.markdown("---")

col1, col2 = st.columns(2)

with col1:
    daily_sales = filtered_df.groupby("Date")["Total Revenue"].sum()

    fig1, ax1 = plt.subplots()
    ax1.plot(daily_sales.index, daily_sales.values, color="#1565C0")
    ax1.set_title("Daily Sales Trend")
    ax1.set_xlabel("Date")
    ax1.set_ylabel("Revenue")
    plt.xticks(rotation=45)

    st.pyplot(fig1)

with col2:
    region_sales = filtered_df.groupby("Region")["Total Revenue"].sum()

    fig2, ax2 = plt.subplots()
    ax2.bar(region_sales.index, region_sales.values, color="#E25590")
    ax2.set_title("Region Wise Sales")
    ax2.set_xlabel("Region")
    ax2.set_ylabel("Revenue")
    

    st.pyplot(fig2)

col3, col4 = st.columns(2)

with col3:
    payment_data = filtered_df["Payment Method"].value_counts()

    colors = ["#FF8A80", "#23DBC9", "#B39DDB", "#FFD54F", "#A5D6A7"]

    fig3, ax3 = plt.subplots()
    ax3.pie(payment_data.values,
            labels=payment_data.index,
            autopct="%1.1f%%",
            colors=colors)

    ax3.set_title("Payment Method Distribution")

    st.pyplot(fig3)

with col4:
    fig4, ax4 = plt.subplots()
    ax4.scatter(filtered_df["Units Sold"], filtered_df["Total Revenue"], color="#C62828")
    ax4.set_title("Units Sold vs Revenue")
    ax4.set_xlabel("Units Sold")
    ax4.set_ylabel("Revenue")

    st.pyplot(fig4)

st.markdown("---")
col5, col6 = st.columns(2)

with col5:
    category_sales = filtered_df.groupby("Product Category")["Total Revenue"].sum()

    fig5, ax5 = plt.subplots()
    ax5.bar(category_sales.index, category_sales.values, color="#CE93D8")
    ax5.set_title("Revenue by Product Category")
    ax5.set_xlabel("Category")
    ax5.set_ylabel("Revenue")
    plt.xticks(rotation=45)

    st.pyplot(fig5)

with col6:
    monthly_sales = filtered_df.resample("ME", on="Date")["Total Revenue"].sum()

    fig6, ax6 = plt.subplots()
    ax6.fill_between(monthly_sales.index,
                     monthly_sales.values,
                     color="#EF6C00",
                     alpha=0.5)

    ax6.set_title("Monthly Revenue Trend")
    ax6.set_xlabel("Month")
    ax6.set_ylabel("Revenue")
    plt.xticks(rotation=45)

    st.pyplot(fig6)

