
import streamlit as st
import pandas as pd
import plotly.express as px

from pathlib import Path

# 1. Page configuration
st.set_page_config(
    page_title="RetailPulse Dashboard",
    page_icon="📊",
    layout="wide"
)

# 2. Project paths
BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data" / "analysis"

# 3. Load data
sales_kpis = pd.read_csv(DATA_DIR / "sales_kpis.csv")
weekly_sales = pd.read_csv(DATA_DIR / "weekly_sales.csv")
category_performance = pd.read_csv(
    DATA_DIR / "category_performance.csv"
)

inventory_kpis = pd.read_csv(
    DATA_DIR / "inventory_kpis.csv"
)

store_inventory = pd.read_csv(
    DATA_DIR / "store_inventory_risk.csv"
)

sku_stockout = pd.read_csv(
    DATA_DIR / "sku_stockout_analysis.csv"
)

replenishment = pd.read_csv(
    DATA_DIR / "replenishment_recommendations.csv"
)

# 4. Extract KPI values
total_revenue = sales_kpis.loc[
    sales_kpis["Metric"] == "Total Revenue", "Value"
].iloc[0]

total_units = sales_kpis.loc[
    sales_kpis["Metric"] == "Total Units", "Value"
].iloc[0]

avg_price = sales_kpis.loc[
    sales_kpis["Metric"] == "Average Selling Price", "Value"
].iloc[0]

review_required = (
    replenishment["data_quality_flag"] == "Review Required"
).sum()

stores_affected = replenishment.loc[
    replenishment["data_quality_flag"] == "Review Required",
    "store_id"
].nunique()


# 4.2 Extract inventory KPIs
def get_inventory_value(metric):
    return inventory_kpis.loc[
        inventory_kpis["metric"] == metric, "value"
    ].iloc[0]


availability_rate = get_inventory_value("Availability Rate")
stockout_rate = get_inventory_value("Stockout Rate")
missing_rate = get_inventory_value("Missing Data Rate")

total_checks = get_inventory_value("Total Checks")

# 5. Dashboard title
st.title("RetailPulse")
st.subheader("Retail Performance Dashboard")

st.markdown(
    "Monitor sales performance and inventory health across stores."
)

st.divider()

# 6. KPI metrics
st.subheader("Sales Overview")

col1, col2, col3 = st.columns(3)

col1.metric(
    "Total Revenue",
    f"€{total_revenue:,.2f}"
)

col2.metric(
    "Total Units Sold",
    f"{total_units:,.0f}"
)

col3.metric(
    "Average Selling Price",
    f"€{avg_price:.2f}"
)

st.divider()

# 7. Weekly sales trend
st.subheader("Weekly Sales Trend")

weekly_sales["week_start"] = pd.to_datetime(
    weekly_sales["week_start"]
)

fig = px.line(
    weekly_sales,
    x="week_start",
    y="revenue",
    markers=True,
    title="Weekly Revenue"
)

fig.update_layout(
    xaxis_title="Week",
    yaxis_title="Revenue (€)",
    hovermode="x unified"
)

st.plotly_chart(fig, use_container_width=True)

# 8. Category performance
st.subheader("Category Performance")

fig_category = px.bar(
    category_performance.sort_values(
        "revenue", ascending=False
    ),
    x="category",
    y="revenue",
    text_auto=",.0f",
    title="Revenue by Category"
)

fig_category.update_layout(
    xaxis_title="Category",
    yaxis_title="Revenue (€)"
)

st.plotly_chart(
    fig_category,
    use_container_width=True
)


# 9. Inventory Health
st.divider()
st.header("Inventory Health")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Stock Checks",
    f"{total_checks:,.0f}"
)

col2.metric(
    "Availability Rate",
    f"{availability_rate:.1f}%"
)

col3.metric(
    "Stockout Rate",
    f"{stockout_rate:.1f}%"
)

col4.metric(
    "Missing Data Rate",
    f"{missing_rate:.2f}%"
)

# 10. Store Inventory Risk
st.subheader("Store Inventory Risk")

store_inventory["store_id"] = (
    store_inventory["store_id"].astype(str)
)

store_inventory["missing_rate"] = (
    store_inventory["missing"]
    / store_inventory["total_checks"] * 100
)

fig_store = px.bar(
    store_inventory.sort_values(
        "stockout_rate", ascending=False
    ),
    x="store_id",
    y="stockout_rate",
    text_auto=".2f",
    title="Stockout Rate by Store",
    labels={
        "store_id": "Store",
        "stockout_rate": "Stockout Rate (%)"
    }
)

fig_store.update_xaxes(
    tickmode="linear",
    tick0=1,
    dtick=1
)

st.plotly_chart(
    fig_store,
    use_container_width=True
)

# 11. Missing Data by Store
st.subheader("Inventory Data Quality by Store")

fig_missing = px.bar(
    store_inventory.sort_values(
        "missing_rate", ascending=False
    ),
    x="store_id",
    y="missing_rate",
    text_auto=".2f",
    title="Missing Status Rate by Store",
    labels={
        "store_id": "Store",
        "missing_rate": "Missing Status Rate (%)"
    }
)

fig_store.update_xaxes(
    tickmode="linear",
    tick0=1,
    dtick=1
)

st.plotly_chart(
    fig_missing,
    use_container_width=True
)

# 12. SKU Stockout Analysis
st.subheader("SKU Stockout Analysis")

fig_sku = px.bar(
    sku_stockout.sort_values(
        "stockout_rate", ascending=True
    ),
    x="stockout_rate",
    y="sku",
    orientation="h",
    text_auto=".2f",
    title="Stockout Rate by SKU",
    labels={
        "sku": "Product",
        "stockout_rate": "Stockout Rate (%)"
    }
)

st.plotly_chart(
    fig_sku,
    use_container_width=True
)

# 13. Detailed SKU Data
with st.expander("View Detailed SKU Data"):
    st.dataframe(
        sku_stockout,
        use_container_width=True
    )

# 14. Data Quality Overview
st.divider()
st.header("Data Quality Overview")

col1, col2 = st.columns(2)

col1.metric(
    "Records Requiring Review",
    f"{review_required}"
)

col2.metric(
    "Stores Affected",
    f"{stores_affected}"
)

st.subheader("Data Quality Issues by Store")

store_data_quality = (
    replenishment[
        replenishment["data_quality_flag"] == "Review Required"
    ]
    .groupby("store_id")
    .size()
    .reset_index(name="review_required")
)

fig_quality = px.bar(
    store_data_quality.sort_values(
        "review_required", ascending=False
    ),
    x="store_id",
    y="review_required",
    text_auto=True,
    title="Records Requiring Review by Store",
    labels={
        "store_id": "Store",
        "review_required": "Records Requiring Review"
    }
)

fig_quality.update_xaxes(
    tickmode="linear",
    tick0=1,
    dtick=1
)

st.plotly_chart(
    fig_quality,
    use_container_width=True
)

with st.expander("View Records Requiring Review"):

    review_records = replenishment[
        replenishment["data_quality_flag"] == "Review Required"
    ].copy()

    review_records["latest_status"] = (
        review_records["latest_status"]
        .fillna("Missing / Review Required")
    )

    st.dataframe(
        review_records,
        use_container_width=True
    )