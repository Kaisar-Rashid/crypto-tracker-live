import streamlit as st
import yfinance as yf
import pandas as pd
import time
import datetime
import plotly.graph_objects as go


st.title("Crypto Tracker")


ticker_symbol = st.selectbox("Select Coin", ["BTC-USD", "ETH-USD", "SOL-USD", "DOGE-USD"])


current_time = datetime.datetime.now().strftime("%H:%M:%S")
st.caption(f"Last Updated: {current_time}")

st.write(f"Fetching data for: **{ticker_symbol}**...")


ticker_data = yf.Ticker(ticker_symbol)
ticker_df = ticker_data.history(period="1d", interval='1m')

latest_price = ticker_df['Close'].iloc[-1]
start_price = ticker_df['Close'].iloc[0]



delta = latest_price - start_price
percent_change = (delta / start_price) * 100


st.metric(
    label=ticker_symbol, 
    value=f"${latest_price:,.2f}", 
    delta=f"{delta:,.2f} ({percent_change:.2f}%)"
    )


st.write("Price Chart (Last 24h):")
fig = go.Figure(data=[go.Candlestick(
    x=ticker_df.index,            
    open=ticker_df['Open'],       
    high=ticker_df['High'],       
    low=ticker_df['Low'],          
    close=ticker_df['Close']       
)])

fig.update_layout(title=f"{ticker_symbol} Price Chart", xaxis_rangeslider_visible=False)

st.plotly_chart(fig)

time.sleep(2)
st.rerun()