import streamlit as st

import pandas as pd

st.set_page_config(
    page_title="EcoCampus",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- CSS ----------------
st.markdown("""
<style>
/* Keep Streamlit header so sidebar toggle works */
header[data-testid="stHeader"] {
    background: transparent !important;
    height: 3rem !important;
}

/* Hide only Streamlit decoration line */
[data-testid="stDecoration"] {
    display: none !important;
}

/* Keep sidebar open button visible */
[data-testid="stSidebarCollapsedControl"],
[data-testid="collapsedControl"] {
    display: flex !important;
    visibility: visible !important;
}

/* Main app background */
.stApp {
    background: linear-gradient(135deg, #f2edff 0%, #ded6ff 100%);
    color: black;
}

/* Fix top spacing */
.block-container {
    padding-top: 2.5rem !important;
    padding-left: 2rem !important;
    padding-right: 2rem !important;
}

/* Make all text black */
html, body, div, p, span, label, h1, h2, h3, h4 {
    color: black !important;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #eee7ff 0%, #d9ccff 100%) !important;
    border-right: 1px solid #c5b7f0;
}

section[data-testid="stSidebar"] > div {
    background: linear-gradient(180deg, #eee7ff 0%, #d9ccff 100%) !important;
}

[data-testid="stSidebar"] * {
    color: black !important;
    font-weight: 600;
}
            
/* Main title */
.main-title {
    text-align: center;
    font-size: 42px;
    font-weight: 900;
    color: black !important;
    margin-top: 20px;
    margin-bottom: 30px;
}

/* Section title */
.section-title {
    font-size: 30px;
    font-weight: 800;
    color: black !important;
    margin-bottom: 20px;
}

/* Cards */
.info-card {
    background: white;
    padding: 24px;
    border-radius: 16px;
    border: 1px solid #d0c7ef;
    box-shadow: 0px 6px 20px rgba(70, 50, 120, 0.12);
    margin-bottom: 20px;
    color: black !important;
}

.metric-card {
    background: white;
    padding: 22px;
    border-radius: 16px;
    border: 1px solid #d0c7ef;
    box-shadow: 0px 6px 20px rgba(70, 50, 120, 0.12);
    margin-bottom: 18px;
}

.metric-value {
    font-size: 30px;
    font-weight: 900;
    color: black !important;
}

.metric-label {
    font-size: 16px;
    color: #444444 !important;
}

/* Dataframe */
[data-testid="stDataFrame"] {
    border-radius: 12px;
    overflow: hidden;
}

/* Hide Streamlit footer */
footer {
    visibility: hidden;
}
</style>
""", unsafe_allow_html=True)

# ---------------- LOAD DATA ----------------
df = pd.read_excel("1_Dataset.xlsx")

# ---------------- SIDEBAR ----------------
st.sidebar.markdown("""
<div style='text-align:center; padding-top:20px;'>
    <div style='font-size:50px;'>🌱</div>
    <h2>Eco Campus</h2>
    <p>Smart Sustainability</p>
</div>
""", unsafe_allow_html=True)

page = st.sidebar.radio(
    "",
    ["🏠 Home", "📊 Dataset", "📈 Dashboard", "💡 Insights"]
)

st.sidebar.markdown("<br><br><br><hr>", unsafe_allow_html=True)
st.sidebar.markdown("🌿 EcoCampus © 2026")
st.sidebar.markdown("Sustainability for a Better Tomorrow", unsafe_allow_html=True)

# ---------------- MAIN TITLE ----------------
st.markdown(
    "<div class='main-title'>🌱 Eco Campus – Smart Sustainability Dashboard</div>",
    unsafe_allow_html=True
)

# ---------------- HOME PAGE ----------------
if page == "🏠 Home":
    st.markdown("<div class='section-title'>🏠 Project Overview</div>", unsafe_allow_html=True)

    st.markdown("""
    <div class='info-card'>
    <b>EcoCampus</b> is a sustainability analytics platform for educational institutions.
    It helps monitor electricity usage, water consumption, waste generation, recycling,
    tree plantation, and student participation through a smart dashboard.
    </div>
    """, unsafe_allow_html=True)

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class='info-card'>
        <h3>⚡ Energy Monitoring</h3>
        <p>Track monthly electricity usage across departments.</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class='info-card'>
        <h3>♻️ Waste Analytics</h3>
        <p>Analyze waste generated and recycled by departments.</p>
        </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
        <div class='info-card'>
        <h3>🌳 Green Initiatives</h3>
        <p>Measure tree plantation and student participation.</p>
        </div>
        """, unsafe_allow_html=True)

# ---------------- DATASET PAGE ----------------
elif page == "📊 Dataset":
    st.markdown("<div class='section-title'>📊 Sustainability Dataset</div>", unsafe_allow_html=True)

    st.dataframe(df, use_container_width=True, height=420)

    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown("<div class='section-title'>Dataset Summary</div>", unsafe_allow_html=True)

    st.dataframe(df.describe(), use_container_width=True)

# ---------------- DASHBOARD PAGE ----------------
elif page == "📈 Dashboard":
    st.markdown("<div class='section-title'>📈 Power BI Dashboard Preview</div>", unsafe_allow_html=True)

    col1, col2 = st.columns([4, 1])

    with col1:
        st.image("dashbord.png", use_container_width=True)

    with col2:
        st.markdown(f"""
        <div class='metric-card'>
           <div class='metric-value'>⚡ {round(df["Electricity_kWh"].sum()/1000)}K</div>
            <div class='metric-label'>Total Electricity</div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown(f"""
        <div class='metric-card'>
            <div class='metric-value'>💧 {df["Water_Litres"].sum()//1000}K</div>
            <div class='metric-label'>Total Water</div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown(f"""
        <div class='metric-card'>
            <div class='metric-value'>🌳 {df["Trees_Planted"].sum()}</div>
            <div class='metric-label'>Trees Planted</div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown(f"""
        <div class='metric-card'>
            <div class='metric-value'>👥 {df["Student_Participants"].sum()}</div>
            <div class='metric-label'>Students</div>
        </div>
        """, unsafe_allow_html=True)

# ---------------- INSIGHTS PAGE ----------------
elif page == "💡 Insights":
    st.markdown("<div class='section-title'>💡 Insights & Recommendations</div>", unsafe_allow_html=True)

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("""
        <div class='info-card'>
        <h3>Key Insights</h3>
        <p>1. Electricity usage varies across months.</p>
        <p>2. Water usage shows noticeable monthly changes.</p>
        <p>3. Waste recycling can be improved further.</p>
        <p>4. Student participation supports sustainability activities.</p>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class='info-card'>
        <h3>Recommendations</h3>
        <p>✅ Conduct monthly sustainability awareness campaigns.</p>
        <p>✅ Increase recycling bins across departments.</p>
        <p>✅ Monitor electricity and water usage regularly.</p>
        <p>✅ Encourage tree plantation drives.</p>
        </div>
        """, unsafe_allow_html=True)
