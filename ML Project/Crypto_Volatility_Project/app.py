import streamlit as st
import pickle
import numpy as np

# Load trained model
model = pickle.load(open("model.pkl", "rb"))
scaler = pickle.load(open("scaler.pkl", "rb"))

st.set_page_config(page_title="Crypto Volatility Prediction", layout="centered")

st.title("📊 Cryptocurrency Volatility Prediction System")

st.markdown("""
This application predicts cryptocurrency 7-day rolling volatility 
using a trained Random Forest regression model.
""")

st.markdown("## 🔢 Enter Market Data")

open_price = st.number_input("Open Price", min_value=0.0)
high = st.number_input("High Price", min_value=0.0)
low = st.number_input("Low Price", min_value=0.0)
close = st.number_input("Close Price", min_value=0.0)
volume = st.number_input("Trading Volume", min_value=0.0)
marketCap = st.number_input("Market Capitalization", min_value=0.0)

st.markdown("## 📊 Technical Indicators")

ma_7 = st.number_input("7-Day Moving Average", min_value=0.0)
ma_21 = st.number_input("21-Day Moving Average", min_value=0.0)

# Derived features
price_range = high - low
liquidity_ratio = volume / marketCap if marketCap != 0 else 0

bb_upper = ma_7 + (2 * abs(close - ma_7))
bb_lower = ma_7 - (2 * abs(close - ma_7))

if st.button("Predict Volatility"):

    input_data = np.array([[open_price, high, low, close,
                            volume, marketCap,
                            ma_7, ma_21,
                            price_range, liquidity_ratio,
                            bb_upper, bb_lower]])

    input_scaled = scaler.transform(input_data)
    prediction = model.predict(input_scaled)

    st.success(f"📈 Predicted 7-Day Volatility: {prediction[0]:.2f}")