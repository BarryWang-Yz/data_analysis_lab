import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(
    page_title="Online Retail Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded"
)

@st.cache_data
def load_data():
    df = pd.read_excel("../data/Online Retail.xlsx")
    df = df.dropna(subset=["CustomerID"])
    df = df[(df["Quantity"] > 0) & (df["UnitPrice"] > 0)]
    df["TotalPrice"] = df["Quantity"] * df["UnitPrice"]
    df["Month"] = df["InvoiceDate"].dt.to_period("M").astype(str)
    df["Year"] = df["InvoiceDate"].dt.year
    df["DayOfWeek"] = df["InvoiceDate"].dt.day_name()
    df["Hour"] = df["InvoiceDate"].dt.hour
    return df

df = load_data()

st.sidebar.title("📊 Filters")

countries = ["All"] + sorted(df["Country"].unique().tolist())
selected_country = st.sidebar.selectbox("Select Country", countries)

months = ["All"] + sorted(df["Month"].unique().tolist())
selected_month = st.sidebar.selectbox("Select Month", months)

df_filtered = df.copy()
if selected_country != "All":
    df_filtered = df_filtered[df_filtered["Country"] == selected_country]
if selected_month != "All":
    df_filtered = df_filtered[df_filtered["Month"] == selected_month]

st.title("🛒 Online Retail Sales Dashboard")
st.markdown("---")

col1, col2, col3, col4 = st.columns(4)

total_revenue = df_filtered["TotalPrice"].sum()
total_orders = df_filtered["InvoiceNo"].nunique()
total_customers = df_filtered["CustomerID"].nunique()
avg_order_value = df_filtered.groupby("InvoiceNo")["TotalPrice"].sum().mean()

with col1:
    st.metric("💰 Total Revenue", f"£{total_revenue:,.0f}")
with col2:
    st.metric("📦 Total Orders", f"{total_orders:,}")
with col3:
    st.metric("👥 Customers", f"{total_customers:,}")
with col4:
    st.metric("💵 Avg Order Value", f"£{avg_order_value:,.2f}")

st.markdown("---")

tab1, tab2, tab3 = st.tabs(["📈 Trends", "🌍 Geography", "📦 Products"])

with tab1:
    col1, col2 = st.columns(2)
    
    with col1:
        monthly_sales = df_filtered.groupby("Month")["TotalPrice"].sum().reset_index()
        fig = px.line(monthly_sales, x="Month", y="TotalPrice",
                      title="Monthly Sales Trend", markers=True)
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        hourly_sales = df_filtered.groupby("Hour")["TotalPrice"].sum().reset_index()
        fig = px.bar(hourly_sales, x="Hour", y="TotalPrice",
                     title="Hourly Sales Distribution")
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)
    
    dow_sales = df_filtered.groupby("DayOfWeek")["TotalPrice"].sum().reset_index()
    day_order = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
    dow_sales["DayOfWeek"] = pd.Categorical(dow_sales["DayOfWeek"], categories=day_order, ordered=True)
    dow_sales = dow_sales.sort_values("DayOfWeek")
    fig = px.bar(dow_sales, x="DayOfWeek", y="TotalPrice",
                 title="Sales by Day of Week", color="TotalPrice")
    fig.update_layout(height=400)
    st.plotly_chart(fig, use_container_width=True)

with tab2:
    col1, col2 = st.columns(2)
    
    with col1:
        country_sales = df_filtered.groupby("Country")["TotalPrice"].sum().nlargest(10).reset_index()
        fig = px.bar(country_sales, x="TotalPrice", y="Country",
                     orientation="h", title="Top 10 Countries by Sales")
        fig.update_layout(height=400, yaxis={"categoryorder": "total ascending"})
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        country_share = df_filtered.groupby("Country")["TotalPrice"].sum()
        top5 = country_share.nlargest(5)
        others = pd.Series({"Others": country_share.sum() - top5.sum()})
        pie_data = pd.concat([top5, others]).reset_index()
        pie_data.columns = ["Country", "Sales"]
        fig = px.pie(pie_data, values="Sales", names="Country",
                     title="Sales Distribution", hole=0.4)
        fig.update_layout(height=400)
        st.plotly_chart(fig, use_container_width=True)
    
    st.subheader("📊 Country Details")
    country_details = df_filtered.groupby("Country").agg({
        "TotalPrice": "sum",
        "InvoiceNo": "nunique",
        "CustomerID": "nunique"
    }).reset_index()
    country_details.columns = ["Country", "Revenue", "Orders", "Customers"]
    country_details = country_details.sort_values("Revenue", ascending=False).head(10)
    st.dataframe(country_details, use_container_width=True, hide_index=True)

with tab3:
    col1, col2 = st.columns(2)
    
    with col1:
        top_products = df_filtered.groupby("Description")["Quantity"].sum().nlargest(10).reset_index()
        fig = px.bar(top_products, x="Quantity", y="Description",
                     orientation="h", title="Top 10 Products by Quantity")
        fig.update_layout(height=400, yaxis={"categoryorder": "total ascending"})
        st.plotly_chart(fig, use_container_width=True)
    
    with col2:
        top_revenue = df_filtered.groupby("Description")["TotalPrice"].sum().nlargest(10).reset_index()
        fig = px.bar(top_revenue, x="TotalPrice", y="Description",
                     orientation="h", title="Top 10 Products by Revenue")
        fig.update_layout(height=400, yaxis={"categoryorder": "total ascending"})
        st.plotly_chart(fig, use_container_width=True)

st.markdown("---")
st.caption("📊 Online Retail Sales Dashboard | Data Analysis Lab")
