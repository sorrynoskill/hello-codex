from typing import List
import numpy as np

def ema(values: List[float], period: int) -> List[float]:
    if not values:
        return []
    k = 2 / (period + 1)
    emas = [float(values[0])]
    for x in values[1:]:
        emas.append(float(x) * k + emas[-1] * (1 - k))
    return emas

def rsi(values: List[float], period: int = 14) -> List[float]:
    import numpy as np
    arr = np.asarray(values, dtype=float)
    if len(arr) < period + 1:
        return [50.0] * len(arr)
    deltas = np.diff(arr)
    gains = np.where(deltas > 0, deltas, 0.0)
    losses = np.where(deltas < 0, -deltas, 0.0)
    avg_gain = np.empty_like(arr)
    avg_loss = np.empty_like(arr)
    avg_gain[:period] = 0
    avg_loss[:period] = 0
    avg_gain[period] = gains[:period].mean()
    avg_loss[period] = losses[:period].mean()
    for i in range(period + 1, len(arr)):
        avg_gain[i] = (avg_gain[i-1] * (period - 1) + gains[i-1]) / period
        avg_loss[i] = (avg_loss[i-1] * (period - 1) + losses[i-1]) / period
    rs = np.where(avg_loss == 0, np.inf, avg_gain / avg_loss)
    rsi_vals = 100 - (100 / (1 + rs))
    rsi_vals[:period] = 50.0
    return rsi_vals.tolist()
