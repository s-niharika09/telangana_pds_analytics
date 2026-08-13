import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# =====================================================
# PAGE CONFIG
# =====================================================

st.set_page_config(
    page_title="Telangana PDS FPS Dashboard",
    page_icon="🌾",
    layout="wide"
)

# =====================================================
# LOAD DATA
# =====================================================

@st.cache_data
def load_data():
    try:
        df = pd.read_csv("fps_clustered_final.csv")
        return df
    except FileNotFoundError:
        st.error("fps_clustered_final.csv not found.")
        return pd.DataFrame()

df = load_data()

if df.empty:
    st.stop()

# =====================================================
# TITLE
# =====================================================

st.title("🌾 Telangana PDS Fair Price Shop Dashboard")
st.markdown("Cluster-Based Analysis of Telangana Public Distribution System")

st.markdown("---")

# =====================================================
# SIDEBAR FILTERS
# =====================================================

st.sidebar.header("🎛 Filter Options")

district = st.sidebar.selectbox(
    "Select District",
    ["All"] + sorted(df["distName"].dropna().unique())
)

temp_df = df.copy()

if district != "All":
    temp_df = temp_df[temp_df["distName"] == district]

year = st.sidebar.selectbox(
    "Select Year",
    ["All"] + sorted(temp_df["year"].dropna().unique())
)

if year != "All":
    temp_df = temp_df[temp_df["year"] == year]

month = st.sidebar.selectbox(
    "Select Month",
    ["All"] + sorted(temp_df["month"].dropna().unique())
)

if month != "All":
    temp_df = temp_df[temp_df["month"] == month]

available_shops = sorted(
    temp_df["shopNo"].dropna().astype(str).unique()
)

shop_selection = st.sidebar.selectbox(
    "Select Shop Number",
    ["All"] + available_shops
)

filtered_df = temp_df.copy()

if shop_selection != "All":
    filtered_df = filtered_df[
        filtered_df["shopNo"].astype(str) == shop_selection
    ]

# =====================================================
# DOWNLOAD BUTTON
# =====================================================

csv = filtered_df.to_csv(index=False)

st.download_button(
    label="⬇ Download Filtered Dataset",
    data=csv,
    file_name="filtered_fps_data.csv",
    mime="text/csv"
)

# =====================================================
# RAW DATA
# =====================================================

with st.expander("🔍 View Filtered Dataset"):
    st.write(filtered_df.shape)
    st.dataframe(filtered_df.head(100))

# =====================================================
# KPI SECTION
# =====================================================

st.subheader("📊 Key Performance Indicators")

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.metric(
        "Total Shops",
        filtered_df["shopNo"].nunique()
    )

with col2:
    st.metric(
        "Districts",
        filtered_df["distName"].nunique()
    )

with col3:
    st.metric(
        "Clusters",
        filtered_df["Cluster"].nunique()
    )

with col4:
    st.metric(
        "Records",
        len(filtered_df)
    )

st.markdown("---")

# =====================================================
# DONUT + MAP
# =====================================================

left_col, right_col = st.columns((1, 1.5))

with left_col:

    st.subheader("🧩 Cluster Distribution")

    cluster_counts = (
        filtered_df["Cluster_Name"]
        .value_counts()
        .reset_index()
    )

    cluster_counts.columns = ["Cluster_Name", "Count"]

    if not cluster_counts.empty:

        fig_donut = px.pie(
            cluster_counts,
            names="Cluster_Name",
            values="Count",
            hole=0.5
        )

        st.plotly_chart(
            fig_donut,
            use_container_width=True
        )

with right_col:

    st.subheader("🗺 FPS Geospatial Map")

    map_df = filtered_df.dropna(
        subset=["latitude", "longitude"]
    ).copy()

    if not map_df.empty:

        map_df["Cluster_Str"] = (
            map_df["Cluster"].astype(str)
        )

        fig_map = px.scatter_mapbox(
            map_df,
            lat="latitude",
            lon="longitude",
            color="Cluster_Str",
            hover_name="shopNo",
            hover_data=[
                "Cluster_Name",
                "distName"
            ],
            zoom=5.5 if shop_selection == "All" else 12,
            height=450
        )

        fig_map.update_layout(
            mapbox_style="carto-positron",
            margin=dict(l=0, r=0, t=0, b=0)
        )

        st.plotly_chart(
            fig_map,
            use_container_width=True
        )

