# Price Transform — 6 functions

Inputs are price fields, outputs are a single transformed price per bar — building blocks for other indicators.

Source: <https://ta-lib.org/functions/#price-transform> · Python: `talib.<NAME>`

## Index

| Function | Summary | Inputs | Outputs | Stability | Version |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [AVGDEV](#avgdev) | Rolling average absolute deviation of a series from its own simple moving average over the last N period… | real | 1 | start-indep. | 0.6.0 |
| [AVGPRICE](#avgprice) | Average Price: the arithmetic mean of each bar's open, high, low, and close. A price-transform overlap c… | open, high, low, close | 1 | start-indep. | 0.4.0 |
| [HA](#ha) | Heikin-Ashi candles: an OHLC-to-OHLC transform that replaces each bar with a smoothed synthetic candle.… | open, high, low, close | 4 | unstable | 0.8.1 |
| [MEDPRICE](#medprice) | Median Price: the midpoint of each bar's high and low. A price-transform overlay. | high, low | 1 | start-indep. | 0.4.0 |
| [TYPPRICE](#typprice) | Typical Price: the average of the high, low, and close of each bar. A single representative price per pe… | high, low, close | 1 | start-indep. | 0.4.0 |
| [WCLPRICE](#wclprice) | Weighted Close Price: a per-bar price average giving the close double weight relative to high and low. | high, low, close | 1 | start-indep. | 0.4.0 |

\* not yet in ta-lib-python 0.8.4.

## Details

### AVGDEV — Average Deviation

`talib.AVGDEV(real, timeperiod=14)` → ndarray

Rolling average absolute deviation of a series from its own simple moving average over the last N periods. Measures dispersion around the window mean. Higher values indicate greater spread.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 14, 2–100000 — Window length |
| Stability | Start-Independent |
| Version | TA-Lib 0.6.0 |

**Formula.** mean_t = (1)/(N)Σ_i=0^N-1 x_t-i; AVGDEV_t = (1)/(N)Σ_i=0^N-1 |x_t-i - mean_t| (N = optInTimePeriod)

**See also.** `STDDEV`, `VAR`, `SMA`

### AVGPRICE — Average Price

`talib.AVGPRICE(open, high, low, close)` → ndarray

Average Price: the arithmetic mean of each bar's open, high, low, and close. A price-transform overlap condensing OHLC into a single representative price.

| | |
| :-- | :-- |
| Inputs | `inOpen` (positive, negative, zero) · `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outReal` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: overlay |

**Formula.** outReal[i] = (High[i] + Low[i] + Close[i] + Open[i]) / 4

**See also.** `MEDPRICE`, `TYPPRICE`, `WCLPRICE`

### HA — Heikin-Ashi Candles

`talib.HA(open, high, low, close)` → tuple[4] of ndarray

Heikin-Ashi candles: an OHLC-to-OHLC transform that replaces each bar with a smoothed synthetic candle. The synthetic close is the bar's four-price average, the synthetic open is the midpoint of the previous synthetic candle's own open and close, and the synthetic high and low extend the raw extremes far enough to contain that pair. Read the result as a trend filter rather than as price: consecutive candles of one colour run longer than on the raw chart, small counter-trend bars are absorbed, and a candle with no shadow on the trend side is the usual continuation cue. The cost is that the synthetic open and close are not tradeable prices and gaps disappear entirely, so orders must still be placed against the raw series. `HA` is recursive: every candle carries the previous one, so the first candle of a request is seeded from its own bar and its influence halves on each bar that follows.

| | |
| :-- | :-- |
| Inputs | `inOpen` (positive, negative, zero) · `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outHAOpen` · `outHAHigh` · `outHALow` · `outHAClose` |
| Parameters | none |
| Stability | Initial Unstable Period |
| Version | TA-Lib 0.8.1 · flags: overlay |

**Formula.** HA_close[i] = ( O[i] + H[i] + L[i] + C[i] ) / 4 HA_open[0] = ( O[0] + C[0] ) / 2 HA_open[i] = ( HA_open[i-1] + HA_close[i-1] ) / 2 HA_high[i] = max( H[i], HA_open[i], HA_close[i] ) HA_low[i] = min( L[i], HA_open[i], HA_close[i] )

**Watch out.**
- The first candle has no predecessor, so its open is seeded with the midpoint of the raw open and close. Other conventions exist — ta4j emits the raw bar unchanged as its first candle — and they differ only while the seed still carries weight.
- Both divisors are exact powers of two, so implementations that scale by `0.5` and `0.25` produce the same doubles as those that divide by 2 and 4.
- The unstable period discards candles of warm-up before the first output, trading history for a smaller residual difference between two requests that start at different bars.
- Averaging four prices of one bar is also what `AVGPRICE` computes, but it sums them in a different order, so the two can differ in the last bits.

**See also.** `AVGPRICE`, `MEDPRICE`, `TYPPRICE`, `WCLPRICE`

### MEDPRICE — Median Price

`talib.MEDPRICE(high, low)` → ndarray

Median Price: the midpoint of each bar's high and low. A price-transform overlay.

| | |
| :-- | :-- |
| Inputs | `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) |
| Outputs | `outReal` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: overlay |

**Formula.** MEDPRICE_i = (High_i + Low_i) / 2

**See also.** `MIDPRICE`, `AVGPRICE`, `TYPPRICE`, `WCLPRICE`

### TYPPRICE — Typical Price

`talib.TYPPRICE(high, low, close)` → ndarray

Typical Price: the average of the high, low, and close of each bar. A single representative price per period.

| | |
| :-- | :-- |
| Inputs | `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outReal` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: overlay |

**Formula.** out[i] = (High[i] + Low[i] + Close[i]) / 3

**See also.** `MEDPRICE`, `WCLPRICE`, `AVGPRICE`

### WCLPRICE — Weighted Close Price

`talib.WCLPRICE(high, low, close)` → ndarray

Weighted Close Price: a per-bar price average giving the close double weight relative to high and low.

| | |
| :-- | :-- |
| Inputs | `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outReal` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: overlay |

**Formula.** WCLPRICE = High + Low + 2·Close4

**See also.** `TYPPRICE`, `MEDPRICE`, `AVGPRICE`
