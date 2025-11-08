from pydantic import BaseModel
from typing import Optional

class RecommendRequest(BaseModel):
    ticker: str
    lookback_days: int = 180
    portfolio_exposure_pct: float = 10.0
    investor_risk: Optional[str] = 'moderate'  # conservative/moderate/aggressive

class AuthRequest(BaseModel):
    login: str
    password: str
    role: str  # 'investor' or 'analyst'