import streamlit as st
import pandas as pd
import plotly.express as px
from sqlalchemy import create_engine

# 1. Page Configuration
st.set_page_config(page_title="HydRealEstate Intelligence", layout="wide", page_icon="🏙️")

# 2. Database Connection (REPLACE 'yourpassword' WITH YOUR ACTUAL PASSWORD)
engine = create_engine('postgresql://postgres:saikumar1902@localhost:5432/hyd_real_estate')

# 3. Define the function (This was the missing part!)
@st.cache_data
def load_data():
    return pd.read_sql("SELECT * FROM fact_listings", engine)

# 4. Call the function to get your data
df = load_data()

# --- SIDEBAR FILTERS ---
st.sidebar.title("🔍 Search Filters")
# Using 'location' from your pgAdmin screenshot
selected_locations = st.sidebar.multiselect(
    "Select Location",
    options=df['location'].unique(),
    default=df['location'].unique()[:3]
)

# Use 'price(l)' for the budget slider
max_price = float(df['price(l)'].max())
min_price = float(df['price(l)'].min())
price_range = st.sidebar.slider("Budget (Lakhs)", min_price, max_price, (min_price, max_price))

# --- FILTERING LOGIC ---
filtered_df = df[
    (df['location'].isin(selected_locations)) &
    (df['price(l)'].between(price_range[0], price_range[1]))
]

# --- MAIN DASHBOARD ---
st.title("🏙️ Hyderabad Real Estate Analytics")
st.markdown("### Market Overview for Selected Areas")

# Metric Cards (showing 'price(l)' and 'area_insqft')
m1, m2, m3 = st.columns(3)
m1.metric("Avg Price", f"₹{round(filtered_df['price(l)'].mean(), 2)} L")
m2.metric("Total Properties", len(filtered_df))
m3.metric("Avg Area", f"{int(filtered_df['area_insqft'].mean())} sqft")

st.write("---")

# Visualizations
c1, c2 = st.columns(2)
with c1:
    fig_bar = px.bar(filtered_df, x='location', y='price(l)', title="Price by Location")
    st.plotly_chart(fig_bar, use_container_width=True)

with c2:
    fig_scatter = px.scatter(filtered_df, x='area_insqft', y='price(l)', color='location',
                             title="Price vs Area Trend", hover_data=['title'])
    st.plotly_chart(fig_scatter, use_container_width=True)
