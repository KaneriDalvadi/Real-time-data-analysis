# 📊 Real-Time Data Analytics Dashboard

## 📌 Project Overview

This project is a **Real-Time Data Analytics Dashboard** developed using **Python** and **Streamlit**. It collects live data from Weather, Cryptocurrency, and Stock Market APIs, processes the data, and displays it on an interactive dashboard. The dashboard also stores historical data in CSV files and updates automatically.
## ✨ Features

- 🌦 Live Weather Dashboard
- ₿ Live Cryptocurrency Prices (Bitcoin & Ethereum)
- 📈 Live Stock Market Price (Apple - AAPL)
- 📊 Interactive Trend Charts
- 🔄 Auto Refresh
- 🚨 Alerts for Weather, Crypto, and Stocks
- 📁 Historical Data Storage (CSV)
- 🌍 City Selection Filter

## 🛠 Technologies Used

- Python
- Streamlit
- Pandas
- Requests
- Plotly
- OpenWeatherMap API
- CoinGecko API
- Alpha Vantage API

## 📂 Project Files

app.py
weather data.ipynb
weather_history.csv
crypto_history.csv
stock_history.csv
README.md
requirements.txt

## ▶ How to Run

### 1. Install the required libraries

```bash
pip install -r requirements.txt
```

or

```bash
pip install streamlit pandas requests plotly streamlit-autorefresh
```

### 2. Add your API Keys

- OpenWeatherMap API Key
- Alpha Vantage API Key

Update these keys inside `app.py`.

### 3. Run the project

```bash
streamlit run app.py

The dashboard will open in your browser.

## 📊 Dashboard Sections

### 🌦 Weather Dashboard
- Temperature
- Humidity
- Pressure
- Weather Condition
- Temperature Trend

### ₿ Cryptocurrency Dashboard
- Bitcoin Price
- Ethereum Price
- Bitcoin Price Trend

### 📈 Stock Market Dashboard
- Apple (AAPL) Stock Price
- Stock Price Trend

## 📈 Project Workflow


Live APIs
      ↓
Fetch Data
      ↓
Process Data
      ↓
Store Data in CSV
      ↓
Display Dashboard
      ↓
Charts, Alerts & Auto Refresh

##  Project Outcome

This project demonstrates how live data from different APIs can be collected, processed, stored, and visualized in real time using an interactive dashboard.

## 👨‍💻 Author
Kaneri Dalvadi
