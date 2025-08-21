from typing import List
from fastapi import APIRouter
from pydantic import BaseModel, Field

from ..strategies.scalping import scalping_signals, mock_backtest

router = APIRouter(prefix="/strategy", tags=["strategy"])

class Candle(BaseModel):
    t: str
    o: float
    h: float
    l: float
    c: float
    v: float

class RunRequest(BaseModel):
    params: dict = Field(default_factory=lambda: {"ema_fast": 9, "ema_slow": 21, "rsi": 14})
    ohlcv: List[Candle]

@router.post("/scalping/run")
def run_scalping(req: RunRequest):
    closes = [x.c for x in req.ohlcv]
    p = req.params
    sigs = scalping_signals(closes, p.get("ema_fast", 9), p.get("ema_slow", 21), p.get("rsi", 14))
    return {"signals": sigs}

class BacktestRequest(BaseModel):
    params: dict = Field(default_factory=lambda: {"ema_fast": 9, "ema_slow": 21, "rsi": 14, "fee_bps": 5})
    side: str = "long_only"
    ohlcv: List[Candle]

@router.post("/backtest/scalping")
def backtest_scalping(req: BacktestRequest):
    closes = [x.c for x in req.ohlcv]
    p = req.params
    result = mock_backtest(closes, p.get("ema_fast", 9), p.get("ema_slow", 21), p.get("rsi", 14), p.get("fee_bps", 5))
    return result
