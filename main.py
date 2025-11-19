# streamlit_dashboard.py (Full Black-Themed Animated Dashboard)
# Ultra-polished UI • Animations • Hover Effects • Plotly Interactivity
# ---------------------------------------------------------------

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

st.set_page_config(page_title="Transactions Dashboard", layout="wide", initial_sidebar_state="expanded")

# ---------------------------------------------------------------
# DATASET
# ---------------------------------------------------------------
DATA = [
    ("TX001","Rajesh","2024-04-01","Electronics",4500,"10%","Satisfied"),
    ("TX002","Priya","2024-04-02","Clothing",3200,"5%","Good"),
    ("TX003","Manoj","2024-04-03","Home Appliances",10000,"15%","Neutral"),
    ("TX004","Shalini","2024-04-04","Groceries",1500,"8%","Satisfied"),
    ("TX005","Deepika","2024-04-05","Electronics",2200,"12%","Excellent"),
    ("TX006","Karthik","2024-04-06","Fashion",2800,"10%","Very Good"),
    ("TX007","Meera","2024-04-07","Groceries",1400,"5%","Satisfied"),
    ("TX008","Arjun","2024-04-08","Electronics",3900,"20%","Good"),
    ("TX009","Rajesh","2024-04-09","Furniture",7000,"25%","Excellent"),
    ("TX010","Priya","2024-04-10","Clothing",1500,"10%","Neutral"),
    ("TX011","Anand","2024-04-11","Home Appliances",8000,"15%","Satisfied"),
    ("TX012","Karthik","2024-04-12","Electronics",6000,"18%","Very Good"),
    ("TX013","Shalini","2024-04-13","Fashion",2500,"5%","Good"),
    ("TX014","Deepika","2024-04-14","Home Appliances",8500,"10%","Excellent"),
    ("TX015","Manoj","2024-04-15","Clothing",2000,"12%","Neutral"),
]

df = pd.DataFrame(DATA, columns=["TransactionID","Customer","PurchaseDate","ProductCategory","SalesAmount","Discount","Feedback"])
df['PurchaseDate'] = pd.to_datetime(df['PurchaseDate'])
df['DiscountPct'] = df['Discount'].replace('%','',regex=True).astype(float)

# ---------------------------------------------------------------
# BLACK THEME CSS
# ---------------------------------------------------------------
def black_css():
    return """
    <style>
        .stApp { background: #000000; color: #e5e5e5; }

        .title-anim {
            font-size: 50px; font-weight: 900; text-align: center;
            background: linear-gradient(90deg, #9333ea, #ec4899, #22d3ee);
            -webkit-background-clip: text; color: transparent;
        }
        @keyframes glowMove { 0%{letter-spacing:0px;} 100%{letter-spacing:4px;} }

        .section-title {
            font-size: 26px; font-weight: 700; margin-top: 20px;
            background: linear-gradient(90deg, #ec4899, #a855f7);
            -webkit-background-clip: text; color: transparent;
            animation: fadeIn 1.5s ease forwards;
        }
        @keyframes fadeIn { from {opacity:0; transform:translateY(10px);} to {opacity:1; transform:translateY(0);} }

        .metric-card{
            padding:16px; border-radius:14px; background:#111;
            border:1px solid #222; transition:0.35s;
        }
        .metric-card:hover{
            transform:translateY(-6px); box-shadow:0 0 25px #9333ea55;
        }

        .muted{opacity:0.65; font-size:13px;}
    </style>
    """

st.markdown(black_css(), unsafe_allow_html=True)

# ---------------------------------------------------------------
# TITLE
# ---------------------------------------------------------------
st.markdown("<div class='title-anim'>TRANSACTIONS ANALYTICS DASHBOARD</div>", unsafe_allow_html=True)
st.markdown("<p class='muted' style='text-align:center'>Fully interactive • Tooltip-rich insights</p>", unsafe_allow_html=True)
st.write("---")

# ---------------------------------------------------------------
# SIDEBAR FILTERS
# ---------------------------------------------------------------
st.sidebar.header("Filters")
min_d = st.sidebar.date_input("From", value=df['PurchaseDate'].min())
max_d = st.sidebar.date_input("To", value=df['PurchaseDate'].max())
cats = st.sidebar.multiselect("Categories", df['ProductCategory'].unique(), df['ProductCategory'].unique())
show_table = st.sidebar.checkbox("Show Table")

mask = (df['PurchaseDate'].dt.date >= min_d) & (df['PurchaseDate'].dt.date <= max_d) & (df['ProductCategory'].isin(cats))
filtered = df[mask].copy()

# ---------------------------------------------------------------
# TOP METRICS
# ---------------------------------------------------------------
col1, col2, col3, col4 = st.columns(4)

