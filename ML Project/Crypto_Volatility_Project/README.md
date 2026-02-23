# 📊 Cryptocurrency Volatility Prediction System

## 📌 Project Overview
Cryptocurrency markets are highly volatile. This project builds a machine learning model to predict 7-day rolling volatility using historical market data including OHLC prices, trading volume, and market capitalization.

The system includes:
- Data preprocessing and feature engineering
- Time-series model training using Random Forest
- Model evaluation using R², MAE, and RMSE
- Deployment using Streamlit

---

## 📂 Dataset
The dataset contains historical daily data for 50+ cryptocurrencies including:
- Open
- High
- Low
- Close
- Volume
- Market Capitalization
- Date

---

## ⚙️ Feature Engineering
The following features were created:

- 7-Day Moving Average
- 21-Day Moving Average
- Rolling 7-Day Volatility (Target Variable)
- Price Range
- Liquidity Ratio (Volume / Market Cap)
- Bollinger Bands (Upper & Lower)

---

## 🤖 Model Used
Random Forest Regressor

Reason for selection:
- Handles non-linear relationships
- Robust to outliers
- Performs well on tabular financial data

---

## 📈 Model Performance

- R² Score: 0.76+
- MAE: ~31
- RMSE: ~191

The model shows strong predictive performance and captures volatility patterns effectively.

---

## 🚀 Deployment

The model is deployed using Streamlit.

To run the application:

```bash
streamlit run app.py
```

---

## 🧠 Key Learnings

- Time-series data handling
- Avoiding data leakage using chronological split
- Feature engineering for financial modeling
- End-to-end ML deployment

---

## 📌 Future Improvements

- Use XGBoost or LSTM
- Incorporate macroeconomic indicators
- Add real-time API data integration

---

## 👨‍💻 Author

Saumya Sheelam