
import streamlit as st
import pandas as pd
import plotly.express as px

# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="Retail Intelligence",
    page_icon="📊",
    layout="wide"
)

# ==========================================
# 2. CUSTOM CSS
# ==========================================

st.markdown("""
<style>
.stApp {
    background-color: #101827;
    color: #F8FAFC;
}

[data-testid="stSidebar"] {
    background-color: #182438;
}

h1, h2, h3 {
    color: #F8FAFC;
}

[data-testid="stMetric"] {
    background-color: #1E293B;
    border: 1px solid #334155;
    padding: 20px;
    border-radius: 12px;
}

[data-testid="stMetricLabel"] {
    color: #CBD5E1;
}

[data-testid="stMetricValue"] {
    color: #38BDF8;
}

div[data-testid="stPlotlyChart"] {
    background-color: #1E293B;
    border-radius: 12px;
    padding: 10px;
}
</style>
""", unsafe_allow_html=True)

# ==========================================
# 3. LOAD DATA
# ==========================================

df = pd.read_csv("data/cleaned_superstore.csv")
df["Order Date"] = pd.to_datetime(df["Order Date"])

# ==========================================
# 4. HEADER
# ==========================================

st.title("📊 RETAIL INTELLIGENCE")
st.markdown("### Sales Performance & Business Analytics")
st.caption("Interactive Business Intelligence Dashboard | 2014–2017")

st.divider()

# ==========================================
# 5. SIDEBAR FILTERS
# ==========================================

st.sidebar.title("⚙️ Dashboard Controls")

regions = st.sidebar.multiselect(
    "Region",
    sorted(df["Region"].unique()),
    default=sorted(df["Region"].unique())
)

categories = st.sidebar.multiselect(
    "Category",
    sorted(df["Category"].unique()),
    default=sorted(df["Category"].unique())
)

segments = st.sidebar.multiselect(
    "Customer Segment",
    sorted(df["Segment"].unique()),
    default=sorted(df["Segment"].unique())
)

filtered_df = df[
    (df["Region"].isin(regions)) &
    (df["Category"].isin(categories)) &
    (df["Segment"].isin(segments))
].copy()

# ==========================================
# 6. KPI METRICS
# ==========================================

st.subheader("📈 Business Overview")

total_sales = filtered_df["Sales"].sum()
total_profit = filtered_df["Profit"].sum()
total_orders = filtered_df["Order ID"].nunique()
total_customers = filtered_df["Customer ID"].nunique()

profit_margin = (
    total_profit / total_sales * 100
    if total_sales != 0 else 0
)

c1, c2, c3, c4, c5 = st.columns(5)

c1.metric("Total Revenue", f"${total_sales:,.0f}")
c2.metric("Net Profit", f"${total_profit:,.0f}")
c3.metric("Orders", f"{total_orders:,}")
c4.metric("Customers", f"{total_customers:,}")
c5.metric("Profit Margin", f"{profit_margin:.2f}%")

st.divider()

# Shared chart theme
chart_theme = "plotly_dark"

# ==========================================
# 7. CATEGORY PERFORMANCE
# ==========================================

st.subheader("📦 Category Performance")

category_data = filtered_df.groupby(
    "Category", as_index=False
)[["Sales", "Profit"]].sum()

fig1 = px.bar(
    category_data,
    x="Category",
    y=["Sales", "Profit"],
    barmode="group",
    title="Sales vs Profit by Category",
    template=chart_theme
)

st.plotly_chart(fig1, use_container_width=True)

# ==========================================
# 8. REGIONAL PERFORMANCE
# ==========================================

st.subheader("🌍 Regional Performance")

region_data = filtered_df.groupby(
    "Region", as_index=False
)[["Sales", "Profit"]].sum()

fig2 = px.bar(
    region_data,
    x="Region",
    y="Sales",
    color="Region",
    title="Regional Sales",
    template=chart_theme
)

st.plotly_chart(fig2, use_container_width=True)

# ==========================================
# 9. MONTHLY SALES TREND
# ==========================================

st.subheader("📅 Monthly Revenue Trend")

filtered_df["Year-Month"] = (
    filtered_df["Order Date"].dt.to_period("M").astype(str)
)

monthly_data = filtered_df.groupby(
    "Year-Month", as_index=False
)["Sales"].sum()

fig3 = px.line(
    monthly_data,
    x="Year-Month",
    y="Sales",
    markers=True,
    title="Monthly Sales Trend",
    template=chart_theme
)

st.plotly_chart(fig3, use_container_width=True)

# ==========================================
# 10. TOP PRODUCTS
# ==========================================

st.subheader("🏆 Top 10 Products")

top_products = (
    filtered_df.groupby("Product Name", as_index=False)["Sales"]
    .sum()
    .sort_values("Sales", ascending=False)
    .head(10)
)

fig4 = px.bar(
    top_products.sort_values("Sales"),
    x="Sales",
    y="Product Name",
    orientation="h",
    title="Best-Selling Products",
    template=chart_theme
)

st.plotly_chart(fig4, use_container_width=True)

# ==========================================
# 11. SUB-CATEGORY PROFIT
# ==========================================

st.subheader("💰 Sub-Category Profitability")

subcategory_data = filtered_df.groupby(
    "Sub-Category", as_index=False
)["Profit"].sum().sort_values("Profit")

fig5 = px.bar(
    subcategory_data,
    x="Profit",
    y="Sub-Category",
    orientation="h",
    color="Profit",
    color_continuous_scale="RdYlGn",
    title="Profit by Sub-Category",
    template=chart_theme
)

st.plotly_chart(fig5, use_container_width=True)

# ==========================================
# 12. CUSTOMER SEGMENTS
# ==========================================

st.subheader("👥 Customer Segments")

segment_data = filtered_df.groupby(
    "Segment", as_index=False
)["Sales"].sum()

fig6 = px.pie(
    segment_data,
    names="Segment",
    values="Sales",
    hole=0.45,
    title="Sales Distribution by Segment",
    template=chart_theme
)

st.plotly_chart(fig6, use_container_width=True)

# ==========================================
# 13. DISCOUNT ANALYSIS
# ==========================================

st.subheader("🏷️ Discount vs Profit")

fig7 = px.scatter(
    filtered_df,
    x="Discount",
    y="Profit",
    color="Category",
    hover_data=["Product Name", "Sales"],
    title="Impact of Discounts on Profit",
    template=chart_theme
)

st.plotly_chart(fig7, use_container_width=True)

# ==========================================
# 14. TOP CUSTOMERS
# ==========================================

st.subheader("🌟 Top Customers")

top_customers = (
    filtered_df.groupby("Customer Name", as_index=False)["Sales"]
    .sum()
    .sort_values("Sales", ascending=False)
    .head(10)
)

st.dataframe(top_customers, use_container_width=True)

# ==========================================
# 15. DOWNLOAD REPORT
# ==========================================

st.download_button(
    "📥 Download Filtered Report",
    data=filtered_df.to_csv(index=False).encode("utf-8"),
    file_name="retail_sales_report.csv",
    mime="text/csv"
)

# ==========================================
# 16. DATASET
# ==========================================

with st.expander("View Dataset"):
    st.dataframe(filtered_df, use_container_width=True)

# ==========================================
# 17. FOOTER
# ==========================================

st.divider()

st.caption(
    "Retail Intelligence Dashboard | "
    "Python • Pandas • Plotly • Streamlit"
)

