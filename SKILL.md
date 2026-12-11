---
name: ta-lib
description: Compute any of TA-Lib's 252 technical indicators and candlestick patterns with Python `talib` (PyPI `TA-Lib`) — moving averages, Bollinger/Donchian/Keltner/Ichimoku/SuperTrend channels, RSI/MACD/ADX/Stochastic/CCI oscillators, ATR and volatility measures, OBV/AD/A-D/CMF/VWAP volume flow, Hilbert-transform cycles, rolling statistics — and look up any function's inputs, outputs, parameters, defaults, lookback and numerical-stability class. Use when a task needs technical-analysis indicators, oscillator or overlay values, backtest or screening signals, candlestick pattern detection on OHLCV data, or when porting, checking or debugging TA-Lib / `talib` code.
---

# TA-Lib

252 functions in the 10 groups TA-Lib itself uses. Every description, parameter, default and range is
copied from <https://ta-lib.org/functions/>; every Python signature from ta-lib-python 0.8.4's compiled
`talib/_func.pxi`.

## Quick start

```bash
pip install TA-Lib          # wheels bundle the C library
```

```python
import numpy as np, talib

out = talib.SMA(close, timeperiod=30)              # ndarray as long as the input
out = talib.RSI(close, 14)                         # position or keyword, both fine
up, mid, low_ = talib.BBANDS(close, 20, 2, 2)      # multi-output -> tuple, page output order
```
The first `abstract.Function("SMA").lookback` (= 29) values are NaN — that is the warm-up, not a signal.

## Find the right function

| Category | n | Use for | Reference |
| :-- | --: | :-- | :-- |
| Overlap Studies | 39 | MAs, bands, channels, stops, Ichimoku, ZigZag — drawn on price | [overlap-studies.md](reference/overlap-studies.md) |
| Momentum Indicators | 66 | RSI, MACD, ADX/DI, Stochastic, CCI, Aroon, ROC, Williams %R, TSI | [momentum-indicators.md](reference/momentum-indicators.md) |
| Volume Indicators | 14 | OBV, A/D, ADOSC, CMF, EFI, KVO, MFI-style flow, VWAP, NVI/PVI | [volume-indicators.md](reference/volume-indicators.md) |
| Volatility Indicators | 14 | ATR, NATR, TRANGE, BBW, %B, mass index, Chaikin volatility, ulcer | [volatility-indicators.md](reference/volatility-indicators.md) |
| Pattern Recognition | 61 | `CDL*` candlestick patterns, 2–5 candles each | [pattern-recognition.md](reference/pattern-recognition.md) |
| Statistic Functions | 17 | Rolling regression, correlation, beta, stddev/var, skew/kurtosis, Sharpe | [statistic-functions.md](reference/statistic-functions.md) |
| Price Transform | 6 | avg/median/typical/weighted close, Heikin-Ashi, avg deviation | [price-transform.md](reference/price-transform.md) |
| Cycle Indicators | 8 | Hilbert Transform period/phase/sine/trend-mode, SWAK filters | [cycle-indicators.md](reference/cycle-indicators.md) |
| Math Operators | 12 | add/sub/mult/div, rolling sum, max/min and their indexes | [math-operators.md](reference/math-operators.md) |
| Math Transform | 15 | element-wise trig, log, exp, floor/ceil/sqrt — no warm-up | [math-transform.md](reference/math-transform.md) |

Offline lookup (no `talib` needed, reads `reference/catalog.json`):

```bash
python3 scripts/catalog.py list -c momentum          # or: overlap, volume, pattern, volatility, cycle...
python3 scripts/catalog.py list --input volume       # functions that read volume
python3 scripts/catalog.py list --matype --python-only
python3 scripts/catalog.py search engulfing
python3 scripts/catalog.py show MACD BBANDS CDLHAMMER
```

## Five rules that prevent wrong numbers

1. **Warm-up.** Python pads with NaN (and `0` on integer outputs). Ask
   `abstract.Function("RSI", timeperiod=14).lookback` — there is no `talib.RSI.lookback()`. Never derive it
   from the period: it changes with `matype` and with `set_unstable_period()`.
2. **`0` is ambiguous on `CDL*`.** Return value is `int32`: `0` = no pattern, `±100` = pattern,
   `±80` = weaker form, `±200` = confirmation. A warm-up `0` and a "no pattern" `0` look identical:
   test `!= 0` and check the lookback before trusting a bar.
