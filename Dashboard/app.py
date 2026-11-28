import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from datetime import datetime

# ============================================================
# PAGE CONFIG
# ============================================================
st.set_page_config(
    page_title="Nassau Candy | Shipping Analytics",
    page_icon="🍫",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================
# THEME
# ============================================================
BG = "#08152F"
PANEL = "#10264A"
PANEL_2 = "#142F59"
BORDER = "#254879"
TEXT = "#F4F7FC"
MUTED = "#AFC2DF"
CYAN = "#20D6D2"
BLUE = "#3B9BFF"
PURPLE = "#A78BFA"
PINK = "#F472B6"
GOLD = "#FBBF24"
GREEN = "#4ADE80"
ORANGE = "#FB923C"

st.markdown(
    f"""
    <style>
    .stApp {{
        background: radial-gradient(circle at 85% 0%, #142D58 0%, {BG} 42%);
        color: {TEXT};
    }}
    [data-testid="stHeader"] {{ background: transparent; }}
    .block-container {{
        padding-top: 1.1rem;
        padding-bottom: 1.5rem;
        max-width: 1800px;
    }}
    h1, h2, h3, h4, p, label, span {{
        color: {TEXT};
    }}
    [data-testid="stSidebar"] {{
        background: linear-gradient(180deg, #10264A 0%, #0B1B38 100%);
        border-right: 1px solid {BORDER};
    }}
    [data-testid="stSidebar"] h1,
    [data-testid="stSidebar"] h2,
    [data-testid="stSidebar"] h3 {{
        color: {TEXT} !important;
    }}
    [data-testid="stMetric"] {{
        background: linear-gradient(145deg, #17345F 0%, #10264A 100%);
        border: 1px solid #315887;
        border-radius: 15px;
        padding: 14px 16px;
        box-shadow: 0 7px 20px rgba(0,0,0,.18);
        min-height: 112px;
    }}
    [data-testid="stMetricLabel"] {{
        color: #BFD0E8 !important;
        font-size: 0.82rem !important;
        font-weight: 600;
    }}
    [data-testid="stMetricValue"] {{
        color: #FFFFFF !important;
        font-size: 1.55rem !important;
        font-weight: 750;
    }}
    [data-testid="stMetricDelta"] {{ font-size: .78rem !important; }}
    div[data-testid="stTabs"] button {{
        color: #C8D8EE;
        font-weight: 650;
    }}
    div[data-testid="stTabs"] button[aria-selected="true"] {{
        color: {CYAN};
        border-bottom-color: {CYAN};
    }}
    div[data-testid="stAlert"] {{
        border-radius: 12px;
    }}
    .hero {{
        background: linear-gradient(105deg, #132E58 0%, #0D2042 60%, #251B55 100%);
        border: 1px solid #315887;
        border-radius: 18px;
        padding: 19px 24px;
        margin-bottom: 18px;
        box-shadow: 0 10px 28px rgba(0,0,0,.20);
    }}
    .hero-title {{
        font-size: 1.8rem;
        font-weight: 800;
        line-height: 1.15;
        color: white;
        margin: 0;
    }}
    .hero-sub {{
        color: #C3D4EC;
        font-size: .98rem;
        margin-top: 6px;
    }}
    .section-title {{
        color: white;
        font-size: 1.12rem;
        font-weight: 750;
        margin: 5px 0 10px 0;
    }}
    .small-note {{
        color: #AFC2DF;
        font-size: .78rem;
    }}
    .stPlotlyChart {{
        background: transparent;
    }}
    hr {{ border-color: #29466F; }}

/* SIDEBAR SELECTBOX: dark control + dark dropdown menu */
[data-testid="stSidebar"] [data-testid="stSelectbox"] [data-baseweb="select"] > div {{
    background-color: #1B3763 !important;
    border: 1px solid #45658F !important;
    border-radius: 10px !important;
    box-shadow: none !important;
}}

/* BaseWeb nests the selected value inside several divs */
[data-testid="stSidebar"] [data-testid="stSelectbox"] [data-baseweb="select"] > div div {{
    background-color: #1B3763 !important;
    color: #FFFFFF !important;
}}

[data-testid="stSidebar"] [data-testid="stSelectbox"] [data-baseweb="select"] input,
[data-testid="stSidebar"] [data-testid="stSelectbox"] [data-baseweb="select"] span {{
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
}}

[data-testid="stSidebar"] [data-testid="stSelectbox"] [data-baseweb="select"] svg {{
    fill: #FFFFFF !important;
    color: #FFFFFF !important;
}}

/* Dropdown menu appears in a portal outside the sidebar */
[data-baseweb="popover"] [role="listbox"] {{
    background-color: #142F59 !important;
}}

[data-baseweb="popover"] [role="option"],
[data-baseweb="popover"] [role="option"] div {{
    background-color: #142F59 !important;
    color: #FFFFFF !important;
}}

[data-baseweb="popover"] [role="option"]:hover,
[data-baseweb="popover"] [role="option"]:hover div {{
    background-color: #254879 !important;
    color: #FFFFFF !important;
}}

/* Streamlit React-Aria selectbox input: keep the selected field dark */
[data-testid="stSidebar"] input[role="combobox"] {{
    background-color: #1B3763 !important;
    color: #FFFFFF !important;
    -webkit-text-fill-color: #FFFFFF !important;
    border: 1px solid #45658F !important;
    border-radius: 10px !important;
}}

[data-testid="stSidebar"] input[role="combobox"]::placeholder {{
    color: #FFFFFF !important;
    opacity: 1 !important;
}}

</style>
    """,
    unsafe_allow_html=True
)

# ============================================================
# DATA
# ============================================================
DATA_PATH = "Analysis/Route_Analysis/distance_analysis_results.csv"

@st.cache_data
def load_data(path):
    data = pd.read_csv(path)
    if "Order Date" in data.columns:
        data["Order Date"] = pd.to_datetime(data["Order Date"], errors="coerce")
    return data

try:
    df = load_data(DATA_PATH)
except Exception as exc:
    st.error(f"Could not load the project dataset from: {DATA_PATH}")
    st.code(str(exc))
    st.info("Run this app from the Nassau_Candy_Shipping_Analysis project root folder.")
    st.stop()

required_columns = [
    "Order ID", "Sales", "Gross Profit", "Shipping Lead Time",
    "Distance (KM)", "Region", "Factory", "Ship Mode", "Order Date"
]
missing = [col for col in required_columns if col not in df.columns]
if missing:
    st.error("The dataset is missing required columns:")
    st.write(", ".join(missing))
    st.stop()

# ============================================================
# SIDEBAR FILTERS
# ============================================================
st.sidebar.markdown("## 🍫 Nassau Candy")
st.sidebar.caption("Shipping Analytics Dashboard")
st.sidebar.divider()
st.sidebar.markdown("### 🎛️ Dashboard Filters")

def filter_options(series):
    return ["All"] + sorted(series.dropna().unique().tolist(), key=lambda x: str(x))

selected_region = st.sidebar.selectbox("Region", filter_options(df["Region"]))
selected_factory = st.sidebar.selectbox("Factory", filter_options(df["Factory"]))
selected_ship_mode = st.sidebar.selectbox("Ship Mode", filter_options(df["Ship Mode"]))

year_values = sorted(df["Order Date"].dt.year.dropna().astype(int).unique().tolist())
selected_year = st.sidebar.selectbox("Year", ["All"] + year_values)

filtered_df = df.copy()
if selected_region != "All":
    filtered_df = filtered_df[filtered_df["Region"] == selected_region]
if selected_factory != "All":
    filtered_df = filtered_df[filtered_df["Factory"] == selected_factory]
if selected_ship_mode != "All":
    filtered_df = filtered_df[filtered_df["Ship Mode"] == selected_ship_mode]
if selected_year != "All":
    filtered_df = filtered_df[filtered_df["Order Date"].dt.year == selected_year]


# ============================================================
# CHART HELPERS
# ============================================================
def style_fig(fig, height=360, legend=True):
    fig.update_layout(
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(color=TEXT, family="Arial", size=12),
        height=height,
        margin=dict(l=18, r=18, t=48, b=25),
        legend=dict(
            bgcolor="rgba(0,0,0,0)",
            font=dict(color=MUTED),
            orientation="h",
            yanchor="bottom",
            y=1.02,
            xanchor="right",
            x=1
        ) if legend else dict(font=dict(color=MUTED)),
        title=dict(font=dict(color=TEXT, size=16), x=0.02)
    )
    fig.update_xaxes(
        gridcolor="rgba(160,185,220,.12)",
        zerolinecolor="rgba(160,185,220,.15)",
        linecolor=BORDER,
        tickfont=dict(color=MUTED)
    )
    fig.update_yaxes(
    showgrid=False,
    zeroline=False,
    linecolor=BORDER,
    tickfont=dict(color=MUTED)
)
    return fig

def show_chart(fig, key=None):
    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar": False}, key=key)

def unique_orders(data):
    return data["Order ID"].nunique() if not data.empty else 0

# ============================================================
# HEADER
# ============================================================
st.markdown(
    """
    <div class="hero">
      <div class="hero-title">🍫 Nassau Candy Distributor</div>
      <div class="hero-sub">Factory-to-Customer Shipping Route Efficiency Analysis</div>
    </div>
    """,
    unsafe_allow_html=True
)

if filtered_df.empty:
    st.warning("No records match the selected filters. Please change one or more filters.")
    st.stop()

# ============================================================
# KPI CALCULATIONS
# ============================================================
total_orders = unique_orders(filtered_df)
total_sales = filtered_df["Sales"].sum()
total_profit = filtered_df["Gross Profit"].sum()
avg_lead = filtered_df["Shipping Lead Time"].mean()
avg_distance = filtered_df["Distance (KM)"].mean()
delayed_orders = unique_orders(filtered_df[filtered_df["Shipping Lead Time"] > 3])
delay_pct = delayed_orders / total_orders * 100 if total_orders else 0


st.markdown("### 📊 Business Performance Overview")

kpi_colors = [
    "#193B63",  # Blue - Total Orders
    "#17483F",  # Green - Total Sales
    "#49351D",  # Gold - Gross Profit
    "#402B5C",  # Purple - Avg Lead Time
    "#25434D",  # Teal - Avg Distance
    "#51303B"   # Rose - Delay Frequency
]

kpi_data = [
    ("Total Orders", f"{total_orders:,}"),
    ("Total Sales", f"{total_sales:,.2f}"),
    ("Gross Profit", f"{total_profit:,.2f}"),
    ("Avg Lead Time", f"{avg_lead:.2f} days"),
    ("Avg Distance", f"{avg_distance:,.0f} km"),
    ("Delay Frequency", f"{delay_pct:.2f}%")
]

k_cols = st.columns(6)

for col, (label, value), color in zip(k_cols, kpi_data, kpi_colors):
    with col:
        st.markdown(
            f"""
            <div style="
                background-color: {color};
                border: 1px solid #45658F;
                border-radius: 12px;
                padding: 16px 10px;
                min-height: 115px;
                text-align: center;
            ">
                <div style="
                    color: #D6E5F5;
                    font-size: 12px;
                    font-weight: 600;
                    margin-bottom: 12px;
                ">{label}</div>
                <div style="
                    color: #FFFFFF;
                    font-size: 21px;
                    font-weight: 700;
                    overflow-wrap: anywhere;
                ">{value}</div>
            </div>
            """,
            unsafe_allow_html=True
        )

st.caption(
    "Note: Shipping lead times are assigned using the project's Ship Mode assumptions. "
    "Distances are straight-line geographic estimates, not road or carrier route distances."
)

# ============================================================
# TABS
# ============================================================
tab_overview, tab_shipping, tab_geo, tab_routes, tab_insights = st.tabs([
    "🏠 Overview",
    "🚚 Shipping Analysis",
    "🗺️ Geographic Analysis",
    "🔀 Route Analysis",
    "💡 Business Insights"
])

# ============================================================
# OVERVIEW
# ============================================================
with tab_overview:
    st.markdown("### 📈 Shipping Performance at a Glance")
    left, middle, right = st.columns([1.05, 1, 1.25])

    with left:
        region_sales = (
            filtered_df.groupby("Region", as_index=False)["Sales"]
            .sum().sort_values("Sales", ascending=True)
        )
        fig = px.bar(
            region_sales, x="Sales", y="Region", orientation="h",
            text="Sales", color="Sales",
            color_continuous_scale=["#2563EB", CYAN]
        )
        fig.update_traces(
            texttemplate="%{text:,.0f}",
            textposition="outside",
            cliponaxis=False
        )
        fig.update_layout(coloraxis_showscale=False, title="Sales by Region")
        style_fig(fig, 350, False)
        fig.update_layout(
            margin=dict(l=25, r=95, t=60, b=35),
            xaxis=dict(range=[0, float(region_sales["Sales"].max()) * 1.25])
        )
        show_chart(fig, "overview_region_sales")

    with middle:
        ship_orders = (
            filtered_df.groupby("Ship Mode", as_index=False)["Order ID"]
            .nunique().rename(columns={"Order ID": "Orders"})
        )
        ship_colors = {
            "Standard Class": BLUE, "Second Class": CYAN,
            "First Class": PURPLE, "Same Day": ORANGE
        }
        fig = px.pie(
            ship_orders, names="Ship Mode", values="Orders",
            hole=.62, color="Ship Mode", color_discrete_map=ship_colors
        )
        fig.update_traces(
            textposition="inside", textinfo="percent",
            marker=dict(line=dict(color=BG, width=3))
        )
        fig.update_layout(title="Orders by Ship Mode", showlegend=True)
        style_fig(fig, 380, True)
        fig.update_layout(
            title=dict(
                text="Orders by Ship Mode",
                x=0.5,
                xanchor="center",
                y=0.98,
                yanchor="top",
                font=dict(color=TEXT, size=16)
            ),
            legend=dict(
                bgcolor="rgba(0,0,0,0)",
                font=dict(color=MUTED, size=10),
                orientation="h",
                yanchor="top",
                y=-0.25,
                xanchor="center",
                x=0.5
            ),
            margin=dict(l=15, r=15, t=75, b=95)
        )
        show_chart(fig, "overview_ship_mode")

    with right:
        if filtered_df["Order Date"].notna().any():
            monthly = (
                filtered_df.dropna(subset=["Order Date"])
                .assign(Month=lambda x: x["Order Date"].dt.to_period("M").dt.to_timestamp())
                .groupby("Month", as_index=False)["Sales"].sum()
            )
            fig = px.line(
                monthly, x="Month", y="Sales", markers=True,
                title="Monthly Sales Trend"
            )
            fig.update_traces(line=dict(color=PURPLE, width=3), marker=dict(size=7, color=CYAN))
            style_fig(fig, 330, False)
            show_chart(fig, "overview_monthly_sales")
        else:
            st.info("Order Date values are not available for a monthly trend.")

    st.divider()
    a, b = st.columns([1.15, 1])
    with a:
        st.markdown("#### 🏭 Factory-wise Order Volume")
        factory_orders = (
            filtered_df.groupby("Factory", as_index=False)["Order ID"]
            .nunique().rename(columns={"Order ID": "Orders"})
            .sort_values("Orders", ascending=False)
        )
        fig = px.bar(
            factory_orders, x="Factory", y="Orders", color="Factory",
            text="Orders", color_discrete_sequence=[CYAN, BLUE, PURPLE, PINK, GOLD]
        )
        fig.update_traces(textposition="outside")
        fig.update_layout(showlegend=False, title="Orders handled by each factory")
        style_fig(fig, 340, False)
        show_chart(fig, "overview_factory_orders")
    with b:
        st.markdown("#### 💡 Quick Highlights")
        region_order = filtered_df.groupby("Region")["Order ID"].nunique().sort_values(ascending=False)
        mode_order = filtered_df.groupby("Ship Mode")["Order ID"].nunique().sort_values(ascending=False)
        factory_order = filtered_df.groupby("Factory")["Order ID"].nunique().sort_values(ascending=False)
        highlights = [
            ("🌎", "Leading region", f"{region_order.index[0]} · {region_order.iloc[0]:,} orders"),
            ("🚚", "Most-used ship mode", f"{mode_order.index[0]} · {mode_order.iloc[0]:,} orders"),
            ("🏭", "Highest-volume factory", f"{factory_order.index[0]} · {factory_order.iloc[0]:,} orders"),
            ("📍", "Average distance", f"{avg_distance:,.1f} km"),
        ]
        for icon, label, value in highlights:
            st.markdown(
                f"""<div style="background:linear-gradient(100deg,#17345F,#10264A);
                border:1px solid {BORDER};border-radius:12px;padding:13px 15px;margin:8px 0;">
                <div style="color:{MUTED};font-size:12px;">{icon} {label}</div>
                <div style="color:white;font-size:17px;font-weight:700;">{value}</div></div>""",
                unsafe_allow_html=True
            )

# ============================================================
# SHIPPING ANALYSIS
# ============================================================
with tab_shipping:
    st.markdown("### 🚚 Shipping Lead Time & Distance Analysis")
    c1, c2 = st.columns(2)

    with c1:
        lead = (
            filtered_df.groupby("Ship Mode", as_index=False)["Shipping Lead Time"]
            .mean().sort_values("Shipping Lead Time", ascending=True)
        )
        fig = px.bar(
            lead, x="Shipping Lead Time", y="Ship Mode", orientation="h",
            color="Ship Mode", text="Shipping Lead Time",
            color_discrete_map={
                "Same Day": GREEN, "First Class": BLUE,
                "Second Class": PURPLE, "Standard Class": PINK
            },
            title="Average Assumed Lead Time by Ship Mode"
        )
        fig.update_traces(texttemplate="%{text:.1f} days", textposition="outside",cliponaxis=False)
        fig.update_layout(showlegend=False)
        style_fig(fig, 350, False)
        fig.update_xaxes(range=[0, 3.5],automargin=True)
        show_chart(fig, "shipping_lead_time")

    with c2:
        distance_mode = (
            filtered_df.groupby("Ship Mode", as_index=False)["Distance (KM)"]
            .mean().sort_values("Distance (KM)", ascending=False)
        )
        fig = px.bar(
            distance_mode, x="Ship Mode", y="Distance (KM)",
            color="Ship Mode", text="Distance (KM)",
            color_discrete_sequence=[CYAN, BLUE, PURPLE, ORANGE],
            title="Average Distance by Ship Mode"
        )
        fig.update_traces(texttemplate="%{text:,.0f} km", textposition="outside")
        fig.update_layout(showlegend=False)
        style_fig(fig, 350, False)
        show_chart(fig, "shipping_distance_mode")

    st.divider()
    c3, c4 = st.columns(2)
    with c3:
        factory_distance = (
            filtered_df.groupby("Factory", as_index=False)["Distance (KM)"]
            .mean().sort_values("Distance (KM)", ascending=False)
        )
        fig = px.bar(
            factory_distance, x="Distance (KM)", y="Factory", orientation="h",
            color="Distance (KM)", text="Distance (KM)",
            color_continuous_scale=["#2563EB", CYAN],
            title="Factory-wise Average Customer Distance"
        )
        fig.update_traces(texttemplate="%{text:,.0f} km", textposition="outside",cliponaxis=False)
        fig.update_layout(coloraxis_showscale=False)
        style_fig(fig, 360, False)
        fig.update_xaxes(range=[0, factory_distance["Distance (KM)"].max() * 1.25],
        automargin=True
        )
        show_chart(fig, "shipping_factory_distance")

    with c4:
        status_df = filtered_df.copy()
        status_df["Shipping Status"] = status_df["Shipping Lead Time"].apply(
            lambda x: "Delayed" if x > 3 else ("Within Acceptable Limit" if x == 3 else "On Time")
        )
        status = (
            status_df.groupby("Shipping Status")["Order ID"].nunique()
            .reindex(["On Time", "Within Acceptable Limit", "Delayed"], fill_value=0)
            .reset_index(name="Orders")
        )
        
    fig = px.pie(
    status, names="Shipping Status", values="Orders", hole=.62,
    color="Shipping Status",
    color_discrete_map={
        "On Time": GREEN, "Within Acceptable Limit": GOLD, "Delayed": PINK
    },
    title="Shipment Status (Based on Project Rules)"
)

    fig.update_traces(textposition="inside", textinfo="label+percent")

    style_fig(fig, 390, True)

    fig.update_layout(
        title=dict(
        text="Shipment Status (Based on Project Rules)",
        x=0.5,
        xanchor="center"
    ),
        legend=dict(
        orientation="h",
        yanchor="top",
        y=-0.22,
        xanchor="center",
        x=0.5
    ),
    margin=dict(l=15, r=15, t=75, b=85)
)

    show_chart(fig, "shipping_status")


    st.caption(
        "Status definitions used in this project: 0–2 days = On Time, 3 days = Within Acceptable Limit, "
        "more than 3 days = Delayed. These are project classifications based on assumed lead times."
    )

# ============================================================
# GEOGRAPHIC ANALYSIS
# ============================================================
with tab_geo:
    st.markdown("### 🗺️ Customer & Factory Geographic Network")
    geo_cols = [
        "City", "State/Province", "Country/Region", "Region",
        "Latitude", "Longitude"
    ]
    if all(col in filtered_df.columns for col in geo_cols):
        map_data = (
            filtered_df.dropna(subset=["Latitude", "Longitude"])
            .groupby(geo_cols, as_index=False)
            .agg(
                Total_Orders=("Order ID", "nunique"),
                Total_Sales=("Sales", "sum"),
                Average_Distance=("Distance (KM)", "mean")
            )
        )
        if not map_data.empty:
            fig = px.scatter_geo(
                map_data, lat="Latitude", lon="Longitude",
                color="Region", size="Total_Orders",
                hover_name="City",
                hover_data={
                    "State/Province": True, "Country/Region": True,
                    "Total_Orders": True, "Total_Sales": ":,.2f",
                    "Average_Distance": ":,.1f", "Latitude": False, "Longitude": False
                },
                scope="north america", projection="natural earth",
                title="Customer Locations by Region", size_max=18,
                color_discrete_sequence=[CYAN, BLUE, PURPLE, PINK, GOLD]
            )
            if {"Factory Latitude", "Factory Longitude"}.issubset(filtered_df.columns):
                factory_map = (
                    filtered_df.dropna(subset=["Factory Latitude", "Factory Longitude"])
                    .groupby("Factory", as_index=False)
                    .agg(
                        Lat=("Factory Latitude", "first"),
                        Lon=("Factory Longitude", "first")
                    )
                )
                fig.add_trace(go.Scattergeo(
                    lat=factory_map["Lat"], lon=factory_map["Lon"],
                    text=factory_map["Factory"], mode="markers+text",
                    textposition="top center", name="Factories",
                    marker=dict(size=13, color=GOLD, symbol="star",
                                line=dict(color="white", width=1))
                ))
            fig.update_geos(
                showland=True, landcolor="#1B3153",
                showocean=True, oceancolor="#091A35",
                showcountries=True, countrycolor="#466184",
                showcoastlines=True, coastlinecolor="#466184",
                bgcolor="rgba(0,0,0,0)"
            )
            style_fig(fig, 570, True)
            show_chart(fig, "geo_customer_map")
        else:
            st.info("No valid customer coordinates are available for the current filters.")
    else:
        st.warning("The dataset does not contain all required customer location columns.")

    st.divider()
    st.markdown("#### 📊 State-wise Order Distribution · Top 15")
    if "State/Province" in filtered_df.columns:
        state_orders = (
            filtered_df.groupby("State/Province", as_index=False)
            .agg(
                Total_Orders=("Order ID", "nunique"),
                Total_Sales=("Sales", "sum")
            )
            .sort_values("Total_Orders", ascending=False)
            .head(15)
        )
        if not state_orders.empty:
            fig = px.treemap(
                state_orders, path=["State/Province"], values="Total_Orders",
                color="Total_Orders",
                color_continuous_scale=["#17345F", "#2563EB", CYAN, PURPLE, PINK],
                hover_data={"Total_Orders": True, "Total_Sales": ":,.2f"}
            )
            fig.update_traces(
                textinfo="label+value",
                marker=dict(line=dict(color=BG, width=3)),
                textfont=dict(color="white", size=13)
            )
            fig.update_layout(coloraxis_showscale=False)
            style_fig(fig, 430, False)
            show_chart(fig, "geo_state_treemap")

# ============================================================
# ROUTE ANALYSIS
# ============================================================
with tab_routes:
    st.markdown("### 🔀 Factory-to-Customer Route Performance")
    route_keys = ["Factory", "City"]
    if "City" not in filtered_df.columns:
        st.warning("City column is not available, so route-level charts cannot be displayed.")
    else:
        route_flow = (
            filtered_df.groupby(route_keys, as_index=False)
            .agg(Total_Orders=("Order ID", "nunique"))
            .sort_values("Total_Orders", ascending=False)
            .head(15)
        )
        if not route_flow.empty:
            nodes = list(route_flow["Factory"].astype(str).unique()) + list(route_flow["City"].astype(str).unique())
            node_indices = {name: i for i, name in enumerate(nodes)}
            fig = go.Figure(data=[go.Sankey(
                arrangement="snap",
                node=dict(
                    pad=18, thickness=18, label=nodes,
                    color=[CYAN] * len(route_flow["Factory"].astype(str).unique())
                          + [BLUE] * len(route_flow["City"].astype(str).unique()),
                    line=dict(color="#8CA9CE", width=.5)
                ),
                link=dict(
                    source=route_flow["Factory"].astype(str).map(node_indices),
                    target=route_flow["City"].astype(str).map(node_indices),
                    value=route_flow["Total_Orders"],
                    color="rgba(59,155,255,.35)"
                )
            )])
            fig.update_layout(title="Top 15 Factory-to-Customer Flows")
            style_fig(fig, 480, False)
            show_chart(fig, "routes_sankey")

        st.divider()
        route_summary = (
            filtered_df.groupby(["Factory", "City"], as_index=False)
            .agg(
                Total_Orders=("Order ID", "nunique"),
                Average_Distance_KM=("Distance (KM)", "mean"),
                Total_Sales=("Sales", "sum")
            )
        )
        if not route_summary.empty:
            top_volume = route_summary.sort_values("Total_Orders", ascending=False).head(20)
            fig = px.scatter(
                top_volume, x="Average_Distance_KM", y="Total_Orders",
                size="Total_Sales", color="Factory", hover_name="City",
                hover_data={"Factory": True, "Total_Orders": True,
                            "Average_Distance_KM": ":.1f", "Total_Sales": ":,.2f"},
                size_max=42, title="Top 20 Routes · Distance vs Order Volume",
                color_discrete_sequence=[CYAN, BLUE, PURPLE, PINK, GOLD]
            )
            style_fig(fig, 430, True)
            show_chart(fig, "routes_bubble")

            st.divider()
            st.markdown("#### 🏆 Distance-Based Route Rankings")
            st.caption(
                "A shorter straight-line distance receives a higher relative score within the currently filtered routes. "
                "This is a distance-only comparison, not a measure of actual delivery or operational efficiency."
            )
            max_dist = route_summary["Average_Distance_KM"].max()
            min_dist = route_summary["Average_Distance_KM"].min()
            if pd.notna(max_dist) and pd.notna(min_dist) and max_dist != min_dist:
                route_summary["Distance_Based_Score"] = (
                    (max_dist - route_summary["Average_Distance_KM"]) / (max_dist - min_dist) * 100
                )
            else:
                route_summary["Distance_Based_Score"] = 100.0

            route_summary["Route"] = (
                route_summary["Factory"].astype(str) + " → " + route_summary["City"].astype(str)
            )
            best10 = route_summary.sort_values(
                ["Distance_Based_Score", "Average_Distance_KM"], ascending=[False, True]
            ).head(10)
            bottom10 = route_summary.sort_values(
                ["Distance_Based_Score", "Average_Distance_KM"], ascending=[True, False]
            ).head(10)

            r1, r2 = st.columns(2)
            with r1:
                st.markdown("**Top 10 · Shortest-distance routes**")
                display_best = best10[["Route", "Total_Orders", "Average_Distance_KM", "Distance_Based_Score"]].copy()
                display_best.columns = ["Route", "Orders", "Avg Distance (KM)", "Distance Score"]
                st.dataframe(
                    display_best.style.format({
                        "Avg Distance (KM)": "{:,.1f}",
                        "Distance Score": "{:.1f}"
                    }),
                    use_container_width=True, hide_index=True
                )
            with r2:
                st.markdown("**Bottom 10 · Longest-distance routes**")
                display_bottom = bottom10[["Route", "Total_Orders", "Average_Distance_KM", "Distance_Based_Score"]].copy()
                display_bottom.columns = ["Route", "Orders", "Avg Distance (KM)", "Distance Score"]
                st.dataframe(
                    display_bottom.style.format({
                        "Avg Distance (KM)": "{:,.1f}",
                        "Distance Score": "{:.1f}"
                    }),
                    use_container_width=True, hide_index=True
                )

            rank_chart = pd.concat([
                best10.assign(Ranking_Group="Top 10 · Shortest"),
                bottom10.assign(Ranking_Group="Bottom 10 · Longest")
            ]).drop_duplicates(subset=["Route"])
            fig = px.bar(
                rank_chart, x="Distance_Based_Score", y="Route",
                color="Ranking_Group", orientation="h",
                color_discrete_map={
                    "Top 10 · Shortest": CYAN,
                    "Bottom 10 · Longest": PINK
                },
                title="Distance-Based Route Score Comparison"
            )
            fig.update_layout(yaxis=dict(autorange="reversed"), xaxis_title="Relative distance score (0–100)")
            style_fig(fig, max(430, 26 * len(rank_chart)), True)
            show_chart(fig, "routes_efficiency_ranking")

# ============================================================
# BUSINESS INSIGHTS
# ============================================================
with tab_insights:
    st.markdown("### 💡 Key Business Insights")
    region_counts = filtered_df.groupby("Region")["Order ID"].nunique().sort_values(ascending=False)
    mode_counts = filtered_df.groupby("Ship Mode")["Order ID"].nunique().sort_values(ascending=False)
    factory_counts = filtered_df.groupby("Factory")["Order ID"].nunique().sort_values(ascending=False)
    route_insights = (
        filtered_df.groupby(["Factory", "City"], as_index=False)
        .agg(Average_Distance=("Distance (KM)", "mean"),
             Total_Orders=("Order ID", "nunique"))
        .sort_values("Average_Distance", ascending=False)
    )

    i1, i2, i3 = st.columns(3)
    with i1:
        st.metric("Highest Order Region", region_counts.index[0], f"{region_counts.iloc[0]:,} orders")
    with i2:
        st.metric("Most Used Ship Mode", mode_counts.index[0], f"{mode_counts.iloc[0]:,} orders")
    with i3:
        st.metric("Highest Volume Factory", factory_counts.index[0], f"{factory_counts.iloc[0]:,} orders")

    st.divider()
    st.markdown("#### 🔍 Findings from the current filtered data")
    findings = [
        f"**Regional demand:** {region_counts.index[0]} has the highest order count with {region_counts.iloc[0]:,} orders.",
        f"**Shipping preference:** {mode_counts.index[0]} is the most frequently used ship mode with {mode_counts.iloc[0]:,} orders.",
        f"**Factory volume:** {factory_counts.index[0]} has the highest order volume with {factory_counts.iloc[0]:,} orders.",
        f"**Average distance:** The average factory-to-customer straight-line distance is {avg_distance:,.1f} km.",
        f"**Assumed lead time:** The average lead time under the project's Ship Mode assumptions is {avg_lead:.2f} days.",
        f"**Delay classification:** {delayed_orders:,} orders ({delay_pct:.2f}%) are above the project's 3-day delay threshold."
    ]
    for item in findings:
        st.markdown(
            f"""<div style="background:#10264A;border:1px solid {BORDER};
            border-radius:11px;padding:12px 15px;margin:8px 0;color:#F4F7FC;">✓ &nbsp; {item}</div>""",
            unsafe_allow_html=True
        )

    st.divider()
    st.markdown("#### 📌 Project Methodology Notes")
    st.markdown(
    f""" <div style="
            background-color: #142F59;
            color: #FFFFFF;
            border: 1px solid #45658F;
            border-radius: 10px;
            padding: 16px 20px;
            font-size: 14px;
            line-height: 1.7;
        ">
            Lead times are assigned by Ship Mode as project assumptions, not observed historical delivery times.
            Distance is calculated as a straight-line geographic estimate (Haversine), not actual road or carrier distance.
            The route score is a relative distance-only score calculated within the selected filters.
        </div>
        """,
        unsafe_allow_html=True
    )
