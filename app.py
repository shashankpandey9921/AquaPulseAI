from pathlib import Path
import pandas as pd
import streamlit as st
import streamlit.components.v1 as components
import plotly.express as px
import plotly.graph_objects as go

# ============================================================
# 1. CONFIGURATION
# ============================================================

ROOT = Path(__file__).resolve().parent
DATA_DIR = ROOT / "data" / "processed"
MAP_DIR = ROOT / "reports" / "maps"

st.set_page_config(
    page_title="AquaPulse AI | Water Intelligence",
    page_icon="💧",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ============================================================
# 2. PREMIUM CSS DESIGN
# ============================================================

st.markdown("""
<style>
.stApp {
    background:
        radial-gradient(circle at 5% 5%, rgba(34,211,238,.13), transparent 28%),
        radial-gradient(circle at 95% 8%, rgba(124,58,237,.12), transparent 30%),
        linear-gradient(135deg,#F1F7FF 0%,#EAF2FF 48%,#F7F2FF 100%);
    color: #18324B;
}

.block-container {
    padding-top: 1.7rem;
    padding-bottom: 3rem;
    max-width: 1550px;
}

h1,h2,h3,h4,h5,h6 {
    color: #102A43 !important;
    font-weight: 850 !important;
    opacity: 1 !important;
    text-shadow: none !important;
}

h1 {
    font-size: 2.55rem !important;
    letter-spacing: -1.3px !important;
}

h2 {
    font-size: 1.9rem !important;
    letter-spacing: -.7px !important;
}

h3 {
    font-size: 1.4rem !important;
}

[data-testid="stMarkdownContainer"] h1,
[data-testid="stMarkdownContainer"] h2,
[data-testid="stMarkdownContainer"] h3,
[data-testid="stMarkdownContainer"] h4 {
    color: #102A43 !important;
    font-weight: 850 !important;
    opacity: 1 !important;
}

p, li, label {
    color: #334E68;
}

[data-testid="stSidebar"] {
    background: linear-gradient(
        160deg,
        #06172B 0%,
        #0B2948 48%,
        #123D63 100%
    );
    border-right: 1px solid rgba(255,255,255,.12);
}

[data-testid="stSidebar"] * {
    color: #F0F9FF !important;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #FFFFFF !important;
    font-weight: 850 !important;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label {
    padding: 11px 13px;
    border-radius: 12px;
    margin-bottom: 7px;
    background: rgba(255,255,255,.055);
    border: 1px solid rgba(255,255,255,.05);
    transition: all .25s ease;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
    background: rgba(34,211,238,.18);
    border-color: rgba(34,211,238,.45);
    transform: translateX(4px);
}

.hero {
    position: relative;
    overflow: hidden;
    padding: 38px 40px;
    border-radius: 25px;
    margin-bottom: 28px;
    background: linear-gradient(
        115deg,
        #061B35 0%,
        #075985 48%,
        #4F46E5 100%
    );
    box-shadow: 0 16px 40px rgba(15,45,90,.22);
    animation: heroFade .7s ease;
}

.hero:before {
    content: "";
    position: absolute;
    width: 330px;
    height: 330px;
    right: -90px;
    top: -170px;
    border-radius: 50%;
    background: rgba(255,255,255,.12);
    animation: floatOrb 7s ease-in-out infinite;
}

.hero:after {
    content: "";
    position: absolute;
    width: 180px;
    height: 180px;
    right: 180px;
    bottom: -120px;
    border-radius: 50%;
    background: rgba(34,211,238,.16);
}

.hero-kicker {
    color: #A5F3FC !important;
    font-size: .78rem;
    font-weight: 850;
    letter-spacing: 3px;
    text-transform: uppercase;
}

.hero-title {
    color: #FFFFFF !important;
    font-size: 2.8rem;
    font-weight: 950;
    letter-spacing: -1.5px;
    margin-top: 9px;
    line-height: 1.15;
}

.hero-subtitle {
    color: #E0F2FE !important;
    font-size: 1.05rem;
    margin-top: 12px;
    font-weight: 550;
}

.hero-tag {
    display: inline-block;
    margin-top: 20px;
    padding: 7px 13px;
    border-radius: 30px;
    color: #FFFFFF !important;
    background: rgba(255,255,255,.14);
    border: 1px solid rgba(255,255,255,.2);
    font-size: .78rem;
    font-weight: 700;
}

@keyframes heroFade {
    from { opacity: 0; transform: translateY(12px); }
    to { opacity: 1; transform: translateY(0); }
}

@keyframes floatOrb {
    0%,100% { transform: translateY(0) scale(1); }
    50% { transform: translateY(20px) scale(1.05); }
}

.section-heading {
    color: #102A43 !important;
    font-size: 1.42rem;
    font-weight: 900;
    letter-spacing: -.4px;
    margin-top: 28px;
    margin-bottom: 15px;
}

.section-subtitle {
    color: #627D98 !important;
    font-size: .92rem;
    margin-top: -10px;
    margin-bottom: 18px;
}

[data-testid="stMetric"] {
    background: linear-gradient(145deg,#FFFFFF 0%,#F0F7FF 100%);
    border: 1px solid #D9E9F8;
    border-radius: 19px;
    padding: 21px 20px;
    box-shadow: 0 8px 23px rgba(25,65,110,.075);
    transition: all .28s ease;
    min-height: 125px;
}

[data-testid="stMetric"]:hover {
    transform: translateY(-6px);
    box-shadow: 0 16px 30px rgba(25,65,110,.15);
    border-color: #7DD3FC;
}

[data-testid="stMetricLabel"] {
    color: #486581 !important;
    font-size: .9rem !important;
    font-weight: 800 !important;
}

[data-testid="stMetricValue"] {
    color: #102A43 !important;
    font-size: 2rem !important;
    font-weight: 950 !important;
}

.info-card {
    background: rgba(255,255,255,.94);
    border: 1px solid #DCEAF7;
    border-radius: 19px;
    padding: 22px;
    box-shadow: 0 8px 24px rgba(25,65,110,.065);
    transition: all .25s ease;
    margin-bottom: 15px;
}

.info-card:hover {
    transform: translateY(-4px);
    box-shadow: 0 14px 28px rgba(25,65,110,.12);
}

.info-card h3 {
    color: #102A43 !important;
    font-size: 1.2rem;
    font-weight: 900;
}

.info-card p {
    color: #486581 !important;
    line-height: 1.65;
}

[data-testid="stPlotlyChart"] {
    background: rgba(255,255,255,.80);
    border: 1px solid #DFEAF5;
    border-radius: 17px;
    padding: 8px;
    box-shadow: 0 7px 20px rgba(25,65,110,.045);
}

.stButton > button,
.stDownloadButton > button {
    background: linear-gradient(100deg,#0369A1,#4F46E5);
    color: white !important;
    border: 0;
    border-radius: 11px;
    font-weight: 800;
    padding: 10px 20px;
    transition: all .23s ease;
}

.stButton > button:hover,
.stDownloadButton > button:hover {
    transform: translateY(-3px);
    box-shadow: 0 9px 22px rgba(37,99,235,.25);
}

[data-baseweb="select"] > div,
[data-baseweb="input"] > div {
    border-radius: 11px;
    border-color: #C8DCEE;
}

[data-testid="stTextInput"] input {
    border-radius: 11px;
}

[data-testid="stDataFrame"] {
    border: 1px solid #D7E5F3;
    border-radius: 14px;
    overflow: hidden;
}

[data-testid="stAlert"] {
    border-radius: 13px;
}

hr {
    border-color: #D6E5F3;
    margin-top: 20px;
    margin-bottom: 20px;
}

.footer {
    text-align: center;
    color: #627D98 !important;
    font-size: .84rem;
    padding: 28px 0 10px 0;
}

.footer strong {
    color: #102A43;
}
</style>
""", unsafe_allow_html=True)


# ============================================================
# 3. DATA LOADING
# ============================================================

@st.cache_data
def load_csv(filename):
    path = DATA_DIR / filename

    if not path.exists():
        return pd.DataFrame()

    try:
        return pd.read_csv(path)
    except Exception as error:
        st.error(f"Error loading {filename}: {error}")
        return pd.DataFrame()


predictions_df = load_csv("shortage_risk_predictions.csv")
wards_df = load_csv("geospatial_shortage_analysis.csv")
trends_df = load_csv("monthly_shortage_trends.csv")
risk_df = load_csv("risk_category_summary.csv")
warnings_df = load_csv("early_warning_report.csv")
recommendations_df = load_csv("ward_recommendations.csv")


# ============================================================
# 4. HELPER FUNCTIONS
# ============================================================

def find_column(df, names):
    if df.empty:
        return None

    lookup = {str(c).lower().strip(): c for c in df.columns}

    for name in names:
        if name.lower() in lookup:
            return lookup[name.lower()]

    for col in df.columns:
        for name in names:
            if name.lower() in str(col).lower():
                return col

    return None


def get_numeric(df, names):
    col = find_column(df, names)

    if col is None:
        return None

    return pd.to_numeric(df[col], errors="coerce")


def get_percentage(value):
    if value is None or pd.isna(value):
        return "N/A"

    value = float(value)

    if 0 <= value <= 1:
        value *= 100

    return f"{value:.1f}%"


def average_value(series):
    if series is None:
        return None

    values = pd.to_numeric(series, errors="coerce").dropna()

    if values.empty:
        return None

    return values.mean()


def section(title, subtitle=None):
    st.markdown(
        f'<div class="section-heading">{title}</div>',
        unsafe_allow_html=True
    )

    if subtitle:
        st.markdown(
            f'<div class="section-subtitle">{subtitle}</div>',
            unsafe_allow_html=True
        )


def download_csv(df, filename, label="Download CSV"):
    if not df.empty:
        st.download_button(
            label=label,
            data=df.to_csv(index=False).encode("utf-8"),
            file_name=filename,
            mime="text/csv"
        )


def make_chart(fig, height=400):
    fig.update_layout(
        template="plotly_white",
        height=height,
        font=dict(
            family="Arial",
            color="#334E68",
            size=12
        ),
        title_font=dict(
            size=19,
            color="#102A43"
        ),
        paper_bgcolor="rgba(255,255,255,0)",
        plot_bgcolor="rgba(255,255,255,0)",
        margin=dict(l=20, r=20, t=65, b=30),
        hoverlabel=dict(
            bgcolor="#102A43",
            font_color="white"
        )
    )

    return fig


def hero_page(title, description, icon):
    st.markdown(
        f"""
        <div class="info-card">
            <div style="font-size:2rem;">{icon}</div>
            <h3>{title}</h3>
            <p>{description}</p>
        </div>
        """,
        unsafe_allow_html=True
    )


# ============================================================
# 5. SIDEBAR
# ============================================================

with st.sidebar:

    st.markdown("""
    <div style="text-align:center;padding:18px 0 23px;">
        <div style="font-size:3.3rem;">💧</div>
        <div style="font-size:1.65rem;font-weight:950;color:#FFFFFF;">
            AquaPulse AI
        </div>
        <div style="font-size:.7rem;letter-spacing:3px;color:#67E8F9;">
            WATER INTELLIGENCE
        </div>
        <div style="font-size:.75rem;color:#BAE6FD;margin-top:9px;">
            SMART ANALYTICS PLATFORM
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("---")
    st.markdown("### NAVIGATION")

    page = st.radio(
        "Select Dashboard Page",
        [
            "Overview",
            "Predictions",
            "Ward Intelligence",
            "Shortage Trends",
            "Geographic Map",
            "Early Warnings",
            "AI Recommendations",
            "About Project"
        ],
        label_visibility="collapsed"
    )

    st.markdown("---")
    st.markdown("### SYSTEM STATUS")
    st.success("Dashboard Online")

    st.markdown("""
    <div style="padding:12px;background:rgba(255,255,255,.07);
                border-radius:12px;margin-top:12px;">
        <div style="font-size:.75rem;color:#A5F3FC;">STUDY AREA</div>
        <div style="font-weight:800;color:white;">Bhubaneswar, Odisha</div>
        <br>
        <div style="font-size:.75rem;color:#A5F3FC;">PLATFORM</div>
        <div style="font-weight:800;color:white;">AquaPulse AI</div>
    </div>
    """, unsafe_allow_html=True)


# ============================================================
# 6. MAIN HERO
# ============================================================

st.markdown("""
<div class="hero">
    <div class="hero-kicker">SMART WATER ANALYTICS & PREDICTION</div>
    <div class="hero-title">💧 AquaPulse AI</div>
    <div class="hero-subtitle">
        Intelligent water shortage prediction, ward-level analytics,
        geographic insights and early warning intelligence.
    </div>
    <div class="hero-tag">✦ AI POWERED WATER INTELLIGENCE</div>
</div>
""", unsafe_allow_html=True)


# ============================================================
# PAGE 1 - OVERVIEW
# ============================================================

if page == "Overview":

    st.markdown("## Dashboard Overview")

    st.write(
        "Monitor water shortage indicators, predicted risks "
        "and ward-level performance."
    )

    ward_name_col = find_column(
        wards_df, ["ward", "ward_name", "ward_id"]
    )

    shortage_col = find_column(
        wards_df,
        ["shortage_percentage", "shortage_rate", "shortage_percent"]
    )

    risk_col = find_column(
        wards_df,
        ["risk_level", "risk_category", "risk"]
    )

    ward_count = (
        wards_df[ward_name_col].nunique()
        if ward_name_col and not wards_df.empty
        else len(wards_df)
    )

    prediction_count = len(predictions_df)

    shortage_avg = average_value(
        get_numeric(
            wards_df,
            ["shortage_percentage", "shortage_rate", "shortage_percent"]
        )
    )

    high_risk_count = (
        wards_df[risk_col].astype(str).str.lower().str.contains("high").sum()
        if risk_col and not wards_df.empty
        else 0
    )

    c1, c2, c3, c4 = st.columns(4)

    with c1:
        st.metric("🏘️ Total Wards", ward_count)

    with c2:
        st.metric("🔮 Prediction Records", f"{prediction_count:,}")

    with c3:
        st.metric(
            "💧 Average Shortage",
            get_percentage(shortage_avg)
        )

    with c4:
        st.metric("⚠️ High-Risk Wards", high_risk_count)

    st.markdown("---")

    left, right = st.columns(2)

    with left:

        section(
            "Ward Shortage Analysis",
            "Top wards ranked by shortage percentage."
        )

        if not wards_df.empty and shortage_col and ward_name_col:

            chart_df = wards_df.copy()

            chart_df[shortage_col] = pd.to_numeric(
                chart_df[shortage_col], errors="coerce"
            )

            chart_df = chart_df.dropna(subset=[shortage_col])
            chart_df = chart_df.nlargest(10, shortage_col)

            fig = px.bar(
                chart_df,
                x=shortage_col,
                y=ward_name_col,
                orientation="h",
                color=shortage_col,
                color_continuous_scale=[
                    "#22D3EE", "#2563EB", "#7C3AED"
                ],
                title="Top 10 Shortage Wards",
                labels={
                    shortage_col: "Shortage",
                    ward_name_col: "Ward"
                }
            )

            fig.update_layout(yaxis=dict(autorange="reversed"))
            st.plotly_chart(make_chart(fig, 430), use_container_width=True)

        else:
            st.info("Ward shortage information is unavailable.")

    with right:

        section(
            "Prediction Risk Distribution",
            "Distribution of low, medium and high-risk records."
        )

        pred_risk_col = find_column(
            predictions_df,
            ["risk_level", "risk_category", "risk"]
        )

        if not predictions_df.empty and pred_risk_col:

            counts = (
                predictions_df[pred_risk_col]
                .astype(str)
                .value_counts()
                .reset_index()
            )

            counts.columns = ["Risk Level", "Records"]

            fig = px.pie(
                counts,
                names="Risk Level",
                values="Records",
                hole=.62,
                color="Risk Level",
                color_discrete_map={
                    "Low": "#06B6D4",
                    "Medium": "#F59E0B",
                    "High": "#EF4444"
                },
                title="Risk Category Distribution"
            )

            fig.update_traces(
                textposition="inside",
                textinfo="percent+label",
                marker=dict(line=dict(color="white", width=3))
            )

            st.plotly_chart(make_chart(fig, 430), use_container_width=True)

        else:
            st.info("Prediction risk categories are unavailable.")

    section("Top 5 High-Shortage Wards")

    if not wards_df.empty and shortage_col:

        top_df = wards_df.copy()

        top_df[shortage_col] = pd.to_numeric(
            top_df[shortage_col], errors="coerce"
        )

        st.dataframe(
            top_df.nlargest(5, shortage_col),
            use_container_width=True,
            hide_index=True
        )

    else:
        st.info("Ward data is unavailable.")


# ============================================================
# PAGE 2 - PREDICTIONS
# ============================================================

elif page == "Predictions":

    st.markdown("## AI Prediction Centre")

    hero_page(
        "Shortage Prediction Explorer",
        "Explore prediction records, risk categories and shortage probabilities.",
        "🔮"
    )

    if predictions_df.empty:

        st.warning("Prediction dataset not found.")

    else:

        filtered = predictions_df.copy()

        risk_col = find_column(
            filtered, ["risk_level", "risk_category", "risk"]
        )

        probability_col = find_column(
            filtered,
            ["shortage_probability", "probability", "risk_probability"]
        )

        date_col = find_column(
            filtered, ["date", "prediction_date", "timestamp"]
        )

        col1, col2 = st.columns(2)

        with col1:

            if risk_col:

                options = ["All"] + sorted(
                    filtered[risk_col].dropna().astype(str).unique()
                )

                selected_risk = st.selectbox(
                    "🎯 Filter Risk Category",
                    options
                )

                if selected_risk != "All":
                    filtered = filtered[
                        filtered[risk_col].astype(str) == selected_risk
                    ]

        with col2:

            if probability_col:

                values = pd.to_numeric(
                    filtered[probability_col], errors="coerce"
                ).dropna()

                if not values.empty:

                    low = float(values.min())
                    high = float(values.max())

                    if high > low:

                        threshold = st.slider(
                            "📊 Minimum Probability",
                            min_value=low,
                            max_value=high,
                            value=low
                        )

                        filtered = filtered[
                            pd.to_numeric(
                                filtered[probability_col],
                                errors="coerce"
                            ) >= threshold
                        ]

        if date_col:

            filtered[date_col] = pd.to_datetime(
                filtered[date_col], errors="coerce"
            )

            valid_dates = filtered[date_col].dropna()

            if not valid_dates.empty:

                date_range = st.date_input(
                    "📅 Prediction Date Range",
                    value=(
                        valid_dates.min().date(),
                        valid_dates.max().date()
                    )
                )

                if isinstance(date_range, tuple) and len(date_range) == 2:

                    start, end = date_range

                    filtered = filtered[
                        filtered[date_col].dt.date.between(start, end)
                    ]

        st.markdown("---")

        a, b, c = st.columns(3)

        a.metric("Filtered Records", f"{len(filtered):,}")

        if probability_col and not filtered.empty:

            avg = pd.to_numeric(
                filtered[probability_col], errors="coerce"
            ).mean()

            if avg > 1:
                avg /= 100

            b.metric("Average Probability", get_percentage(avg))

        if risk_col and not filtered.empty:

            high_count = (
                filtered[risk_col].astype(str)
                .str.lower().str.contains("high").sum()
            )

            c.metric("High Risk Records", high_count)

        section("Prediction Results")

        st.dataframe(
            filtered,
            use_container_width=True,
            hide_index=True
        )

        download_csv(
            filtered,
            "aquapulse_filtered_predictions.csv",
            "⬇ Download Prediction Results"
        )

        if probability_col and date_col and not filtered.empty:

            chart_df = filtered.copy()

            chart_df[probability_col] = pd.to_numeric(
                chart_df[probability_col], errors="coerce"
            )

            fig = px.scatter(
                chart_df,
                x=date_col,
                y=probability_col,
                color=risk_col if risk_col else None,
                hover_data=chart_df.columns.tolist(),
                title="Prediction Probability Timeline",
                color_discrete_map={
                    "Low": "#06B6D4",
                    "Medium": "#F59E0B",
                    "High": "#EF4444"
                }
            )

            st.plotly_chart(make_chart(fig, 440), use_container_width=True)


# ============================================================
# PAGE 3 - WARD INTELLIGENCE
# ============================================================

elif page == "Ward Intelligence":

    st.markdown("## Ward Intelligence Centre")

    hero_page(
        "Ward-Level Analytics",
        "Explore ward-level shortage indicators and compare risk patterns.",
        "🏘️"
    )

    if wards_df.empty:

        st.warning("Ward dataset not found.")

    else:

        filtered = wards_df.copy()

        ward_col = find_column(
            filtered, ["ward", "ward_name", "ward_id"]
        )

        shortage_col = find_column(
            filtered,
            ["shortage_percentage", "shortage_rate", "shortage_percent"]
        )

        risk_col = find_column(
            filtered, ["risk_level", "risk_category", "risk"]
        )

        col1, col2 = st.columns(2)

        with col1:

            if ward_col:

                search = st.text_input(
                    "🔍 Search Ward",
                    placeholder="Type a ward name..."
                )

                if search:

                    filtered = filtered[
                        filtered[ward_col].astype(str).str.contains(
                            search,
                            case=False,
                            na=False
                        )
                    ]

        with col2:

            if risk_col:

                options = ["All"] + sorted(
                    filtered[risk_col].dropna().astype(str).unique()
                )

                selected = st.selectbox(
                    "Filter Ward Risk",
                    options
                )

                if selected != "All":

                    filtered = filtered[
                        filtered[risk_col].astype(str) == selected
                    ]

        a, b = st.columns(2)

        a.metric("Wards Displayed", len(filtered))

        if shortage_col:

            avg = average_value(
                pd.to_numeric(
                    filtered[shortage_col], errors="coerce"
                )
            )

            b.metric("Average Shortage", get_percentage(avg))

        section("Ward Shortage Comparison")

        if shortage_col and ward_col:

            chart_df = filtered.copy()

            chart_df[shortage_col] = pd.to_numeric(
                chart_df[shortage_col], errors="coerce"
            )

            chart_df = chart_df.dropna(subset=[shortage_col])

            fig = px.bar(
                chart_df,
                x=ward_col,
                y=shortage_col,
                color=shortage_col,
                color_continuous_scale=[
                    "#22D3EE", "#2563EB", "#7C3AED"
                ],
                title="Ward-wise Shortage Comparison"
            )

            st.plotly_chart(make_chart(fig, 460), use_container_width=True)

        section("Detailed Ward Records")

        st.dataframe(
            filtered,
            use_container_width=True,
            hide_index=True
        )

        download_csv(
            filtered,
            "aquapulse_ward_intelligence.csv",
            "⬇ Download Ward Data"
        )


# ============================================================
# PAGE 4 - SHORTAGE TRENDS
# ============================================================

elif page == "Shortage Trends":

    st.markdown("## Shortage Trend Intelligence")

    hero_page(
        "Historical Trend Analysis",
        "Explore monthly patterns and changes in shortage indicators.",
        "📈"
    )

    if trends_df.empty:

        st.warning("Monthly trends dataset not found.")

    else:

        date_col = find_column(
            trends_df,
            ["month", "date", "year_month", "period", "record_date"]
        )

        shortage_col = find_column(
            trends_df,
            [
                "shortage_percentage",
                "shortage_rate",
                "shortage_percent",
                "shortage_probability",
                "shortage"
            ]
        )

        chart_df = trends_df.copy()

        if date_col and shortage_col:

            chart_df[date_col] = pd.to_datetime(
                chart_df[date_col], errors="coerce"
            )

            chart_df[shortage_col] = pd.to_numeric(
                chart_df[shortage_col], errors="coerce"
            )

            chart_df = chart_df.dropna(
                subset=[date_col, shortage_col]
            ).sort_values(date_col)

            if not chart_df.empty:

                average = chart_df[shortage_col].mean()
                highest = chart_df[shortage_col].max()
                lowest = chart_df[shortage_col].min()

                a, b, c = st.columns(3)

                a.metric("Average Trend Value", get_percentage(average))
                b.metric("Highest Value", get_percentage(highest))
                c.metric("Lowest Value", get_percentage(lowest))

                section("Monthly Shortage Pattern")

                fig = px.area(
                    chart_df,
                    x=date_col,
                    y=shortage_col,
                    title="Monthly Water Shortage Trend",
                    color_discrete_sequence=["#2563EB"]
                )

                fig.update_traces(
                    line=dict(width=3),
                    fillcolor="rgba(37,99,235,.17)"
                )

                st.plotly_chart(make_chart(fig, 470), use_container_width=True)

                section("Trend Data")

                st.dataframe(
                    chart_df,
                    use_container_width=True,
                    hide_index=True
                )

            else:

                st.info("No valid date and shortage values were found.")

        else:

            st.info(
                "The date or shortage column could not be identified."
            )

            st.dataframe(
                trends_df,
                use_container_width=True,
                hide_index=True
            )

        download_csv(
            trends_df,
            "aquapulse_monthly_trends.csv",
            "⬇ Download Trend Data"
        )


# ============================================================
# PAGE 5 - GEOGRAPHIC MAP
# ============================================================

elif page == "Geographic Map":

    st.markdown("## Geographic Intelligence")

    hero_page(
        "Interactive Ward Map",
        "Explore the geographic distribution of ward-level risk indicators.",
        "🗺️"
    )

    map_path = MAP_DIR / "interactive_water_shortage_map.html"

    if not map_path.exists():

        st.warning(
            "The interactive map file could not be found."
        )

        available_maps = list(MAP_DIR.glob("*.html")) if MAP_DIR.exists() else []

        if available_maps:

            st.info("Available map files:")

            for file in available_maps:
                st.write(f"• {file.name}")

            selected_map = st.selectbox(
                "Select an available map",
                available_maps,
                format_func=lambda x: x.name
            )

            map_path = selected_map

        else:

            st.error(
                "No HTML maps were found in the reports/maps folder."
            )

    if map_path.exists():

        st.success("Interactive map loaded successfully.")

        components.html(
            map_path.read_text(encoding="utf-8"),
            height=680,
            scrolling=True
        )

    if not wards_df.empty:

        section("Ward Geographic Records")

        geo_columns = [
            col for col in [
                "ward",
                "latitude",
                "longitude",
                "coordinate_type",
                "shortage_percentage",
                "risk_level"
            ]
            if col in wards_df.columns
        ]

        if geo_columns:

            st.dataframe(
                wards_df[geo_columns],
                use_container_width=True,
                hide_index=True
            )


# ============================================================
# PAGE 6 - EARLY WARNINGS
# ============================================================

elif page == "Early Warnings":

    st.markdown("## Early Warning Intelligence")

    hero_page(
        "Water Shortage Alert Centre",
        "Review generated warning records and identify elevated risk categories.",
        "🚨"
    )

    if warnings_df.empty:

        st.warning("Early warning report not found.")

    else:

        warning_col = find_column(
            warnings_df,
            [
                "warning_level",
                "alert_level",
                "status",
                "risk_level",
                "risk_category"
            ]
        )

        if warning_col:

            counts = (
                warnings_df[warning_col]
                .astype(str)
                .value_counts()
                .reset_index()
            )

            counts.columns = ["Warning Level", "Records"]

            section("Warning Category Distribution")

            fig = px.bar(
                counts,
                x="Warning Level",
                y="Records",
                color="Warning Level",
                text="Records",
                color_discrete_map={
                    "Normal": "#06B6D4",
                    "Warning": "#F59E0B",
                    "Urgent": "#EF4444",
                    "Low": "#06B6D4",
                    "Medium": "#F59E0B",
                    "High": "#EF4444"
                },
                title="Early Warning Distribution"
            )

            fig.update_traces(textposition="outside")

            st.plotly_chart(make_chart(fig, 410), use_container_width=True)

            st.markdown("---")

            for _, row in counts.iterrows():

                level = str(row["Warning Level"])
                count = int(row["Records"])

                if "urgent" in level.lower() or "high" in level.lower():

                    st.error(f"🔴 {level}: {count:,} records")

                elif "warning" in level.lower() or "medium" in level.lower():

                    st.warning(f"🟠 {level}: {count:,} records")

                else:

                    st.success(f"🟢 {level}: {count:,} records")

        section("Detailed Early Warning Records")

        st.dataframe(
            warnings_df,
            use_container_width=True,
            hide_index=True
        )

        download_csv(
            warnings_df,
            "aquapulse_early_warning_report.csv",
            "⬇ Download Warning Report"
        )


# ============================================================
# PAGE 7 - AI RECOMMENDATIONS
# ============================================================

elif page == "AI Recommendations":

    st.markdown("## AI Recommendation Centre")

    hero_page(
        "Intelligent Ward Recommendations",
        "Explore ward priorities, shortage indicators and suggested actions.",
        "🤖"
    )

    if recommendations_df.empty:

        st.warning(
            "Recommendation dataset not found. "
            "Please run recommendation_engine.py first."
        )

    else:

        df = recommendations_df.copy()

        priority_col = find_column(
            df, ["priority"]
        )

        ward_col = find_column(
            df, ["ward", "ward_name", "ward_id"]
        )

        shortage_col = find_column(
            df, ["shortage_percentage", "shortage_rate"]
        )

        supply_col = find_column(
            df, ["average_supply_hours", "supply_hours"]
        )

        gap_col = find_column(
            df, ["demand_supply_gap_percentage", "demand_supply_gap"]
        )

        reason_col = find_column(
            df, ["reason"]
        )

        action_col = find_column(
            df, ["recommendations", "recommendation", "actions"]
        )

        if not all([priority_col, ward_col, shortage_col]):

            st.error(
                "Required columns are missing from ward_recommendations.csv."
            )

            st.write("Available columns:", df.columns.tolist())

        else:

            # ------------------------------------------------
            # FILTERS
            # ------------------------------------------------

            col1, col2 = st.columns(2)

            with col1:

                priorities = ["All"] + sorted(
                    df[priority_col].dropna().astype(str).unique().tolist()
                )

                selected_priority = st.selectbox(
                    "🎯 Filter by Priority",
                    priorities
                )

            with col2:

                search = st.text_input(
                    "🔍 Search Ward",
                    placeholder="Enter ward name..."
                )

            if selected_priority != "All":

                df = df[
                    df[priority_col].astype(str) == selected_priority
                ]

            if search:

                df = df[
                    df[ward_col].astype(str).str.contains(
                        search,
                        case=False,
                        na=False
                    )
                ]

            # ------------------------------------------------
            # PRIORITY METRICS
            # ------------------------------------------------

            all_priorities = recommendations_df[priority_col].astype(str)

            urgent = (all_priorities.str.upper() == "URGENT").sum()
            high = (all_priorities.str.upper() == "HIGH").sum()
            normal = (all_priorities.str.upper() == "NORMAL").sum()

            st.markdown("---")

            a, b, c = st.columns(3)

            a.metric("🔴 Urgent Wards", urgent)
            b.metric("🟠 High Priority Wards", high)
            c.metric("🟢 Normal Wards", normal)

            # ------------------------------------------------
            # PRIORITY CHART
            # ------------------------------------------------

            section(
                "Ward Priority Distribution",
                "Number of wards in each recommendation category."
            )

            priority_counts = (
                recommendations_df[priority_col]
                .astype(str)
                .str.upper()
                .value_counts()
                .reindex(["URGENT", "HIGH", "NORMAL"], fill_value=0)
                .rename_axis("Priority")
                .reset_index(name="Wards")
            )

            fig = px.bar(
                priority_counts,
                x="Priority",
                y="Wards",
                color="Priority",
                text="Wards",
                color_discrete_map={
                    "URGENT": "#EF4444",
                    "HIGH": "#F59E0B",
                    "NORMAL": "#06B6D4"
                },
                title="Ward Recommendation Priority"
            )

            fig.update_traces(textposition="outside")

            st.plotly_chart(
                make_chart(fig, 380),
                use_container_width=True
            )

            # ------------------------------------------------
            # SHORTAGE COMPARISON
            # ------------------------------------------------

            section(
                "Shortage Percentage by Ward",
                "Compare shortage levels across the recommendation records."
            )

            chart_df = recommendations_df.copy()

            chart_df[shortage_col] = pd.to_numeric(
                chart_df[shortage_col],
                errors="coerce"
            )

            chart_df = chart_df.dropna(subset=[shortage_col])

            if not chart_df.empty:

                fig = px.bar(
                    chart_df.sort_values(
                        shortage_col,
                        ascending=False
                    ),
                    x=ward_col,
                    y=shortage_col,
                    color=priority_col,
                    text=shortage_col,
                    color_discrete_map={
                        "URGENT": "#EF4444",
                        "HIGH": "#F59E0B",
                        "NORMAL": "#06B6D4"
                    },
                    title="Ward-wise Shortage Comparison"
                )

                fig.update_traces(
                    texttemplate="%{text:.1f}%",
                    textposition="outside"
                )

                st.plotly_chart(
                    make_chart(fig, 450),
                    use_container_width=True
                )

            # ------------------------------------------------
            # INDIVIDUAL WARD RECOMMENDATIONS
            # ------------------------------------------------

            section(
                "Ward-Specific Recommendations",
                "Suggested actions based on shortage indicators."
            )

            if df.empty:

                st.info("No wards match your selected filters.")

            else:

                for _, row in df.iterrows():

                    priority = str(row[priority_col]).upper()
                    ward = str(row[ward_col])

                    if priority == "URGENT":

                        st.error(f"🔴 {ward} — URGENT PRIORITY")

                    elif priority == "HIGH":

                        st.warning(f"🟠 {ward} — HIGH PRIORITY")

                    else:

                        st.success(f"🟢 {ward} — NORMAL PRIORITY")

                    metric_columns = st.columns(3)

                    shortage_value = pd.to_numeric(
                        row[shortage_col],
                        errors="coerce"
                    )

                    metric_columns[0].metric(
                        "Shortage",
                        get_percentage(shortage_value)
                    )

                    if supply_col:

                        supply_value = pd.to_numeric(
                            row[supply_col],
                            errors="coerce"
                        )

                        metric_columns[1].metric(
                            "Supply Hours",
                            f"{supply_value:.2f}"
                            if pd.notna(supply_value)
                            else "N/A"
                        )

                    else:

                        metric_columns[1].metric(
                            "Supply Hours",
                            "N/A"
                        )

                    if gap_col:

                        gap_value = pd.to_numeric(
                            row[gap_col],
                            errors="coerce"
                        )

                        metric_columns[2].metric(
                            "Demand-Supply Gap",
                            get_percentage(gap_value)
                        )

                    else:

                        metric_columns[2].metric(
                            "Demand-Supply Gap",
                            "N/A"
                        )

                    if reason_col:

                        st.write("**Reason:**", row[reason_col])

                    if action_col:

                        st.write("**Recommended Actions:**")

                        actions = str(row[action_col]).split(" | ")

                        for action in actions:

                            if action.strip():
                                st.markdown(f"- {action.strip()}")

                    st.markdown("---")

            # ------------------------------------------------
            # RECOMMENDATION TABLE
            # ------------------------------------------------

            section("Recommendation Records")

            st.dataframe(
                df,
                use_container_width=True,
                hide_index=True
            )

            download_csv(
                df,
                "aquapulse_ward_recommendations.csv",
                "⬇ Download Recommendations"
            )


# ============================================================
# PAGE 8 - ABOUT PROJECT
# ============================================================

elif page == "About Project":

    st.markdown("## About AquaPulse AI")

    st.markdown("""
    <div class="info-card">
        <div style="font-size:2.5rem;">💧</div>
        <h3>AquaPulse AI — Water Intelligence Platform</h3>
        <p>
        AquaPulse AI is an academic AI and data science project
        focused on water shortage prediction, ward-level intelligence,
        geographic analysis and early warning generation.
        </p>
    </div>
    """, unsafe_allow_html=True)

    section("Project Information")

    col1, col2 = st.columns(2)

    with col1:

        st.markdown("""
        <div class="info-card">
            <h3>📍 Study Area</h3>
            <p><b>Bhubaneswar, Odisha, India</b></p>
            <p>40 simulated wards</p>
            <p>20,000 generated records</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:

        st.markdown("""
        <div class="info-card">
            <h3>🎯 Project Objectives</h3>
            <p>Water shortage prediction</p>
            <p>Ward-level risk analysis</p>
            <p>Geographic visualization</p>
            <p>Early warning intelligence</p>
            <p>Ward-level action recommendations</p>
        </div>
        """, unsafe_allow_html=True)

    section("Technology Stack")

    technologies = [
        ("🐍", "Python"),
        ("📊", "Pandas"),
        ("🔢", "NumPy"),
        ("🤖", "Machine Learning"),
        ("🚀", "XGBoost"),
        ("🧠", "Deep Learning"),
        ("🌐", "FastAPI"),
        ("💻", "Streamlit"),
        ("🗺️", "Folium"),
        ("📈", "Plotly"),
        ("🧪", "Scikit-learn"),
        ("🗄️", "SQL")
    ]

    cols = st.columns(4)

    for index, (emoji, tech) in enumerate(technologies):

        with cols[index % 4]:

            st.markdown(
                f"""
                <div class="info-card" style="text-align:center;">
                    <div style="font-size:2rem;">{emoji}</div>
                    <div style="font-size:1rem;font-weight:850;
                                color:#102A43;">{tech}</div>
                </div>
                """,
                unsafe_allow_html=True
            )

    section("Project Modules")

    modules = [
        "Data collection and generation",
        "Data cleaning and preprocessing",
        "Exploratory data analysis",
        "Feature engineering",
        "Machine learning model development",
        "Deep learning experiments",
        "Shortage risk classification",
        "Ward-wise shortage intelligence",
        "Geospatial analysis",
        "FastAPI backend development",
        "Interactive Streamlit dashboard",
        "Early warning analysis",
        "Ward recommendation engine"
    ]

    left, right = st.columns(2)

    for index, module in enumerate(modules):

        with (left if index % 2 == 0 else right):

            st.markdown(
                f"""
                <div class="info-card" style="padding:13px 17px;">
                    <span style="color:#0891B2;font-weight:900;">✓</span>
                    <span style="color:#18324B;font-weight:700;">
                        {module}
                    </span>
                </div>
                """,
                unsafe_allow_html=True
            )

    # Synthetic data disclosure is intentionally kept ONLY here.
    section("Dataset and Methodology Disclaimer")

    st.warning("""
    This academic project currently uses synthetic educational data
    generated for development and demonstration. The records do not
    represent actual municipal water supply measurements or real sensor
    readings. Ward coordinates are simulated and are not official
    municipal ward boundaries or verified geographic centroids.
    Model performance represents experimental results on this dataset
    and should not be interpreted as verified real-world forecasting
    performance.
    """)

    section("Project Architecture")

    st.markdown("""
    <div class="info-card">
        <div style="text-align:center;font-weight:850;color:#102A43;">
            DATA GENERATION & COLLECTION
        </div>
        <div style="text-align:center;color:#0891B2;font-size:1.5rem;">↓</div>
        <div style="text-align:center;font-weight:850;color:#102A43;">
            DATA CLEANING & FEATURE ENGINEERING
        </div>
        <div style="text-align:center;color:#0891B2;font-size:1.5rem;">↓</div>
        <div style="text-align:center;font-weight:850;color:#102A43;">
            MACHINE LEARNING & DEEP LEARNING
        </div>
        <div style="text-align:center;color:#0891B2;font-size:1.5rem;">↓</div>
        <div style="text-align:center;font-weight:850;color:#102A43;">
            SHORTAGE RISK & EARLY WARNING
        </div>
        <div style="text-align:center;color:#0891B2;font-size:1.5rem;">↓</div>
        <div style="text-align:center;font-weight:850;color:#102A43;">
            WARD RECOMMENDATION ENGINE
        </div>
        <div style="text-align:center;color:#0891B2;font-size:1.5rem;">↓</div>
        <div style="text-align:center;font-weight:850;color:#102A43;">
            FASTAPI BACKEND
        </div>
        <div style="text-align:center;color:#0891B2;font-size:1.5rem;">↓</div>
        <div style="text-align:center;font-weight:900;color:#4F46E5;">
            AQUAPULSE AI DASHBOARD
        </div>
    </div>
    """, unsafe_allow_html=True)


# ============================================================
# 9. FOOTER
# ============================================================

st.markdown("""
<div class="footer">
    <strong>💧 AquaPulse AI</strong><br>
    Water Intelligence & Analytics Platform<br>
    Bhubaneswar Study Area
</div>
""", unsafe_allow_html=True)