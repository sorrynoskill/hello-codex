from typing import List, Dict, Any
from ..indicators.ta import ema, rsi

def scalping_signals(closes: List[float], ema_fast: int = 9, ema_slow: int = 21, rsi_period: int = 14) -> List[Dict[str, Any]]:
    efast = ema(closes, ema_fast)
    eslow = ema(closes, ema_slow)
    r = rsi(closes, rsi_period)
    signals: List[Dict[str, Any]] = []
    for i in range(1, len(closes)):
        cross_up = efast[i] > eslow[i] and efast[i-1] <= eslow[i-1]
        cross_dn = efast[i] < eslow[i] and efast[i-1] >= eslow[i-1]
        if cross_up and r[i] < 70:
            signals.append({"i": i, "kind": "BUY", "price": closes[i], "rsi": r[i]})
        elif cross_dn or r[i] > 70:
            signals.append({"i": i, "kind": "SELL", "price": closes[i], "rsi": r[i]})
        else:
            signals.append({"i": i, "kind": "HOLD", "price": closes[i], "rsi": r[i]})
    return signals

def mock_backtest(closes: List[float], ema_fast: int = 9, ema_slow: int = 21, rsi_period: int = 14, fee_bps: int = 5):
    sigs = scalping_signals(closes, ema_fast, ema_slow, rsi_period)
    pos = None
    cash = 10_000.0
    qty = 0.0
    for s in sigs:
        price = s['price']
        if s['kind'] == 'BUY' and pos is None:
            qty = cash / price
            cash = 0.0
            pos = 'LONG'
            cash -= price * qty * (fee_bps / 10_000)
        elif s['kind'] == 'SELL' and pos == 'LONG':
            cash = qty * price
            qty = 0.0
            pos = None
            cash -= cash * (fee_bps / 10_000)
    equity = cash + (qty * closes[-1] if qty else 0.0)
    return {'signals': sigs, 'equity': equity}
