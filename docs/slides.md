

# Slide 1 — Title
**Stock Advisor**  
AI-Powered Stock Analysis & Recommendation System  
*Submitted by:* Kunal Agarwal  
*Role:* AIM Tech Assignment

---

# Slide 2 — Problem Statement
Manual stock analysis is time-consuming and error-prone.  
Investors often miss profitable opportunities due to lack of real-time insights.

**Goal:**  
Develop a ChatGPT-like system that:
- Analyzes live stock data  
- Plots technical indicators  
- Suggests BUY / HOLD / SELL decisions  
- Recommends % of portfolio action

---

# Slide 3 — Objectives
- Fetch live market data from Yahoo Finance / Finnhub  
- Compute indicators (EMA, RSI, MACD, ATR)  
- Build a hybrid rule-based + AI recommendation system  
- Visualize insights interactively  
- Role-based access for Investors and Analysts  
- Enable report generation and history tracking  

---

# Slide 4 — System Architecture
```
Frontend (React + Plotly)
     |
     v
Backend (FastAPI)
     |
     v
Stock Data API  →  Rule Engine  →  LLM (ChatGPT)
```
**Modules**
- Authentication (Investor / Analyst)
- Technical Indicator Engine
- Recommendation & Reporting
- LLM Explanation Service
- Chart Visualization

---

# Slide 5 — Technical Indicators
| Indicator | Purpose |
|------------|----------|
| EMA50 & EMA200 | Identify long and short-term trend |
| RSI | Detect overbought/oversold conditions |
| MACD | Capture momentum changes |
| ATR | Adjust recommendations for volatility |

**Formula**
```
percent_to_sell = base * signal_strength * volatility_adjustment
```

---

# Slide 6 — LLM Integration
- Context: indicators, portfolio exposure, investor risk  
- Model: ChatGPT or Claude  
- Output: concise explanation supporting the rule-based action  

**Example:**
> “RSI > 70 and EMA cross indicates overbought conditions — consider selling 40%.”

---

# Slide 7 — Data Security
- Role-based authentication (Investor / Analyst)  
- Password hashing with bcrypt  
- API keys in `.env` (not in repo)  
- CORS & restricted origins  
- Optional JWT and encrypted storage  

---

# Slide 8 — Performance
- Cached API responses  
- Async LLM calls for speed  
- Minimal latency (<2 seconds)  
- Efficient JSON serialization  
- Modular microservice architecture  

---

# Slide 9 — Results
| Ticker | Action | % Sell | RSI | Explanation |
|---------|---------|--------|-----|--------------|
| AAPL | SELL | 45 | 72 | Overbought, bearish MACD |
| TSLA | HOLD | 20 | 55 | Neutral momentum |
| MSFT | BUY | 0 | 35 | Bullish reversal |

---

# Slide 10 — Future Enhancements
- PostgreSQL integration for scalability  
- Analyst dashboards & analytics  
- Real-time data (WebSockets)  
- PDF report generation  
- Risk profiling and backtesting  

---

# Slide 11 — Conclusion
**Key Takeaways**
- Combined rule-based and AI-driven logic  
- Interactive full-stack system (FastAPI + React)  
- Secure, modular, scalable design  

**Tech Stack:**  
FastAPI, React, Plotly, yFinance, OpenAI API  

*Thank You!*