st.markdown("---")

# =====================================================
# CLUSTER SUMMARY
# =====================================================

st.subheader("📋 Cluster Summary")

cluster_summary = (
    filtered_df.groupby("Cluster_Name")
    .agg({
        "shopNo":"nunique",
        "utilization_ratio":"mean",
        "rolling_mean_trans_3m":"mean",
        "trans_volatility":"mean",
        "portability_rate":"mean"  # Ensure this column exists in fps_clustered_final.csv
    })
    .round(3)
)

st.dataframe(
    cluster_summary,
    use_container_width=True
)

st.markdown("---")

# =====================================================
# MONTHLY TREND
# =====================================================

st.subheader("📈 Monthly Transaction Trend")

trend = (
    filtered_df.groupby("month")
    ["rolling_mean_trans_3m"]
    .mean()
    .reset_index()
)

fig_trend = px.line(
    trend,
    x="month",
    y="rolling_mean_trans_3m",
    markers=True,
    title="Average Rolling Transactions"
)

st.plotly_chart(
    fig_trend,
    use_container_width=True
)

st.markdown("---")

# =====================================================
# CLUSTER COMPARISON
# =====================================================

st.subheader("📊 Cluster Performance Comparison")

cluster_perf = (
    filtered_df.groupby("Cluster_Name")
    [["utilization_ratio"]]
    .mean()
    .reset_index()
)

fig_bar = px.bar(
    cluster_perf,
    x="Cluster_Name",
    y="utilization_ratio",
    color="Cluster_Name"
)

st.plotly_chart(
    fig_bar,
    use_container_width=True
)

st.markdown("---")

# =====================================================
# SHOP DEEP DIVE
# =====================================================

st.subheader("🔍 Shop Deep Dive")

if shop_selection == "All":
    st.info("Select a Shop Number from the sidebar.")
else:
    shop_data = filtered_df.copy()

    if not shop_data.empty:
        cluster_id = shop_data["Cluster"].iloc[0]
        cluster_name = shop_data["Cluster_Name"].iloc[0]

        st.success(f"Shop {shop_selection} | Cluster: {cluster_name}")

        cluster_info = {
            0:"🟢 High Performing",
            1:"🔵 Stable",
            2:"🟡 Medium Risk",
            3:"🔴 Underperforming",
            4:"🟣 Seasonal" # Added to account for potential 5th cluster
        }

        st.info(cluster_info.get(cluster_id, "Cluster Group"))

        features = [
            "utilization_ratio",
            "rolling_mean_trans_3m",
            "trans_volatility",
            "portability_volatility"
        ]

        available_features = [f for f in features if f in df.columns]

        cluster_avg = (
            df[df["Cluster"] == cluster_id]
            [available_features]
            .mean()
        )

        shop_values = (
            shop_data[available_features]
            .iloc[0]
        )

        fig_radar = go.Figure()

        fig_radar.add_trace(
            go.Scatterpolar(
                r=shop_values.values,
                theta=available_features,
                fill="toself",
                name="Selected Shop"
            )
        )

        fig_radar.add_trace(
            go.Scatterpolar(
                r=cluster_avg.values,
                theta=available_features,
                fill="toself",
                name="Cluster Average"
            )
        )

        fig_radar.update_layout(
            polar=dict(
                radialaxis=dict(visible=True)
            ),
            height=500
        )

        st.plotly_chart(
            fig_radar,
            use_container_width=True
        )

        with st.expander("View Exact Metric Values"):
            comparison = pd.DataFrame({
                "Shop Value": shop_values,
                "Cluster Average": cluster_avg
            })
            st.dataframe(comparison, use_container_width=True)

# =====================================================
# FOOTER
# =====================================================

st.markdown("---")

st.caption(
    "Telangana PDS FPS Dashboard | Built using Streamlit, Plotly & Clustering Analysis"
)

#======================================================
# 🚨 Anomaly Detection (Top Risk Shops)
#======================================================
st.subheader("🚨 High Risk Shops")

risk_df = filtered_df.copy()

risk_df["Risk_Score"] = (
    risk_df["trans_volatility"] +
    risk_df["portability_volatility"] -
    risk_df["utilization_ratio"]
)