3. **Stability class decides comparability.** Start-independent = slice freely; initial-unstable = early
   bars depend on the start; path-dependent (AD, OBV, SAR, VWAP, ZIGZAG, SUPERTREND…) = never compare two
   different start dates. The class is on every function block.
4. **`matype` is not always SMA.** 17 MA types (0 SMA … 16 SSF) on `talib.MA_Type`, which holds plain ints
   (`MA_Type.EMA == 1`) — it is not an enum. `MA_Type.DEFAULT` means "the documented default",
   `MA_Type.DISABLED` copies the input through. It also decides rule 3 for those functions.
5. **Input hygiene.** The Function API takes **`np.ndarray` of dtype `float64` only** — a list or a
   `float32`/`int64` array raises, so pass `np.asarray(x, dtype=np.float64)` (a pandas `Series` is cast for
   you). NaN/±Inf inside a batch series is undetected and poisons the output; each input declares the signs
   it admits (see `show NAME`).

## Recipes

**Indicator panel from OHLCV** (pandas in → pandas out, index preserved):

```python
import pandas as pd, talib

def enrich(df):
    o, h, l, c, v = (df[k] for k in ("open", "high", "low", "close", "volume"))
    return pd.DataFrame({
        "ema20":  talib.EMA(c, 20),
        "sma50":  talib.SMA(c, 50),
        "rsi14":  talib.RSI(c, 14),
        "atr14":  talib.ATR(h, l, c, 14),
        "adx14":  talib.ADX(h, l, c, 14),
        "mfi14":  talib.MFI(h, l, c, v, 14),
        "obv":    talib.OBV(c, v),
        "bop":    talib.BOP(o, h, l, c),
        **dict(zip(("bb_up", "bb_mid", "bb_low"), talib.BBANDS(c, 20, 2, 2))),
        **dict(zip(("macd", "macd_sig", "macd_hist"), talib.MACD(c, 12, 26, 9))),
    }, index=df.index)
```

**Crossover / signal scan:**

```python
fast, slow = talib.EMA(c, 12), talib.EMA(c, 26)   # Series in -> Series out, index kept
cross_up = (fast > slow) & (fast.shift() <= slow.shift())
pat = talib.CDLENGULFING(o, h, l, c)              # int32, 0 = no pattern
candidates = cross_up & (pat != 0) & (talib.RSI(c, 14) < 40)
```

**Parameter sweep without re-allocating a function object:**

```python
from talib import abstract
fn = abstract.Function("RSI")
for p in (7, 14, 21):
    fn.set_parameters({"timeperiod": p})
    column = fn.run({"close": close})
```

**Live bars** (one handle, O(1) per closed bar):

```python
from talib import stream
handle = stream.MACD(close)            # needs >= lookback+1 bars, else talib.InsufficientHistory
macd, signal, hist = handle.update(bar_close)   # closed bar only
preview = handle.peek(forming_close)            # do not commit a forming bar
```
`stream.X.open_and_fill(history)` returns `(handle, history_values)` so backtest and live share one path.

## Deeper

- [reference/overview.md](reference/overview.md) — categories, `MA_Type` table, stability classes,
  unstable-period ids, candlestick levels, C-library limits.
- [reference/python-api.md](reference/python-api.md) — Function / Abstract / Stream APIs, pandas-polars
  handling, settings, threading, error model, C↔Python name mapping.
- [reference/catalog.json](reference/catalog.json) — all 252 records: inputs, outputs, parameters with
  defaults and ranges, Python signature, stability, flags, formula, output values, aliases.
- `python3 scripts/verify_coverage.py` — catalog vs. website counts, and with `--live [--run]` vs. the
  installed build (function list, groups, a smoke call of every function).
- `python3 scripts/selftest.py` — the 16 wrapper behaviours this skill asserts (lookback, float64-only,
  arity, defaults, `MA_Type`, stream, unstable period). Run it after any `pip install -U TA-Lib`.

Two functions are documented on the site but **not released**: `MAXDD` and `ZSCORE` need TA-Lib 0.8.5
(not in `talib` 0.8.4 — guard with `hasattr(talib, "MAXDD")`). Everything else here is in 0.8.4.
