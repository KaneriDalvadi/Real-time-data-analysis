import streamlit as st
import requests
import pandas as pd
import os
from datetime import datetime
import plotly.express as px
from streamlit_autorefresh import st_autorefresh

st_autorefresh(
    interval=60000,  # 60 seconds
    key="weather_refresh"
)
st.write("Page refreshed at:", datetime.now())

API_KEY = "0a75b5299ec344f105442c92a99f50c5"

city = st.selectbox(
    "Select City",
    ["Ahmedabad", "Mumbai", "Delhi", "Bangalore"]
)

url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={API_KEY}"

data = requests.get(url).json()

temp_kelvin = data["main"]["temp"]
humidity = data["main"]["humidity"]
pressure = data["main"]["pressure"]
weather = data["weather"][0]["description"]

temp_celsius = round(temp_kelvin - 273.15, 2)

# Dashboard Title
st.title("🌦 Real-Time Weather Dashboard")

# Metrics
col1, col2, col3 = st.columns(3)

col1.metric("Temperature", f"{temp_celsius} °C")
col2.metric("Humidity", f"{humidity}%")
col3.metric("Pressure", pressure)

st.write("### Weather Condition")
st.success(weather.title())

# Time
current_time = datetime.now()

st.write("Last Updated:", current_time.strftime("%d-%m-%Y %H:%M:%S"))

# Save Data
csv_file = "weather_history.csv"

new_row = pd.DataFrame({
    "Time": [current_time],
    "Temperature": [temp_celsius],
    "Humidity": [humidity],
    "Pressure": [pressure]
})

if not os.path.exists(csv_file):
    new_row.to_csv(csv_file, index=False)
else:
    new_row.to_csv(csv_file, mode="a", header=False, index=False)

st.write("CSV file path:", os.path.abspath(csv_file))

# Chart
history = pd.read_csv(csv_file)

if len(history) > 1:
    history["Time"] = pd.to_datetime(history["Time"])

    fig = px.line(
        history,
        x="Time",
        y="Temperature",
        title="Temperature Trend"
    )

    st.plotly_chart(fig, use_container_width=True)

if temp_celsius > 40:
    st.error("⚠ High Temperature Alert!")

elif temp_celsius < 10:
    st.warning("⚠ Low Temperature Alert!")

else:
    st.success("Temperature Normal")


# -----------------------------
# CRYPTO DATA
# -----------------------------

crypto_url = "https://api.coingecko.com/api/v3/simple/price?ids=bitcoin,ethereum&vs_currencies=usd"

crypto_data = requests.get(crypto_url).json()

btc_price = crypto_data["bitcoin"]["usd"]
eth_price = crypto_data["ethereum"]["usd"]

st.header("₿ Cryptocurrency Dashboard")

c1, c2 = st.columns(2)

c1.metric(
    "Bitcoin (USD)",
    f"${btc_price:,}"
)

c2.metric(
    "Ethereum (USD)",
    f"${eth_price:,}"
)
crypto_file = "crypto_history.csv"

crypto_row = pd.DataFrame({
    "Time": [datetime.now()],
    "Bitcoin": [btc_price],
    "Ethereum": [eth_price]
})

if not os.path.exists(crypto_file):
    crypto_row.to_csv(crypto_file, index=False)
else:
    crypto_row.to_csv(
        crypto_file,
        mode="a",
        header=False,
        index=False
    )

crypto_history = pd.read_csv(crypto_file)

crypto_history["Time"] = pd.to_datetime(
    crypto_history["Time"]
)

if len(crypto_history) > 1:

    btc_fig = px.line(
        crypto_history,
        x="Time",
        y="Bitcoin",
        title="Bitcoin Price Trend"
    )

    st.plotly_chart(
        btc_fig,
        use_container_width=True
    )
if btc_price > 100000:
    st.warning(
        "⚠ Bitcoin crossed $100,000"
    )

# -----------------------------
# STOCK MARKET DASHBOARD
# -----------------------------

stock_api_key = "55YRT6D8U5E9I9IO"

stock_url = f"https://www.alphavantage.co/query?function=GLOBAL_QUOTE&symbol=AAPL&apikey={stock_api_key}"

stock_data = requests.get(stock_url).json()

if "Global Quote" in stock_data:

    apple_price = float(
        stock_data["Global Quote"]["05. price"]
    )

    st.header("📈 Stock Market Dashboard")

    st.metric(
        "Apple (AAPL)",
        f"${apple_price:.2f}"
    )

    # Alert
    if apple_price > 250:
        st.warning("⚠ Apple Stock Above $250")

stock_file = "stock_history.csv"

stock_row = pd.DataFrame({
    "Time": [datetime.now()],
    "AAPL": [apple_price]
})

if not os.path.exists(stock_file):
    stock_row.to_csv(stock_file, index=False)
else:
    stock_row.to_csv(
        stock_file,
        mode="a",
        header=False,
        index=False
    )

stock_history = pd.read_csv(stock_file)

stock_history["Time"] = pd.to_datetime(
    stock_history["Time"]
)

if len(stock_history) > 1:

    stock_fig = px.line(
        stock_history,
        x="Time",
        y="AAPL",
        title="Apple Stock Price Trend"
    )

    st.plotly_chart(
        stock_fig,
        use_container_width=True
    )