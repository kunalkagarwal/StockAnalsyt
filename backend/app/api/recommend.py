from fastapi import APIRouter, HTTPException
from ..models import RecommendRequest
import yfinance as yf
import pandas as pd
from ..ml.indicators import ema, rsi, atr
from ..services.llm_service import explain_with_llm

router = APIRouter()

@router.post('/recommend')
async def recommend(req: RecommendRequest):
    # --- Step 1: Download data safely ---
    try:
        df = yf.download(req.ticker, period=f"{req.lookback_days}d", progress=False, threads=False)
    except Exception as e:
        raise HTTPException(400, f"Data fetch error: {e}")

    if df is None or df.empty:
        raise HTTPException(404, "No data found for this ticker")

    # --- Step 2: Compute indicators ---
    close = df['Close']
    df['EMA50'] = ema(close, 50)
    df['EMA200'] = ema(close, 200)
    df['RSI'] = rsi(close)
    df['ATR'] = atr(df)
    df = df.dropna()

    if df.empty:
        raise HTTPException(400, "Not enough data to calculate indicators")

    # --- Step 3: Extract latest values safely ---
    latest = df.iloc[-1]
    close_val = float(latest['Close'])
    ema50_val = float(latest['EMA50'])
    ema200_val = float(latest['EMA200'])
    rsi_val = float(latest['RSI'])
    atr_val = float(latest['ATR'])

    # --- Step 4: Technical signal scoring ---
    signal_score = 0.0
    reasons = []

    # EMA trend
    if close_val < ema50_val and ema50_val < ema200_val:
        signal_score += 0.5
        reasons.append("EMA50/200 bearish")

    # RSI
    if rsi_val > 70:
        signal_score += 0.3
        reasons.append(f"RSI {rsi_val:.1f}")

    # MACD
    ema12_val = float(ema(close, 12).iloc[-1])
    ema26_val = float(ema(close, 26).iloc[-1])
    macd_val = ema12_val - ema26_val
    if macd_val < 0:
        signal_score += 0.2
        reasons.append("MACD negative")

    # --- Step 5: Volatility adjustment ---
    norm_atr = atr_val / close_val
    vol_adj = max(0.3, min(1.0, 1.0 / (1 + norm_atr * 50)))

    base = 50.0
    percent_to_sell = round(base * signal_score * vol_adj, 2)

    # --- Step 6: Final action ---
    if signal_score >= 0.7:
        action = "SELL"
    elif signal_score <= 0.2:
        action = "BUY"
    else:
        action = "HOLD"

    # --- Step 7: LLM explanation (optional) ---
    context = {
        "ticker": req.ticker,
        "latest_close": close_val,
        "ema50": ema50_val,
        "ema200": ema200_val,
        "rsi": rsi_val,
        "atr": atr_val,
        "rule_percent": percent_to_sell,
        "action": action,
        "reasons": reasons,
        "investor_risk": req.investor_risk,
    }

    explanation = await explain_with_llm(context)

    # --- Step 8: Return final response ---
    return {
        "ticker": req.ticker,
        "action": action,
        "percent_to_sell": percent_to_sell,
        "signal_score": round(signal_score, 3),
        "reasons": reasons,
        "explanation": explanation,
    }