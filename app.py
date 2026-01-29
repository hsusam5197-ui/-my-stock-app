import streamlit as st  # 引入網頁界面工具
import yfinance as yf   # 引入抓取股票數據的工具
import pandas as pd     # 引入處理數據的工具
import plotly.graph_objects as go # 引入畫互動式圖表的工具

# 1. 設定網頁標題
st.set_page_config(page_title="簡易股市分析器")
st.title("📈 小白專屬：簡易股市分析器")

# 2. 側邊欄：讓用戶輸入股票代碼
st.sidebar.header("設定參數")
ticker = st.sidebar.text_input("請輸入股票代碼 (美股如 AAPL, 台股如 2330.TW)", "AAPL")

# 3. 抓取數據 (預設抓取過去一年的數據)
data = yf.download(ticker, period="1y")

# 檢查是否有抓到數據
if not data.empty:
    # 4. 計算移動平均線 (SMA)
    # 計算 20 天平均線
    data['SMA20'] = data['Close'].rolling(window=20).mean()
    # 計算 50 天平均線
    data['SMA50'] = data['Close'].rolling(window=50).mean()

    # 5. 顯示股票基本資訊
    st.subheader(f"當前股票：{ticker}")
    last_price = data['Close'].iloc[-1].item() # 取得最新一筆股價
    st.metric("最新收盤價", f"${last_price:.2f}")

    # 6. 繪製圖表
    fig = go.Figure()

    # 加入收盤價線
    fig.add_trace(go.Scatter(x=data.index, y=data['Close'], name='收盤價', line=dict(color='blue')))
    # 加入 20日均線
    fig.add_trace(go.Scatter(x=data.index, y=data['SMA20'], name='20日均線 (SMA20)', line=dict(color='orange')))
    # 加入 50日均線
    fig.add_trace(go.Scatter(x=data.index, y=data['SMA50'], name='50日均線 (SMA50)', line=dict(color='green')))

    # 設定圖表版面
    fig.update_layout(title=f"{ticker} 過去一年走勢圖", xaxis_title="日期", yaxis_title="價格")
    
    # 在網頁上顯示圖表
    st.plotly_chart(fig)

    # 7. 顯示原始數據表格
    if st.checkbox("顯示原始數據表格"):
        st.write(data.tail())
else:
    st.error("找不到該股票代碼，請確認輸入是否正確 (例如美股 AAPL 或台股 2330.TW)。")
