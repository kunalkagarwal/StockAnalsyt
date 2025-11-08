
# 📈 Stock Advisor — AI-Powered Stock Analysis & Recommendation System

## 🧭 Overview
**Stock Advisor** is a ChatGPT-like stock analysis platform that combines rule-based technical analysis with AI-powered insights.  
It helps **Investors** and **Analysts** make informed trading decisions using real-time stock data, interactive charts, and intelligent recommendations.

Developed as part of the **AIM Tech Assignment**, this project demonstrates:
- Full-stack development using **FastAPI (Backend)** and **React (Frontend)**
- Integration with stock APIs (Yahoo Finance / Finnhub)
- AI-driven recommendations via **ChatGPT (LLM)**
- Role-based login and secure data handling

---

## 🚀 Features
- 🔹 **Real-Time Stock Data** — Fetched via `yfinance` API
- 🔹 **Technical Indicators** — EMA, RSI, MACD, ATR for trend and volatility analysis
- 🔹 **Hybrid Rule-Based Engine** — Determines BUY / HOLD / SELL actions
- 🔹 **AI Explanation (LLM)** — Uses ChatGPT to justify each recommendation
- 🔹 **Portfolio Action Suggestion** — Recommends % of portfolio to sell or retain
- 🔹 **User Roles** — Separate dashboards for *Investors* and *Analysts*
- 🔹 **Secure Authentication** — Password hashing and role validation
- 🔹 **Interactive Charts** — Built using Plotly.js for visualization

---

## 🧩 System Architecture

```
Frontend (React + Plotly)
        |
        v
Backend (FastAPI)
        |
        v
Stock Data API  →  Rule Engine  →  LLM (ChatGPT)
```

### Components
| Module | Description |
|---------|--------------|
| **Frontend** | React + Vite interface for stock visualization and chat-like interaction |
| **Backend** | FastAPI service handling data fetching, indicator computation, and AI calls |
| **Database** | Lightweight JSON store (extendable to SQLite/PostgreSQL) |
| **LLM Integration** | OpenAI GPT-based explanation generation |
| **Visualization** | Plotly.js charts for price and indicators |

---

## ⚙️ Installation & Setup

### 1️⃣ Clone Repository
```bash
git clone https://github.com/yourusername/stock-advisor.git
cd stock-advisor
```

### 2️⃣ Backend Setup
```bash
cd backend
python -m venv venv
source venv/bin/activate     # On Windows: venv\Scripts\activate
pip install -r requirements.txt
```

#### Run FastAPI server
```bash
uvicorn app.main:app --reload --port 8000
```
Access at: [http://localhost:8000](http://localhost:8000)

---

### 3️⃣ Frontend Setup
```bash
cd frontend
npm install
npm run dev
```
Access at: [http://localhost:5173](http://localhost:5173)

---

## 🔐 Environment Variables
Create a `.env` file inside the `backend/` folder:

```
OPENAI_API_KEY=your_openai_key
SECRET_KEY=your_secret_key
DATABASE_URL=sqlite:///./database.db
```

> ⚠️ Never commit `.env` files to GitHub. Use `.env.example` for sample configs.

---

## 📊 Technical Indicators

| Indicator | Purpose |
|------------|----------|
| EMA50 & EMA200 | Detect short and long-term trends |
| RSI | Identify overbought/oversold levels |
| MACD | Analyze momentum shifts |
| ATR | Adjust decisions for volatility |

---

## 🧠 Recommendation Logic

**Rule-based + AI hybrid model:**
```
percent_to_sell = base * signal_strength * volatility_adjustment
```

Where:
- `base = 50%`
- `signal_strength` depends on EMA, RSI, and MACD conditions
- `volatility_adjustment = 1 / (1 + normalized_ATR)`

---

## 🔒 Security
- Role-based authentication (Investor / Analyst)
- Passwords hashed using `bcrypt`
- API keys stored securely in environment variables
- CORS configuration for frontend-backend interaction
- Ready for JWT token integration

---

## ⚡ Performance Optimizations
- Cached API responses (faster load times)
- Async LLM calls to reduce latency
- Lightweight JSON storage for quick local testing
- Modular code for scalability

---

## 🧪 Example Usage

**POST `/api/recommend`**
```json
{
  "ticker": "AAPL",
  "lookback_days": 180,
  "portfolio_exposure_pct": 10
}
```

**Response**
```json
{
  "ticker": "AAPL",
  "action": "SELL",
  "percent_to_sell": 45.3,
  "reasons": [
    "Price below EMA50 and EMA200 (bearish)",
    "RSI above 70 (overbought)"
  ],
  "explanation": "The stock shows bearish momentum; consider selling 45% of your holdings."
}
```

---

## 🧮 Sample Output
| Ticker | Action | % Sell | RSI | Explanation |
|---------|---------|--------|-----|--------------|
| AAPL | SELL | 45 | 72 | Overbought and bearish |
| TSLA | HOLD | 20 | 55 | Neutral trend |
| MSFT | BUY | 0 | 35 | Bullish crossover |

---

## 💡 Future Enhancements
- PostgreSQL database integration
- Analyst dashboards & investor analytics
- Real-time data with WebSockets
- Automated PDF report generation
- Backtesting & portfolio optimization tools

---

## 🧾 License
This project is developed for educational and evaluation purposes only.

---

