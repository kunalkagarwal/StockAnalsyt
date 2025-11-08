# Slide 1 — Title
**Stock Advisor**  
A Real-Time AI-Powered Stock Analysis Platform  
*Developed by:* Kunal Agarwal  
*Role:* AIM / Tech Assignment Submission  

---

# Slide 2 — Problem Statement
Traditional stock analysis requires time and expertise.  
Investors often miss signals due to manual tracking.  

**Goal:**  
Build a ChatGPT-like web application that analyzes stock data, plots indicators, and recommends BUY/HOLD/SELL actions with portfolio percentages.

---

# Slide 3 — Objectives
- Fetch live stock data (Yahoo/Finnhub APIs)
- Compute key technical indicators (EMA, RSI, MACD, ATR)
- Predict action: BUY / HOLD / SELL
- Suggest % of portfolio to sell or hold
- Enable Analyst–Investor interaction
- Integrate ChatGPT for human-like explanations

---

# Slide 4 — System Architecture
```
Frontend (React + Plotly)
     |
     v
Backend (FastAPI)
     |
     v
Stock Data APIs  →  Rule Engine  →  LLM (ChatGPT)
```
**Key Modules:**
- Authentication (Investor / Analyst)
- Technical Indicators Engine
- Recommendation Engine
- LLM-based Explanation Service
- Visualization & Reports

---

# Slide 5 — Technical Indicators
| Indicator | Purpose |
|------------|----------|
| EMA50 & EMA200 | Identify short/long-term trend |
| RSI | Overbought/Oversold detection |
| MACD | Momentum analysis |
| ATR | Volatility adjustment |

**Decision Formula:**
```
percent_to_sell = base * signal_strength * volatility_adjustment
```

---

# Slide 6 — LLM Integration
- Context-based prompts sent to ChatGPT/Claude.
- Input: recent indicators, investor risk, portfolio weight.
- Output: concise explanation for recommendation.
- Example:
  > “Based on RSI > 70 and negative MACD, the trend is bearish. Consider selling 40% of your position.”

---

# Slide 7 — Data Security
- Role-based access (Investor / Analyst)
- Password hashing with bcrypt
- API keys stored in `.env`
- CORS restrictions
- Future: JWT tokens and database encryption

---

# Slide 8 — Performance & Optimization
- Cached API responses to minimize latency
- Batched computations for indicators
- Async LLM calls for quick response
- Modular code with FastAPI + React
- Average latency < 2 seconds

---

# Slide 9 — Results
| Ticker | Action | % Sell | RSI | Summary |
|---------|---------|--------|-----|----------|
| AAPL | SELL | 45% | 72 | RSI high, bearish MACD |
| TSLA | HOLD | 20% | 55 | Neutral momentum |
| MSFT | BUY | 0% | 35 | Bullish trend |

---

# Slide 10 — Future Enhancements
- Full database integration (PostgreSQL)
- Analyst dashboards and analytics
- PDF report generation
- Real-time data streaming (WebSockets)
- Risk profiling and backtesting

---

# Slide 11 — Conclusion
**Key Takeaways:**
- Combined AI + Rule-based engine for stock insights.
- End-to-end full-stack implementation.
- Secure, modular, and extendable system.

**Tech Stack:** FastAPI, React, Plotly, OpenAI API, yFinance

*Thank you!*