top_risk = (
    risk_df.sort_values("Risk_Score", ascending=False)
    [["shopNo", "distName", "Risk_Score", "Cluster_Name"]]
    .head(10)
)

# Fix: Cast shopNo to string for proper categorical rendering
top_risk["shopNo_str"] = top_risk["shopNo"].astype(str)

st.dataframe(top_risk[["shopNo", "distName", "Risk_Score", "Cluster_Name"]], use_container_width=True)

fig_risk = px.bar(
    top_risk.sort_values("Risk_Score"),
    x="Risk_Score",
    y="shopNo_str",
    color="Cluster_Name",
    orientation="h",
    text="Risk_Score",
    title="Top 10 High-Risk Shops"
)

fig_risk.update_traces(
    texttemplate="%{text:.2f}",
    textposition="outside"
)

fig_risk.update_layout(
    height=550,
    yaxis_title="Shop Number",
    xaxis_title="Risk Score",
    showlegend=True
)

st.plotly_chart(fig_risk, use_container_width=True)

#====================================================
# 🏆 Top Performing Shops
#====================================================

st.subheader("🏆 Top Performing Shops")

top_shops = (
    filtered_df.sort_values("utilization_ratio", ascending=False)
    [["shopNo", "distName", "utilization_ratio", "Cluster_Name"]]
    .head(10)
)

top_shops["shopNo_str"] = top_shops["shopNo"].astype(str)

st.dataframe(top_shops[["shopNo", "distName", "utilization_ratio", "Cluster_Name"]], use_container_width=True)

fig_top = px.bar(
    top_shops.sort_values("utilization_ratio"),
    x="utilization_ratio",
    y="shopNo_str",
    color="Cluster_Name",
    orientation="h",
    text="utilization_ratio",
    title="Top 10 Shops by Utilization Ratio"
)

fig_top.update_layout(
    yaxis_title="Shop Number",
    xaxis_title="Utilization Ratio",
    height=500
)

st.plotly_chart(fig_top, use_container_width=True)

#===================================================
# Least Performing Shops
#===================================================

st.subheader("📉 Least Performing Shops")

bottom_shops = (
    filtered_df.sort_values("utilization_ratio")
    [["shopNo", "distName", "utilization_ratio", "Cluster_Name"]]
    .head(10)
)

bottom_shops["shopNo_str"] = bottom_shops["shopNo"].astype(str)

st.dataframe(bottom_shops[["shopNo", "distName", "utilization_ratio", "Cluster_Name"]], use_container_width=True)

fig_bottom = px.bar(
    bottom_shops.sort_values("utilization_ratio", ascending=False),
    x="utilization_ratio",
    y="shopNo_str",
    color="Cluster_Name",
    orientation="h",
    text="utilization_ratio",
    title="Least 10 Shops by Utilization Ratio"
)

fig_bottom.update_layout(
    yaxis_title="Shop Number",
    xaxis_title="Utilization Ratio",
    height=500
)

st.plotly_chart(fig_bottom, use_container_width=True)

#======================================================
# 🏅 District Ranking
#======================================================

st.subheader("🏅 District Ranking")

district_rank = (
    filtered_df.groupby("distName")
    ["utilization_ratio"]
    .mean()
    .reset_index()
)

district_rank = district_rank.sort_values(
    "utilization_ratio",
    ascending=False
)

fig_rank = px.bar(
    district_rank,
    x="distName",
    y="utilization_ratio",
    color="utilization_ratio"
)

st.plotly_chart(fig_rank, use_container_width=True)

#===================================================
# 🌾 Commodity Distribution
#==================================================

st.subheader("🌾 Commodity Distribution")

commodity_cols = [
    "riceAfsc",
    "riceFsc",
    "riceAap",
    "wheat",
    "sugar",
    "rgdal",
    "kerosene"
]

# Ensure only existing commodity columns are used to prevent KeyError
available_commodities = [c for c in commodity_cols if c in filtered_df.columns]

commodity_data = (
    filtered_df[available_commodities]
    .sum()
    .reset_index()
)

commodity_data.columns = ["Commodity", "Quantity"]

fig = px.bar(
    commodity_data,
    x="Commodity",
    y="Quantity",
    color="Commodity"
)

st.plotly_chart(fig, use_container_width=True)