col1.markdown(f"<div class='metric-card'><h2>{len(filtered)}</h2><div class='muted'>Transactions</div></div>", unsafe_allow_html=True)
col2.markdown(f"<div class='metric-card'><h2>₹{filtered['SalesAmount'].sum():,}</h2><div class='muted'>Total Sales</div></div>", unsafe_allow_html=True)
col3.markdown(f"<div class='metric-card'><h2>{filtered['DiscountPct'].mean():.1f}%</h2><div class='muted'>Avg Discount</div></div>", unsafe_allow_html=True)
col4.markdown(f"<div class='metric-card'><h2>{filtered['Customer'].nunique()}</h2><div class='muted'>Unique Customers</div></div>", unsafe_allow_html=True)

st.write(" ")

# ---------------------------------------------------------------
# Q1 — MAIN SECTION (REARRANGED)
# ---------------------------------------------------------------
st.markdown("<div class='section-title'>Q1. Transaction Count by Category</div>", unsafe_allow_html=True)

counts = filtered['ProductCategory'].value_counts()
fig_q1 = px.bar(counts, x=counts.index, y=counts.values, text=counts.values,
                labels={'x':'Category','y':'Count'})
fig_q1.update_traces(textposition="outside")
fig_q1.update_layout(template="plotly_dark", height=430, transition_duration=700)
st.plotly_chart(fig_q1, use_container_width=True)

# BELOW Q1 → TWO VISUALS GRID
colA, colB = st.columns(2)

with colA:
    st.markdown("<div class='section-title'>Feedback Distribution</div>", unsafe_allow_html=True)
    fb = filtered['Feedback'].value_counts()
    fig_fb = px.pie(values=fb.values, names=fb.index, hole=0.35)
    fig_fb.update_layout(template="plotly_dark", height=330)
    st.plotly_chart(fig_fb, use_container_width=True)

with colB:
    st.markdown("<div class='section-title'>Sales vs Discount</div>", unsafe_allow_html=True)
    fig_sc = px.scatter(filtered, x='DiscountPct', y='SalesAmount',
                        color='ProductCategory',
                        hover_data=['TransactionID','Customer'])
    fig_sc.update_layout(template="plotly_dark", height=330)
    st.plotly_chart(fig_sc, use_container_width=True)

# ---------------------------------------------------------------
# Q2 — HISTOGRAM SECTION (UNCHANGED)
# ---------------------------------------------------------------
st.write("---")
st.markdown("<div class='section-title'>Q2. Sales Amount Distribution (Histogram)</div>", unsafe_allow_html=True)

min_sales, max_sales = filtered['SalesAmount'].min(), filtered['SalesAmount'].max()
st.markdown(
    f"<p class='muted'>Range of Sales Amount: <b>₹{min_sales}</b> to <b>₹{max_sales}</b></p>",
    unsafe_allow_html=True
)

fig_hist = px.histogram(filtered, x="SalesAmount", nbins=8, opacity=0.85)
fig_hist.update_layout(template="plotly_dark", height=350, bargap=0.1)
st.plotly_chart(fig_hist, use_container_width=True)

# ---------------------------------------------------------------
# ADVANCED ANALYTICS
# ---------------------------------------------------------------
st.write("---")
st.markdown("<div class='section-title'>Advanced Trend Analysis</div>", unsafe_allow_html=True)

filtered['Year'] = filtered['PurchaseDate'].dt.year
yr = filtered.groupby('Year')['SalesAmount'].sum()
fig_year = go.Figure(go.Scatter(x=yr.index, y=yr.values, mode='lines+markers'))
fig_year.update_layout(template="plotly_dark", height=330)
st.plotly_chart(fig_year, use_container_width=True)

filtered['Month'] = filtered['PurchaseDate'].dt.month
mo = filtered.groupby('Month')['SalesAmount'].sum()
fig_month = px.line(x=mo.index, y=mo.values)
fig_month.update_layout(template="plotly_dark", height=330)
st.plotly_chart(fig_month, use_container_width=True)

# ---------------------------------------------------------------
# LEADERBOARD
# ---------------------------------------------------------------
st.write("---")
st.markdown("<div class='section-title'>Top Customers by Spending</div>", unsafe_allow_html=True)
leader = filtered.groupby('Customer')['SalesAmount'].sum().sort_values(ascending=False)
fig_lead = px.bar(leader, x=leader.index, y=leader.values, text=leader.values)
fig_lead.update_layout(template="plotly_dark", height=350)
st.plotly_chart(fig_lead, use_container_width=True)

# ---------------------------------------------------------------
# RAW TABLE
# ---------------------------------------------------------------
if show_table:
    st.dataframe(filtered)

# ---------------------------------------------------------------
# FOOTER
# ---------------------------------------------------------------
st.write("---")
st.markdown("<p class='muted' style='text-align:center;'>Made with ❤️ in Streamlit</p>", unsafe_allow_html=True)

st.markdown("<p class='muted' style='text-align:center;'> GitHub : <a href='https://github.com/Akshayy90' target='_blank'>Akshayy90</a></p>", unsafe_allow_html=True)
