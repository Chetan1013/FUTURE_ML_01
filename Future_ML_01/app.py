import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from prophet import Prophet




st.set_page_config(
    page_title="Retail Sales Forecast Dashboard",
    page_icon="📈",
    layout="wide"
)


st.title("📈 Retail Sales Forecasting Dashboard")
st.markdown("### Future Interns - Machine Learning Task 1")



@st.cache_data
def load_data():
    df = pd.read_csv("Superstore.csv", encoding='latin1')
    df['Order Date'] = pd.to_datetime(df['Order Date'])
    return df

df = load_data()



st.sidebar.header("🔍 Filter Data")

region = st.sidebar.multiselect(
    "Select Region",
    options=df['Region'].unique(),
    default=df['Region'].unique()
)

category = st.sidebar.multiselect(
    "Select Category",
    options=df['Category'].unique(),
    default=df['Category'].unique()
)

segment = st.sidebar.multiselect(
    "Select Segment",
    options=df['Segment'].unique(),
    default=df['Segment'].unique()
)

# Filter dataset
filtered_df = df[
    (df['Region'].isin(region)) &
    (df['Category'].isin(category)) &
    (df['Segment'].isin(segment))
]


total_sales = filtered_df['Sales'].sum()
total_profit = filtered_df['Profit'].sum()
total_orders = filtered_df['Order ID'].nunique()

col1, col2, col3 = st.columns(3)

col1.metric("💰 Total Sales", f"${total_sales:,.2f}")
col2.metric("📊 Total Profit", f"${total_profit:,.2f}")
col3.metric("🛒 Total Orders", total_orders)


st.subheader("📅 Sales Trend Over Time")

daily_sales = filtered_df.groupby('Order Date')['Sales'].sum().reset_index()

fig, ax = plt.subplots(figsize=(14,5))
ax.plot(daily_sales['Order Date'], daily_sales['Sales'])
ax.set_title("Daily Sales Trend")
ax.set_xlabel("Date")
ax.set_ylabel("Sales")

st.pyplot(fig)



st.subheader("📦 Category-wise Sales")

category_sales = filtered_df.groupby('Category')['Sales'].sum()

fig2, ax2 = plt.subplots(figsize=(8,5))
category_sales.plot(kind='bar', ax=ax2)

ax2.set_title("Sales by Category")
ax2.set_xlabel("Category")
ax2.set_ylabel("Sales")

st.pyplot(fig2)



st.subheader("🌍 Region-wise Sales")

region_sales = filtered_df.groupby('Region')['Sales'].sum()

fig3, ax3 = plt.subplots(figsize=(8,5))
region_sales.plot(kind='bar', ax=ax3)

ax3.set_title("Sales by Region")
ax3.set_xlabel("Region")
ax3.set_ylabel("Sales")

st.pyplot(fig3)


st.subheader("📈 Monthly Sales Analysis")

filtered_df['Month'] = filtered_df['Order Date'].dt.month

monthly_sales = filtered_df.groupby('Month')['Sales'].sum()

fig4, ax4 = plt.subplots(figsize=(10,5))
monthly_sales.plot(kind='line', marker='o', ax=ax4)

ax4.set_title("Monthly Sales Trend")
ax4.set_xlabel("Month")
ax4.set_ylabel("Sales")

st.pyplot(fig4)



st.subheader("🔮 Future Sales Forecast")

# Prepare data
forecast_df = daily_sales.rename(
    columns={
        'Order Date': 'ds',
        'Sales': 'y'
    }
)

# Train Prophet Model
model = Prophet(
    yearly_seasonality=True,
    weekly_seasonality=True,
    daily_seasonality=False
)

model.fit(forecast_df)

# Forecast Days
forecast_days = st.slider(
    "Select Number of Future Days to Forecast",
    min_value=30,
    max_value=365,
    value=90
)

future = model.make_future_dataframe(periods=forecast_days)

forecast = model.predict(future)



fig5 = model.plot(forecast)

st.pyplot(fig5)


st.subheader("📊 Forecast Components")

fig6 = model.plot_components(forecast)

st.pyplot(fig6)



st.subheader("📋 Forecasted Sales Data")

forecast_table = forecast[['ds', 'yhat', 'yhat_lower', 'yhat_upper']].tail(forecast_days)

forecast_table.columns = [
    'Date',
    'Predicted Sales',
    'Lower Bound',
    'Upper Bound'
]

st.dataframe(forecast_table)

# =========================
# BUSINESS INSIGHTS
# =========================

st.subheader("💡 Business Insights")

st.markdown("""
### Key Insights

✅ Sales show clear seasonal patterns over time.

✅ Technology category contributes significantly to total revenue.

✅ Western region generates the highest sales.

✅ Forecast predicts stable future sales growth.

✅ Businesses can use these forecasts for:
- Inventory Planning
- Staffing Decisions
- Budget Forecasting
- Demand Management

### Recommendation

📌 Increase inventory during high-demand periods to avoid stock shortages and improve customer satisfaction.
""")



st.subheader("⬇ Download Forecast Data")

csv = forecast_table.to_csv(index=False).encode('utf-8')

st.download_button(
    label="Download Forecast CSV",
    data=csv,
    file_name='sales_forecast.csv',
    mime='text/csv',
)

