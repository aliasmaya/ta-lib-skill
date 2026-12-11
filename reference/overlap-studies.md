# Overlap Studies — 39 functions

Indicators drawn **on the price axis**: moving averages, bands, channels, stops. Inputs are price fields; outputs share the price scale (`ct` Overlap Input except for bands).

Source: <https://ta-lib.org/functions/#overlap-studies> · Python: `talib.<NAME>`

## Index

| Function | Summary | Inputs | Outputs | Stability | Version |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [ACCBANDS](#accbands) | Acceleration Bands: three overlap lines around price. The middle band is an SMA of the close; the upper/… | high, low, close | 3 | start-indep. | 0.5.0 |
| [ALLIGATOR](#alligator) | Bill Williams' Alligator (*Trading Chaos*, 1995): three smoothed moving averages of the median price. Th… | high, low | 3 | unstable | 0.8.4 |
| [ALMA](#alma) | Arnaud Legoux Moving Average: the last N inputs weighted by a Gaussian whose peak sits a fraction `offse… | real | 1 | start-indep. | 0.8.3 |
| [BBANDS](#bbands) | Bollinger Bands: a moving-average middle band with upper and lower bands offset by a multiple of the sta… | real | 3 | MA-type | 0.4.0 |
| [CE](#ce) | Le Beau's Chandelier Exit, a two-line volatility stop. The highest high of the window is offset down, an… | high, low, close | 2 | unstable | 0.8.4 |
| [CKSP](#cksp) | Chande and Kroll's two-line volatility stop. The highest high is offset down, and the lowest low up, by… | high, low, close | 2 | unstable | 0.8.3 |
| [CPR](#cpr) | Central Pivot Range: a central pivot and two lines straddling it, computed from the previous bar's high,… | high, low, close | 3 | start-indep. | 0.8.4 |
| [DEMA](#dema) | Double Exponential Moving Average: an EMA combined with an EMA-of-EMA to reduce lag versus a plain EMA.… | real | 1 | unstable | 0.4.0 |
| [DONCHIAN](#donchian) | Donchian Channels: three overlap lines built from rolling price extrema. The upper band is the highest h… | high, low | 3 | start-indep. | 0.8.1 |
| [EMA](#ema) | Exponential moving average that weights recent prices more heavily via a recursive smoothing factor. A c… | real | 1 | unstable | 0.4.0 |
| [FRAMA](#frama) | Fractal Adaptive Moving Average (John Ehlers): an EMA whose smoothing factor adapts each bar to the frac… | high, low | 1 | unstable | 0.8.3 |
| [HMA](#hma) | Hull Moving Average, published by Alan Hull in 2005: a moving average built to track price with far less… | real | 1 | start-indep. | 0.8.1 |
| [HT_TRENDLINE](#ht_trendline) | Ehlers' Hilbert Transform Instantaneous Trendline: a smoothed, low-lag overlay whose averaging window ad… | real | 1 | unstable | 0.4.0 |
| [ICHIMOKU](#ichimoku) | Ichimoku Kinko Hyo, "one glance equilibrium chart": four lines built from highs and lows alone. Goichi H… | high, low | 4 | start-indep. | 0.8.3 |
| [KAMA](#kama) | Kaufman Adaptive Moving Average: an EMA whose smoothing factor adapts each bar to an efficiency ratio (d… | real | 1 | unstable | 0.4.0 |
| [KC](#kc) | Keltner Channels: three overlap lines around price. The centre line is an exponential moving average of… | high, low, close | 3 | unstable | 0.8.1 |
| [MA](#ma) | Generic moving-average dispatcher that forwards the job to the MA implementation selected by optInMAType… | real | 1 | MA-type | 0.4.0 |
| [MAENV](#maenv) | Moving Average Envelope: a moving average with one band a fixed percentage above it and one a fixed perc… | real | 3 | MA-type | 0.8.4 |
| [MAMA](#mama) | MESA Adaptive Moving Average: an adaptive EMA whose smoothing factor is driven by the dominant-cycle pha… | real | 2 | unstable | 0.4.0 |
| [MAVP](#mavp) | Moving average whose period varies per bar, driven by a companion period series. For each bar it compute… | real, periods | 1 | MA-type | 0.4.0 |
| [MCGD](#mcgd) | McGinley Dynamic (John R. McGinley, Jr.): a moving average whose speed adjusts to the market. Each bar c… | real | 1 | unstable | 0.8.3 |
| [MIDPOINT](#midpoint) | Midpoint over a period: the average of the highest and lowest input values within the lookback window. A… | real | 1 | start-indep. | 0.4.0 |
| [MIDPRICE](#midprice) | Midpoint of the price range over a rolling window: the average of the highest high and lowest low across… | high, low | 1 | start-indep. | 0.4.0 |
| [RMA](#rma) | Wilder's smoothed moving average: an exponential average whose smoothing factor is the reciprocal of the… | real | 1 | unstable | 0.8.1 |
| [SAR](#sar) | Wilder's Parabolic SAR (Stop And Reverse): a trailing stop/reverse level that accelerates toward price v… | high, low | 1 | path-dep. | 0.4.0 |
| [SAREXT](#sarext) | Extended Parabolic SAR (stop and reverse) giving the caller full control over the initial state and sepa… | high, low | 1 | path-dep. | 0.4.0 |
| [SMA](#sma) | Simple Moving Average: the unweighted arithmetic mean of the last N input values. Used to smooth a serie… | real | 1 | start-indep. | 0.4.0 |
| [SSF](#ssf) | John Ehlers' SuperSmoother: a two-pole low-pass smoother with a zero at Nyquist, which he recommends for… | real | 1 | unstable | 0.8.4 |
| [SUPERTREND](#supertrend) | An ATR-scaled trailing band that follows price on one side at a time and flips to the other side when th… | high, low, close | 2 | path-dep. | 0.8.1 |
| [SWAK_BUTTER](#swak_butter) | The Butterworth row of John Ehlers' Swiss Army Knife filter: the Gaussian row's double real pole with tw… | real | 1 | unstable | 0.8.3 |
| [SWAK_GAUSS](#swak_gauss) | The Gaussian row of John Ehlers' Swiss Army Knife filter: a two-pole low-pass smoother whose impulse res… | real | 1 | unstable | 0.8.3 |
| [T3](#t3) | Tillson's T3: a low-lag moving average built from six chained EMAs, combined via volume-factor-weighted… | real | 1 | unstable | 0.4.0 |
| [TEMA](#tema) | Triple Exponential Moving Average: a smoothed price overlay built from three successively-applied EMAs t… | real | 1 | unstable | 0.4.0 |
| [TRIMA](#trima) | Triangular Moving Average: a double-smoothed moving average that weights prices toward the middle of the… | real | 1 | start-indep. | 0.4.0 |
| [VIDYA](#vidya) | Variable Index Dynamic Average (Tushar Chande): an EMA whose smoothing factor is scaled every bar by the… | real | 1 | unstable | 0.8.3 |
| [VWMA](#vwma) | Volume Weighted Moving Average: the mean price over a trailing window of `optInTimePeriod` bars, each ba… | real, volume | 1 | start-indep. | 0.8.1 |
| [WMA](#wma) | Linearly weighted moving average: each of the last N prices is weighted by its position, oldest getting… | real | 1 | start-indep. | 0.4.0 |
| [ZIGZAG](#zigzag) | The percent-filter swing line. A leg runs from the last confirmed pivot to the most extreme price since… | high, low | 3 | path-dep. | 0.8.3 |
| [ZLEMA](#zlema) | Zero-Lag Exponential Moving Average: an `EMA` applied not to price but to a de-lagged series that extrap… | real | 1 | unstable | 0.8.1 |

\* not yet in ta-lib-python 0.8.4.

## Details

### ACCBANDS — Acceleration Bands

`talib.ACCBANDS(high, low, close, timeperiod=20)` → tuple[3] of ndarray

> Stub caveat: talib/_ta_lib.pyi declares 1 output(s); the compiled C library declares 3 (upper, middle and lower bands). The C definition wins.

Acceleration Bands: three overlap lines around price. The middle band is an SMA of the close; the upper/lower bands are SMAs of the high/low scaled by an intraday-range factor.

| | |
| :-- | :-- |
| Inputs | `inHigh` (positive, zero) · `inLow` (positive, zero) · `inClose` (positive, zero) |
| Outputs | `outRealUpperBand` · `outRealMiddleBand` · `outRealLowerBand` |
| `optInTimePeriod` → `timeperiod` | integer, default 20, 2–100000 — SMA smoothing period for all three bands |
| Stability | Start-Independent |
| Version | TA-Lib 0.5.0 · flags: overlay |

**Formula.** factor = 4*(H-L)/(H+L) upperRaw = H*(1+factor), lowerRaw = L*(1-factor) Upper = SMA(upperRaw, N), Middle = SMA(Close, N), Lower = SMA(lowerRaw, N)

**Watch out.**
- **The input is assumed positive or zero.** A bar whose high and low cancel, with the low below zero and the high above, adds its raw high and low to the bands in place of the scaled terms, and one that nearly cancels sends the bands far out. No error is returned.

**See also.** `SMA`, `BBANDS`

### ALLIGATOR — Williams Alligator

`talib.ALLIGATOR(high, low, jawperiod=13, jawshift=8, teethperiod=8, teethshift=5, lipsperiod=5, lipsshift=3)` → tuple[3] of ndarray

Bill Williams' Alligator (*Trading Chaos*, 1995): three smoothed moving averages of the median price. The Jaw, Teeth and Lips are each drawn a few bars ahead of the bar that computed it. When the three lines are intertwined the alligator sleeps and the market has no trend; when they fan out in order, Lips above Teeth above Jaw or the reverse, it is feeding and a trend is under way. Price crossing back into the lines is read as the trend tiring. The Alligator is a leg of Williams' Profitunity system, alongside the Awesome Oscillator (`AO`) and the Accelerator/Decelerator (`AC`).

| | |
| :-- | :-- |
| Inputs | `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) |
| Outputs | `outJaw` · `outTeeth` · `outLips` |
| `optInJawPeriod` → `jawperiod` | integer, default 13, 1–100000 — Number of bars in the jaw's smoothed moving average. |
| `optInJawShift` → `jawshift` | integer, default 8, 0–100000 — Bars ahead of the computing bar at which a chart draws the jaw. |
| `optInTeethPeriod` → `teethperiod` | integer, default 8, 1–100000 — Number of bars in the teeth's smoothed moving average. |
| `optInTeethShift` → `teethshift` | integer, default 5, 0–100000 — Bars ahead of the computing bar at which a chart draws the teeth. |
| `optInLipsPeriod` → `lipsperiod` | integer, default 5, 1–100000 — Number of bars in the lips' smoothed moving average. |
| `optInLipsShift` → `lipsshift` | integer, default 3, 0–100000 — Bars ahead of the computing bar at which a chart draws the lips. |
| Stability | Initial Unstable Period (Inherited from RMA, which ALLIGATOR computes internally; tunable via RMA's unstable period.) |
| Version | TA-Lib 0.8.4 · flags: overlay, shift |

**Formula.** median_t = ( high_t + low_t ) / 2 ; Jaw_t = SMMA(median, jawPeriod)_t ; Teeth_t = SMMA(median, teethPeriod)_t ; Lips_t = SMMA(median, lipsPeriod)_t SMMA is Wilder's smoothed moving average (`RMA`): seeded with the simple average of its first `n` values, then SMMA_t = SMMA_t−1 + ( x_t − SMMA_t−1 ) / n.

**Watch out.**
- Each line is `TA_RMA` of `TA_MEDPRICE` over its own period. Williams draws the lines ahead of price; that is a display shift: `TA_ALLIGATOR_DisplayShift` reports each line's shift, and it changes nothing about the values, the lookback or the returned range. Every output is written at the bar that computed it, so the last `shift` values of a line are the part a chart draws past the last bar.
- All three lines start at the bar of the longest period, and each shorter line seeds over the bars its own lookback reaches back from there, not at the first bar of the series. A chart that seeds every line at the first bar draws different short lines until the seed has decayed; setting the `RMA` unstable period closes the gap.

**See also.** `RMA`, `MEDPRICE`, `AO`, `AC`, `ICHIMOKU`

### ALMA — Arnaud Legoux Moving Average

`talib.ALMA(real, timeperiod=9, sigma=6.0, offset=0.85)` → ndarray

Arnaud Legoux Moving Average: the last N inputs weighted by a Gaussian whose peak sits a fraction `offset` of the way from the oldest to the newest bar. Moving the offset toward 1 puts the peak on recent bars and cuts the lag; moving it toward 0 puts the peak on old bars and lags most. Smoothing is greatest with the peak mid-window, near 0.5. Sigma sets the width: the Gaussian's standard deviation is `N / sigma` bars, so a larger sigma concentrates the weight around the peak and smooths less. The weights are non-negative and sum to one, so the line stays within the range of its window, up to rounding. At the default shape and a period of 5 or more, it lags about half as much as an `SMA` of the same period and passes about twice its noise.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 9, 1–100000 — Number of bars in the window |
| `optInSigma` → `sigma` | real, default 6, ≥ 0.01 — Divides the period to give the Gaussian's width in bars |
| `optInOffset` → `offset` | real, default 0.85, 0–1 — Position of the peak weight, 0 at the oldest bar and 1 at the newest |
| Stability | Start-Independent |
| Version | TA-Lib 0.8.3 · flags: overlay, transcendental, period-1 identity |

**Formula.** N = optInTimePeriod, m = floor( offset * (N-1) ), s = N / sigma g[j] = exp( -(j-m)² / (2 s²) ), j = 0 .. N-1, j = 0 the oldest bar of the window ALMA[t] = sum_j ( g[j] / sum_k g[k] ) * x[t-N+1+j] The first output is at bar N-1.

**Watch out.**
- The peak is floored to a whole bar, as in the authors' code. At periods below about 5 this puts it on an older bar: at period 2 the line is almost entirely the previous bar.
- `TA_MAType_ALMA` runs this function at the default sigma and offset, so the line in `MA` and every function taking an MAType has the lag and noise stated above.
- The published paper's summary formula uses a different parameterisation; this is the form of the authors' own implementation.

**See also.** `WMA`, `SMA`, `TRIMA`, `HMA`

### BBANDS — Bollinger Bands

`talib.BBANDS(real, timeperiod=20, nbdevup=2, nbdevdn=2, matype=MA_Type.SMA)` → tuple[3] of ndarray

Bollinger Bands: a moving-average middle band with upper and lower bands offset by a multiple of the standard deviation. Used to gauge relative price volatility.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outRealUpperBand` · `outRealMiddleBand` · `outRealLowerBand` |
| `optInTimePeriod` → `timeperiod` | integer, default 20, 2–10000 — Periods for the MA and standard deviation |
| `optInNbDevUp` → `nbdevup` | real, default 2, any real — Standard-deviation multiplier for the upper band |
| `optInNbDevDn` → `nbdevdn` | real, default 2, any real — Standard-deviation multiplier for the lower band |
| `optInMAType` → `matype` | MAType, default SMA (0), any MAType — Moving-average type for the middle band |
| Stability | Depends on MA Type (This function's default, SMA, is start-independent.) |
| Version | TA-Lib 0.4.0 · flags: overlay |

**Formula** (typeset at <https://ta-lib.org/functions/bbands.html>):

```text
$$
\begin{aligned}
\text{middle}_t &= \operatorname{MA}(X, n, \text{matype})_t \
\sigma_t &= \operatorname{STDDEV}(X, n)_t \
\text{upper}_t &= \text{middle}_t + k_{\text{up}}\,\sigma_t \
\text{lower}_t &= \text{middle}_t - k_{\text{dn}}\,\sigma_t
\end{aligned}
$$

where $X$ is the input series, $n$ the period, $\text{matype}$ the moving-average type,
and $k_{\text{up}}$, $k_{\text{dn}}$ the upper and lower deviation multipliers.
```

**Watch out.**
- The defaults reproduce Bollinger's original definition: a 20-period SMA middle band with k_up = k_dn = 2. Any other matype is a TA-Lib generalisation.
- matype sets where the envelope is centred; n and k set how wide it is. The two are independent — σ depends only on the price window, so changing the middle band re-centres the bands without resizing them.

**See also.** `MA`, `STDDEV`, `SMA`

### CE — Chandelier Exit

`talib.CE(high, low, close, timeperiod=22, multiplier=3.0)` → tuple[2] of ndarray

Le Beau's Chandelier Exit, a two-line volatility stop. The highest high of the window is offset down, and the lowest low up, by a multiple of the Average True Range, so each line hangs from the recent extreme at a distance that widens as the true range grows. The long line is the exit for a long position and hangs below the recent highs; the short line is the mirror for a short position, above the recent lows.

| | |
| :-- | :-- |
| Inputs | `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outRealLong` · `outRealShort` |
| `optInTimePeriod` → `timeperiod` | integer, default 22, 2–100000 — Window of the highest high and lowest low, and smoothing period of the Average True Range |
| `optInMultiplier` → `multiplier` | real, default 3, ≥ 0 — Multiplier applied to the Average True Range to offset the lines |
| Stability | Initial Unstable Period (Inherited from ATR, which CE computes internally; tunable via ATR's unstable period.) |
| Version | TA-Lib 0.8.4 · flags: overlay |

**Formula.** Long = MAX(High, TimePeriod) - Multiplier * ATR(TimePeriod) Short = MIN(Low, TimePeriod) + Multiplier * ATR(TimePeriod)

**Watch out.**
- The extremes are taken over the last TimePeriod bars. Le Beau anchors the highest high at the entry of the trade, which a function over a price series cannot know; the rolling window is what charting platforms plot under this name.
- The Average True Range is this library's, whose first value is the average of the first full period of true ranges that have a previous close. Platforms that start the true range on the very first bar give slightly different values on early bars; the difference decays as the average warms up.
- Both lines are emitted on every bar, each from the highs or the lows. A popular variant takes the extremes of the closes and keeps a single stop that only moves toward price until the trend flips; that variant is not this function.
- Neither line is always on its side of the other: with a small multiplier the long line sits above the short one.
- Both lines inherit the Average True Range's warm-up, so a caller who wants them converged sets `TA_FUNC_UNST_ATR`, exactly as when calling that function directly.
- The two lines are the Chande Kroll Stop with a stop period of 1, `outRealLong` being CKSP's `outHighStop`.

**See also.** `ATR`, `MAX`, `MIN`, `CKSP`, `SUPERTREND`, `KC`, `SAR`

### CKSP — Chande Kroll Stop

`talib.CKSP(high, low, close, timeperiod=10, multiplier=1.0, stopperiod=9)` → tuple[2] of ndarray

Chande and Kroll's two-line volatility stop. The highest high is offset down, and the lowest low up, by a multiple of the Average True Range, and each line then takes the extreme of its own recent values, so it moves only when a new extreme enters the stop window or an old one leaves it. Price above both lines reads as an uptrend and price below both as a downtrend.

| | |
| :-- | :-- |
| Inputs | `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outHighStop` · `outLowStop` |
| `optInTimePeriod` → `timeperiod` | integer, default 10, 2–100000 — Window of the highest high and lowest low, and smoothing period of the Average True Range |
| `optInMultiplier` → `multiplier` | real, default 1, ≥ 0 — Multiplier applied to the Average True Range to offset the first stops |
| `optInStopPeriod` → `stopperiod` | integer, default 9, 1–100000 — Window over which each first stop takes its extreme |
| Stability | Initial Unstable Period (Inherited from ATR, which CKSP computes internally; tunable via ATR's unstable period.) |
| Version | TA-Lib 0.8.3 · flags: overlay |

**Formula.** FirstHighStop = MAX(High, TimePeriod) - Multiplier * ATR(TimePeriod) FirstLowStop = MIN(Low, TimePeriod) + Multiplier * ATR(TimePeriod) HighStop = MAX(FirstHighStop, StopPeriod) LowStop = MIN(FirstLowStop, StopPeriod)

**Watch out.**
- The two lines are named for how they are built, not for the position they protect, because published implementations give "long stop" and "short stop" to opposite lines. `outHighStop` is the line most platforms plot as the short stop, `outLowStop` the one they plot as the long stop.
- Neither line is always above the other: a large multiplier pushes the high line below the low one.
- The Average True Range is this library's, whose first value is the average of the first full period of true ranges that have a previous close. Platforms that start the true range on the very first bar give slightly different values on early bars; the difference decays as the average warms up.
- The book's own settings are reported as a multiplier of 3 and a stop period of 20; the defaults here are the ones charting platforms ship.
- A stop period of 1 leaves the first stops unchanged, which is the Chandelier Exit on both sides.
- Both lines inherit the Average True Range's warm-up, so a caller who wants them converged sets `TA_FUNC_UNST_ATR`, exactly as when calling that function directly.

**See also.** `ATR`, `MAX`, `MIN`, `SUPERTREND`, `KC`, `DONCHIAN`

### CPR — Central Pivot Range

`talib.CPR(high, low, close)` → tuple[3] of ndarray

Central Pivot Range: a central pivot and two lines straddling it, computed from the previous bar's high, low and close and held for the current bar. The distance between the outer lines is the reading: an unusually narrow range tends to precede a trending bar, an unusually wide one a rangebound bar.

| | |
| :-- | :-- |
| Inputs | `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outRealUpperBand` · `outRealMiddleBand` · `outRealLowerBand` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.8.4 · flags: overlay |

**Formula** (typeset at <https://ta-lib.org/functions/cpr.html>):

```text
With $H$, $L$ and $C$ the high, low and close of the previous bar:

$$
\begin{aligned}
P &= \frac{H + L + C}{3} \
BC &= \frac{H + L}{2} \
TC &= (P - BC) + P \
\text{Upper} &= \max(TC, BC) \
\text{Middle} &= P \
\text{Lower} &= \min(TC, BC)
\end{aligned}
$$
```

**Watch out.**
- The levels come from the previous bar, so the bars fed in set the period of the range: daily bars give the daily range drawn over an intraday session, weekly bars the weekly one.
- The two outer lines are the midpoint of the previous bar's high and low, and that midpoint mirrored across the pivot. The mirrored line is the higher one when the previous close is above the midpoint and the lower one when it is below, so the outputs are ordered at every bar: the upper output is always the higher line. Ochoa labels the levels the same way.
- The first bar produces no value because it has no previous bar.

**See also.** `TYPPRICE`, `MEDPRICE`, `DONCHIAN`

### DEMA — Double Exponential Moving Average

`talib.DEMA(real, timeperiod=30)` → ndarray

Double Exponential Moving Average: an EMA combined with an EMA-of-EMA to reduce lag versus a plain EMA. Overlap Studies overlay on price.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 30, 1–100000 — Smoothing period for both EMA passes |
| Stability | Initial Unstable Period (Inherited from EMA, which DEMA computes internally; tunable via EMA's unstable period.) |
| Version | TA-Lib 0.4.0 · flags: overlay, period-1 identity |

**Formula.** EMA1 = EMA(inReal, period); EMA2 = EMA(EMA1, period); DEMA = 2*EMA1 - EMA2

**Watch out.**
- A period of 1 performs no smoothing: the output is a copy of the input. Allowed since 0.6.5 (issues #48/#59).

**See also.** `EMA`, `TEMA`, `MA`

### DONCHIAN — Donchian Channels

`talib.DONCHIAN(high, low, timeperiod=20)` → tuple[3] of ndarray

Donchian Channels: three overlap lines built from rolling price extrema. The upper band is the highest high and the lower band the lowest low over the period; the middle line is their midpoint. Richard Donchian's original four-week rule — generally credited as the first published systematic trend-following system — buys a break above the high of the preceding weeks and sells a break below their low.

| | |
| :-- | :-- |
| Inputs | `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) |
| Outputs | `outRealUpperBand` · `outRealMiddleBand` · `outRealLowerBand` |
| `optInTimePeriod` → `timeperiod` | integer, default 20, 2–100000 — Number of bars in the extrema window |
| Stability | Start-Independent |
| Version | TA-Lib 0.8.1 · flags: overlay |

**Formula.** Window = the optInTimePeriod bars ending at the current bar Upper = Highest High of Window Lower = Lowest Low of Window Middle = (Upper + Lower) / 2

**Watch out.**
- The window includes the current bar, matching TradingView (`ta.highest`/`ta.lowest`), NinjaTrader, ta4j, pandas-ta and every other library that ships Donchian Channels.
- A breakout rule compares the current bar against the **previous** bar's band — `High[t] > Upper[t-1]` — which is where the one-bar offset belongs. Reading `Upper[t]` against `High[t]` can never signal, because `High[t]` is inside the window that produced it.
- Upper, Middle and Lower are bit-identical to `MAX(high, N)`, `MIDPRICE(N)` and `MIN(low, N)`. DONCHIAN computes all three in one pass under the name users look for.
- The middle line is the channel midpoint, not a moving average of price.
- No smoothing or recursion is involved, so there is no unstable period: outputs are exact from the first bar.

**See also.** `MAX`, `MIN`, `MIDPRICE`, `KC`

### EMA — Exponential Moving Average

`talib.EMA(real, timeperiod=30)` → ndarray

Exponential moving average that weights recent prices more heavily via a recursive smoothing factor. A core building block seeding or composing many other indicators. Reacts faster than SMA; price above/below EMA suggests up/down trend.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 30, 1–100000 — Number of bars in the average; sets smoothing k = 2/(period+1) |
| Stability | Initial Unstable Period |
| Version | TA-Lib 0.4.0 · flags: overlay, period-1 identity |

**Formula.** k = 2 / (period + 1); EMA_t = (price_t - EMA_t-1) * k + EMA_t-1. Seed: EMA = SMA of first `period` bars; under the EMA variation `FIRST_BAR_SEED`, EMA = the price at bar 0, stepped from bar 1.

**Watch out.**
- A period of 1 performs no smoothing: the output is a copy of the input. Allowed since 0.6.5 (issues #48/#59).

**See also.** `SMA`, `DEMA`, `TEMA`, `MA`, `MACD`, `T3`

### FRAMA — Fractal Adaptive Moving Average

`talib.FRAMA(high, low, timeperiod=16)` → ndarray

Fractal Adaptive Moving Average (John Ehlers): an EMA whose smoothing factor adapts each bar to the fractal dimension of the window, estimated from the high-low ranges of the window and of its two halves. A straight run gives dimension 1 and the output follows the price; dense congestion gives dimension 2 and very slow smoothing.

| | |
| :-- | :-- |
| Inputs | `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 16, 2–100000 — Number of bars in the window, split into two equal halves |
| Stability | Initial Unstable Period |
| Version | TA-Lib 0.8.3 · flags: overlay, transcendental |

**Formula.** P[t] = (High[t] + Low[t]) / 2 R1 = range of the newer half, R2 = range of the older half, R = range of the whole window D = 1 + log2((R1 + R2) / R) alpha = exp(-4.6 * (D - 1)), at most 1; alpha = 1 when R1 or R2 is 0 FRAMA[t] = alpha * P[t] + (1 - alpha) * FRAMA[t-1], seeded with P on the bar before the first output

**Watch out.**
- Where either half of the window is flat, alpha is 1 and the output is the price; Ehlers' listing keeps the previous bar's dimension there instead.
- The period must be even; an odd period is rejected.

**See also.** `KAMA`, `MAMA`, `MEDPRICE`

### HMA — Hull Moving Average

`talib.HMA(real, timeperiod=20)` → ndarray

Hull Moving Average, published by Alan Hull in 2005: a moving average built to track price with far less lag than an `SMA`, `WMA` or `EMA` of the same length while staying smooth. It first removes lag by doubling a half-period `WMA` and subtracting the full-period one — extrapolating the average toward current price — then smooths that de-lagged series with a final WMA over the square root of the period. HMA is also selectable as a moving-average type (`TA_MAType_HMA`) wherever an `optInMAType` parameter is accepted (`MA`, `BBANDS`, `STOCH`, `MACDEXT`, ...).

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 20, 1–100000 — Number of bars in the full-period WMA; the half and square-root periods derive from it |
| Stability | Start-Independent |
| Version | TA-Lib 0.8.1 · flags: overlay, period-1 identity |

**Formula.** HMA(n) = WMA( 2 * WMA(price, Integer(n/2)) - WMA(price, n), Integer(SquareRoot(n)) ) All three averages are the standard linearly-weighted moving average (TA-Lib's WMA). Every output is a closed-form weighted sum of the input window: there is no seeding, no recursion, hence no unstable period.

**Watch out.**
- The two derived periods `n/2` and `sqrt(n)` are **truncated** to integers, exactly as in Alan Hull's own statement of the formula (`Integer()`); Tulip Indicators and pandas-ta do the same. Some other published descriptions round to nearest instead, which changes both the values and, for the square root, the lookback — a visibly different line, not a tolerance-level difference. TA-Lib follows the author.
- The default period of 20 is Alan Hull's own default. It is also a period on which the truncate and round-to-nearest conventions coincide (20/2 is exact; sqrt(20) = 4.47 truncates and rounds to 4), so at the default a charting platform using the other convention still lands on TA-Lib's values.
- A period of 1 performs no smoothing: the output is a copy of the input.

**See also.** `WMA`, `MA`, `SMA`, `EMA`

### HT_TRENDLINE — Hilbert Transform - Instantaneous Trendline

`talib.HT_TRENDLINE(real)` → ndarray

Ehlers' Hilbert Transform Instantaneous Trendline: a smoothed, low-lag overlay whose averaging window adapts to the dominant cycle period measured via Hilbert-transform quadrature (I/Q) analysis of price.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outReal` |
| Parameters | none |
| Stability | Initial Unstable Period |
| Version | TA-Lib 0.4.0 · flags: overlay, transcendental |

**See also.** `HT_DCPERIOD`, `HT_PHASOR`, `MAMA`, `WMA`

### ICHIMOKU — Ichimoku Kinko Hyo

`talib.ICHIMOKU(high, low, tenkanperiod=9, kijunperiod=26, senkoubperiod=52)` → tuple[4] of ndarray

Ichimoku Kinko Hyo, "one glance equilibrium chart": four lines built from highs and lows alone. Goichi Hosoda's reading is that a market's balance is visible without any smoothing — each line is the midpoint of a window, the mean of its highest high and its lowest low, so it marks the level at which that stretch of trading was evenly divided. The conversion line turns fastest, the base line is the reference, and the two leading spans are drawn ahead of price, where the band between them is read as support or resistance before it is reached.

| | |
| :-- | :-- |
| Inputs | `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) |
| Outputs | `outTenkanSen` · `outKijunSen` · `outSenkouSpanA` · `outSenkouSpanB` |
| `optInTenkanPeriod` → `tenkanperiod` | integer, default 9, 2–100000 — Period of the conversion line |
| `optInKijunPeriod` → `kijunperiod` | integer, default 26, 2–100000 — Period of the base line, and the forward shift of the two spans |
| `optInSenkouBPeriod` → `senkoubperiod` | integer, default 52, 2–100000 — Period of the second leading span |
| Stability | Start-Independent |
| Version | TA-Lib 0.8.3 · flags: overlay, shift |

**Formula.** MID(n) = ( highest high over n bars + lowest low over n bars ) / 2 Tenkan-sen = MID(tenkanPeriod) Kijun-sen = MID(kijunPeriod) Senkou Span A = ( Tenkan-sen + Kijun-sen ) / 2 Senkou Span B = MID(senkouBPeriod)

**Watch out.**
- Each line is `TA_MIDPRICE` over its own period, and Span A is `TA_MEDPRICE` of the Tenkan and Kijun lines: it halves two midpoints that are already rounded. Averaging the four extremes in one step is the same number in real arithmetic and can differ in the last bit.
- The two spans are drawn `kijunPeriod` bars ahead of the bar that computed them. That is a display shift: `TA_ICHIMOKU_DisplayShift` reports it, and it changes nothing about the values, the lookback or the returned range. Every output is written at the bar that computed it, so the last `kijunPeriod` span values are the cloud a chart draws past the last bar.
- Hosoda's 26 counts the current bar, which is a chart offset of 25. QuantConnect LEAN, pandas-ta and MetaTrader offset by 26, and that is what the display shift reports at the default periods; a caller who wants Hosoda's count draws the spans one bar earlier.
- The lookback is the longest of the three periods less one. Nothing orders the three, so any of them can be the longest.
- The Chikou span is the close drawn `kijunPeriod` bars back. It carries no computation and is not an output. Its usual signal, the close above the close `n` bars earlier, is `TA_MOM(close, n) > 0`.

**See also.** `MIDPRICE`, `MEDPRICE`, `SAR`, `BBANDS`

### KAMA — Kaufman Adaptive Moving Average

`talib.KAMA(real, timeperiod=30)` → ndarray

Kaufman Adaptive Moving Average: an EMA whose smoothing factor adapts each bar to an efficiency ratio (directional move vs. total volatility). Reacts fast in trends and smooths in ranging markets. Flat KAMA = non-trending/ranging market. KAMA tracking price closely = efficient trend.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 30, 1–100000 — Lookback window for the efficiency ratio |
| Stability | Initial Unstable Period |
| Version | TA-Lib 0.4.0 · flags: overlay, period-1 identity |

**Formula.** ER = |price[t] - price[t-period]| / sum(|price[i]-price[i-1]|, last period bars) SC = (ER*(2/3 - 2/31) + 2/31)² KAMA[t] = KAMA[t-1] + SC*(price[t] - KAMA[t-1])

**Watch out.**
- A period of 1 performs no smoothing: the output is a copy of the input, consistent with `MA(period=1)` for every MAType. (The natural KAMA math at period 1 would degenerate to a fixed-alpha EMA because the efficiency ratio is always 1, so the copy is made explicit.) Allowed since 0.6.5.
- The output never leaves the range of the prices it has seen.

**See also.** `MAMA`, `EMA`, `MA`

### KC — Keltner Channels

`talib.KC(high, low, close, timeperiod=20, atrperiod=10, nbdev=2)` → tuple[3] of ndarray

Keltner Channels: three overlap lines around price. The centre line is an exponential moving average of the typical price; the outer bands sit a multiple of the Average True Range above and below it. The band width tracks volatility, so the channel widens in fast markets and narrows in quiet ones.

| | |
| :-- | :-- |
| Inputs | `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outRealUpperBand` · `outRealMiddleBand` · `outRealLowerBand` |
| `optInTimePeriod` → `timeperiod` | integer, default 20, 2–100000 — Smoothing period of the typical price moving average |
| `optInATRPeriod` → `atrperiod` | integer, default 10, 1–100000 — Smoothing period of the Average True Range |
| `optInNbDev` → `nbdev` | real, default 2, any real — Multiplier applied to the Average True Range |
| Stability | Initial Unstable Period (Inherited from ATR and EMA, which KC computes internally; tunable via ATR and EMA's unstable period.) |
| Version | TA-Lib 0.8.1 · flags: overlay |

**Formula.** TP = (High + Low + Close) / 3 Middle = EMA(TP, N) Band = ATR(M) Upper = Middle + Deviations * Band Lower = Middle - Deviations * Band

**Watch out.**
- Several incompatible indicators are published under the name "Keltner Channel", disagreeing by percent rather than by rounding. This is the typical-price centre line with a Wilder-smoothed Average True Range band, the form implemented by TTR and ta4j.
- Chester Keltner's 1960 original smooths the typical price with a simple moving average and takes the band from the plain daily range; the widely charted modern variant centres on the close instead. Expect a visible difference against a package plotting either.
- TTR ties the Average True Range period to the centre line's period. Here the two are independent, so the band width can be tuned separately.
- The centre line and the band are separate recursions, each with its own warm-up. They are entered at their own lookbacks, so a caller who wants either one converged sets that function's unstable period — `TA_FUNC_UNST_EMA` for the centre line, `TA_FUNC_UNST_ATR` for the band.

**See also.** `EMA`, `ATR`, `TYPPRICE`, `BBANDS`, `ACCBANDS`

### MA — Moving average

`talib.MA(real, timeperiod=30, matype=MA_Type.SMA)` → ndarray

Generic moving-average dispatcher that forwards the job to the MA implementation selected by optInMAType. Single uniform interface over all TA-Lib moving averages.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 30, 1–10000 — Averaging window length |
| `optInMAType` → `matype` | MAType, default SMA (0), any MAType — Which moving-average algorithm to dispatch to |
| Stability | Depends on MA Type (This function's default, SMA, is start-independent.) |
| Version | TA-Lib 0.4.0 · flags: overlay, period-1 identity |

**Formula.** outReal = MA_of_type(optInMAType)(inReal, optInTimePeriod); default type = SMA

**Watch out.**
- A period of 1 performs no smoothing for every MAType: the output is a copy of the input.
- `TA_MAType_DISABLED` bypasses smoothing explicitly, for any period: the output is a copy of the input with a lookback of 0. Every function that takes an MAType parameter accepts it.
- `TA_MAType_DEFAULT` selects the documented default of the parameter it is passed to — SMA here, EMA for APO, PPO and PVO. Every function that takes an MAType parameter accepts it.

**See also.** `SMA`, `EMA`, `WMA`, `DEMA`, `TEMA`, `TRIMA`, `KAMA`, `MAMA`, `T3`, `HMA`, `ZLEMA`, `RMA`, `VIDYA`, `ALMA`, `SSF`

### MAENV — Moving Average Envelope

`talib.MAENV(real, timeperiod=20, percentup=10, percentdn=10, matype=MA_Type.SMA)` → tuple[3] of ndarray

Moving Average Envelope: a moving average with one band a fixed percentage above it and one a fixed percentage below. The bands keep a constant proportional distance from the average, so price reaching a band reads as stretched relative to its recent mean, and a move beyond one as unusual strength or weakness.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outRealUpperBand` · `outRealMiddleBand` · `outRealLowerBand` |
| `optInTimePeriod` → `timeperiod` | integer, default 20, 1–10000 — Periods of the moving average |
| `optInPercentUp` → `percentup` | real, default 10, any real — Percent of the moving average added to form the upper band |
| `optInPercentDn` → `percentdn` | real, default 10, any real — Percent of the moving average subtracted to form the lower band |
| `optInMAType` → `matype` | MAType, default SMA (0), any MAType — Moving-average type for the middle band |
| Stability | Depends on MA Type (This function's default, SMA, is start-independent.) |
| Version | TA-Lib 0.8.4 · flags: overlay |

**Formula** (typeset at <https://ta-lib.org/functions/maenv.html>):

```text
$$
\begin{aligned}
\text{middle}_t &= \operatorname{MA}(X, n, \text{matype})_t \
\text{upper}_t &= \text{middle}_t \left(1 + \frac{p_{\text{up}}}{100}\right) \
\text{lower}_t &= \text{middle}_t \left(1 - \frac{p_{\text{dn}}}{100}\right)
\end{aligned}
$$

where $X$ is the input series, $n$ the period, $\text{matype}$ the moving-average type,
and $p_{\text{up}}$, $p_{\text{dn}}$ the upper and lower percentages.
```

**Watch out.**
- The percentages are in percent: 10, not 0.1, places a band 10% from the moving average.
- Each band has its own percentage; the usual single-percentage envelope is the case where both are equal. A negative percentage puts its band on the other side of the average.
- Each band sits a percent of the moving average's own value away from it: where the average is 0 both bands equal it, and where it is negative the two bands trade places.
- A displaced envelope is a shift of the plot by a number of bars. The outputs are not displaced.

**See also.** `MA`, `BBANDS`, `KC`, `ACCBANDS`

### MAMA — MESA Adaptive Moving Average

`talib.MAMA(real, fastlimit=0.5, slowlimit=0.05)` → tuple[2] of ndarray

MESA Adaptive Moving Average: an adaptive EMA whose smoothing factor is driven by the dominant-cycle phase rate measured with a Hilbert transform. Emits two lines, MAMA and its slower follower FAMA. MAMA crossing above FAMA is bullish; crossing below is bearish.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outMAMA` · `outFAMA` |
| `optInFastLimit` → `fastlimit` | real, default 0.5, 0.01–0.99 — Upper bound on the adaptive smoothing factor |
| `optInSlowLimit` → `slowlimit` | real, default 0.05, 0.01–0.99 — Lower bound on the adaptive smoothing factor |
| Stability | Initial Unstable Period |
| Version | TA-Lib 0.4.0 · flags: overlay, transcendental |

**Formula.** phase = atan(Q1/I1) in degrees; deltaPhase = max(1, prevPhase - phase) alpha = max(fastLimit/deltaPhase, slowLimit) if deltaPhase>1 else fastLimit MAMA = alpha*price + (1-alpha)*MAMA_prev FAMA = (alpha/2)*MAMA + (1-alpha/2)*FAMA_prev

**See also.** `MA`, `WMA`, `HT_DCPERIOD`

### MAVP — Moving average with variable period

`talib.MAVP(real, periods, minperiod=2, maxperiod=30, matype=MA_Type.SMA)` → ndarray

Moving average whose period varies per bar, driven by a companion period series. For each bar it computes an MA of the selected type over the (clamped) period given by inPeriods.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) · `inPeriods` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInMinPeriod` → `minperiod` | integer, default 2, 1–10000 — Lower clamp for the per-bar period |
| `optInMaxPeriod` → `maxperiod` | integer, default 30, 1–10000 — Upper clamp for the per-bar period |
| `optInMAType` → `matype` | MAType, default SMA (0), any MAType — Moving-average type applied |
| Stability | Depends on MA Type (This function's default, SMA, is start-independent.) |
| Version | TA-Lib 0.4.0 · flags: overlay |

**Formula.** p_i = clamp((int)inPeriods[startIdx+i], optInMinPeriod, optInMaxPeriod); outReal[i] = MA(inReal, p_i, optInMAType) at bar startIdx+i

**Watch out.**
- Fractional per-bar periods are truncated to whole numbers before being clamped to the minimum and maximum period.
- Period values of 1 perform no smoothing (the bar's output equals its input); the minimum allowed period is 1 since 0.6.5.
- `optInMinPeriod` must not exceed `optInMaxPeriod`; a larger minimum is rejected.

**See also.** `MA`, `SMA`, `MAMA`, `T3`

### MCGD — McGinley Dynamic

`talib.MCGD(real, timeperiod=14)` → ndarray

McGinley Dynamic (John R. McGinley, Jr.): a moving average whose speed adjusts to the market. Each bar closes a fraction `1 / (N * (x/MD)^4)` of the gap to the price: less than `RMA`'s `1/N` while the price is above the line, more while it is below, so the line tracks falling prices faster than rising ones. McGinley suggests a period of about 60% of the simple moving average being emulated: a Dynamic of 12 to follow a 20-bar average.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 14, 2–100000 — The N of the step's denominator |
| Stability | Initial Unstable Period |
| Version | TA-Lib 0.8.3 · flags: overlay |

**Formula.** N = optInTimePeriod MD[0] = x[0] for i >= 1: MD[i] = MD[i-1] + ( x[i] - MD[i-1] ) / ( N * ( x[i] / MD[i-1] )^4 ) The first output is at bar N-1.

**Watch out.**
- Where the price is 0, or so small against the line that the step overflows, the step is undefined and the line keeps its previous value. A line at 0 stays at 0.
- Being recursive, an output depends on how much history precedes it. Close to the price the seed's influence decays by a factor of `1 - 1/N` per bar, as in `RMA`; the unstable period is how much of the warm-up to discard.
- The line is scale-equivariant but meant for positive prices: a series crossing zero sends it off to meaningless values, and a single bar far enough below the line can take the line to 0 or below it.
- Some implementations seed with the simple average of the first N bars. They agree with this one only once the seed's influence has decayed.
- Some implementations write the step's denominator as `0.6 * P * (x / MD)^4`. That is this function at a period of `0.6 * P`, when that is an integer.

**See also.** `RMA`, `EMA`, `KAMA`, `SMA`

### MIDPOINT — MidPoint over period

`talib.MIDPOINT(real, timeperiod=14)` → ndarray

Midpoint over a period: the average of the highest and lowest input values within the lookback window. A single-series overlap smoother (use MIDPRICE for separate high/low price bars).

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 14, 2–100000 — Lookback window length |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: overlay |

**Formula.** MIDPOINT = (Highest(inReal, period) + Lowest(inReal, period)) / 2

**See also.** `MIDPRICE`, `MAX`, `MIN`

### MIDPRICE — Midpoint Price over period

`talib.MIDPRICE(high, low, timeperiod=14)` → ndarray

Midpoint of the price range over a rolling window: the average of the highest high and lowest low across the last optInTimePeriod bars. An overlap-study line plotted on price.

| | |
| :-- | :-- |
| Inputs | `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 14, 2–100000 — Window length over which the high/low extremes are taken |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: overlay |

**Formula.** MIDPRICE = (Highest(High, N) + Lowest(Low, N)) / 2, over the N=optInTimePeriod bars ending at each index This is the Donchian Channel centerline: `DONCHIAN` emits this line as its middle output, alongside the two extrema.

**See also.** `MIDPOINT`, `MEDPRICE`

### RMA — Wilder's Smoothed Moving Average

`talib.RMA(real, timeperiod=30)` → ndarray

Wilder's smoothed moving average: an exponential average whose smoothing factor is the reciprocal of the period rather than the `2/(n+1)` of a classic EMA, seeded with a simple average of the first window. J. Welles Wilder Jr. introduced it in 1978 as the smoothing inside RSI, ATR and the directional-movement family; this exposes it as a moving average in its own right. Because the smoothing factor is smaller than an EMA's at the same period, RMA reacts more slowly and gives noticeably more weight to old data: it takes about twice the period to shed the influence of a bar. Read it as a slow trend line — direction and slope matter, individual crossings much less than on a faster average. RMA is also selectable as a moving-average type (`TA_MAType_RMA`) wherever an `optInMAType` parameter is accepted (`MA`, `BBANDS`, `STOCH`, `MACDEXT`, ...). It travels under five names for one object: RMA (TradingView, pandas-ta), SMMA (MetaTrader), Wilder's Smoothing or Wilder's Average (thinkorswim), `wilders` (Tulip), WilderMA (Wealth-Lab).

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 30, 1–100000 — Number of bars in the seed window, and the reciprocal of the smoothing factor |
| Stability | Initial Unstable Period |
| Version | TA-Lib 0.8.1 · flags: overlay, period-1 identity |

**Formula.** alpha = 1 / N, beta = 1 - alpha, N = optInTimePeriod seed at bar N-1: RMA = ( x[0] + x[1] + ... + x[N-1] ) / N for i >= N: RMA[i] = alpha * x[i] + beta * RMA[i-1]

**Watch out.**
- Wilder's own writing uses a period of 14, and pandas-ta defaults to 10. The default here is the one the rest of the moving-average family carries, so a call that swaps one MA for another keeps its period.
- The smoothing factor being `1/N` is sometimes quoted as "an RMA of N is an EMA of 2N-1". The factors really are identical, since `2/((2N-1)+1)` is `1/N`, but the two seed over different windows: the series differ through the warm-up and only converge as the seed's influence decays.
- `TA_RMA` over `TA_TRANGE` is `TA_ATR`, bit for bit. The recurrence is spelled here exactly as ATR spells it.
- The recurrence is the `alpha * x + (1 - alpha) * prev` form, which is TradingView Pine's `ta.rma` and pandas' `ewm(adjust=False)` kernel. Implementations that spell it `prev + (x - prev) * alpha` or `(prev * (N-1) + x) / N` are algebraically the same average and differ from this one only at the last bits.
- Being recursive, an output depends on how much history precedes it: the same bar computed from an earlier start differs while the seed still carries weight, and that difference decays by a factor of `1 - 1/N` per bar. The unstable period is how much of the warm-up to discard.

**See also.** `EMA`, `SMA`, `ATR`, `RSI`, `DEMA`

### SAR — Parabolic SAR

`talib.SAR(high, low, acceleration=0.02, maximum=0.2)` → ndarray

Wilder's Parabolic SAR (Stop And Reverse): a trailing stop/reverse level that accelerates toward price via an acceleration factor. Signals trend direction and trailing exit points. SAR below price = uptrend (long); SAR above price = downtrend (short). Price crossing SAR flips direction.

| | |
| :-- | :-- |
| Inputs | `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInAcceleration` → `acceleration` | real, default 0.02, ≥ 0 — Step added to the acceleration factor on each new extreme point |
| `optInMaximum` → `maximum` | real, default 0.2, ≥ 0 — Ceiling on the acceleration factor |
| Stability | Path-Dependent |
| Version | TA-Lib 0.4.0 · flags: overlay |

**Formula.** SAR_next = SAR + af * (EP - SAR) EP = extreme point (highest high in long / lowest low in short); af starts at Acceleration, += Acceleration each new EP, capped at Maximum. On penetration: reverse, SAR := prior EP, reset af = Acceleration. SAR clamped each bar so it does not penetrate the prior/current bar's range.

**Watch out.**
- Wilder left a few details open, so SAR values can differ between charting tools, mostly near the start of a series and on reversal bars. TA-Lib's choices:
- The first direction comes from Wilder's own Directional Movement on the first two bars (as in MINUS_DM): short if the low fell by more than the high rose, long otherwise.
- A bar that touches the SAR exactly counts as a reversal.
- Wilder's clamping rule is applied before checking for a reversal, so price must reach the clamped stop to trigger one.

**See also.** `SAREXT`, `MINUS_DM`, `PLUS_DM`

### SAREXT — Parabolic SAR - Extended

`talib.SAREXT(high, low, startvalue=0, offsetonreverse=0, accelerationinitlong=0.02, accelerationlong=0.02, accelerationmaxlong=0.2, accelerationinitshort=0.02, accelerationshort=0.02, accelerationmaxshort=0.2)` → ndarray

Extended Parabolic SAR (stop and reverse) giving the caller full control over the initial state and separate acceleration factors for long and short positions. Unlike SAR, it returns negative values while short so reversals are distinguishable. Sign flip of the output marks a trend reversal (positive=long stop, negative=short stop).

| | |
| :-- | :-- |
| Inputs | `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInStartValue` → `startvalue` | real, default 0, any real — Initial SAR/direction: 0 auto, >0 start long at value, <0 start short at -value |
| `optInOffsetOnReverse` → `offsetonreverse` | real, default 0, ≥ 0 — Fractional offset applied to the stop on each reversal |
| `optInAccelerationInitLong` → `accelerationinitlong` | real, default 0.02, ≥ 0 — Initial acceleration factor when long |
| `optInAccelerationLong` → `accelerationlong` | real, default 0.02, ≥ 0 — AF increment per new long extreme |
| `optInAccelerationMaxLong` → `accelerationmaxlong` | real, default 0.2, ≥ 0 — Cap on the long acceleration factor |
| `optInAccelerationInitShort` → `accelerationinitshort` | real, default 0.02, ≥ 0 — Initial acceleration factor when short |
| `optInAccelerationShort` → `accelerationshort` | real, default 0.02, ≥ 0 — AF increment per new short extreme |
| `optInAccelerationMaxShort` → `accelerationmaxshort` | real, default 0.2, ≥ 0 — Cap on the short acceleration factor |
| Stability | Path-Dependent |
| Version | TA-Lib 0.4.0 · flags: overlay |

**Formula.** SAR_next = SAR + AF*(EP - SAR), then clamped within the prior and current bar's range. On penetration, reverse: set SAR=EP (clamped), reset AF to its Init value, EP=extreme of the new direction. Output is +SAR when long, -SAR when short. On reversal an optional offset is applied: long->short SAR*(1+offset), short->long SAR*(1-offset).

**See also.** `SAR`, `MINUS_DM`

### SMA — Simple Moving Average

`talib.SMA(real, timeperiod=30)` → ndarray

Simple Moving Average: the unweighted arithmetic mean of the last N input values. Used to smooth a series.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 30, 1–100000 — Number of bars in the averaging window |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: overlay, period-1 identity |

**Formula.** SMA_t = (1/N) * sum_i=t-N+1^t inReal_i

**Watch out.**
- A period of 1 performs no smoothing: the output is a copy of the input. Allowed since 0.6.5 (issues #48/#59).

**See also.** `EMA`, `WMA`, `MA`, `DEMA`, `TEMA`

### SSF — Ehlers SuperSmoother Filter

`talib.SSF(real, timeperiod=10)` → ndarray

John Ehlers' SuperSmoother: a two-pole low-pass smoother with a zero at Nyquist, which he recommends for use instead of an EMA and builds most of his later indicators on. Read it as a smoothed price line with less lag than an EMA of comparable smoothness. Its DC gain is 1, so a flat market returns the price itself and the line sits on the chart with price. The critical period is the wavelength that divides the pass band from the reject band: cycles longer than it pass, shorter ones fall off at 12 dB per octave, and a two-bar alternation is removed entirely. The poles are a complex pair, which no EMA of an EMA, `SWAK_BUTTER` or `SWAK_GAUSS` can place.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 10, 1–10000 — Critical period: the wavelength that divides the pass band and the reject band |
| Stability | Initial Unstable Period |
| Version | TA-Lib 0.8.4 · flags: overlay, transcendental, period-1 identity |

**Formula.** ``` P = optInTimePeriod a1 = exp(-1.414 * 3.14159 / P) c2 = 2 * a1 * cos(1.414 * pi / P) c3 = -a1² c1 = 1 - c2 - c3 y[i] = c1 * (x[i] + x[i-1]) / 2 + c2 * y[i-1] + c3 * y[i-2] ``` The constants are Ehlers' own: `1.414` and `3.14159` in the radius, and a cosine he takes in degrees as `cos(1.414 * 180 / P)`. The first three bars of the history seed the filter with the price; the first output is a recursion step, at bar `max(P - 1, 3)`.

**Watch out.**
- A period of 1 performs no smoothing: the output is a copy of the input, consistent with `MA(period=1)` for every MAType.
- Ehlers' 2004 form averages no bars in the numerator (`c1 * x[i]`, no zero at Nyquist); he replaced it by 2013, and implementations still computing it differ from this function by up to a few percent.
- Implementations with an exact `sqrt(2)` and `pi` in place of Ehlers' constants differ from this function in about the fifth significant digit.

**See also.** `EMA`, `SWAK_BUTTER`, `SWAK_GAUSS`, `MA`

### SUPERTREND — SuperTrend

`talib.SUPERTREND(high, low, close, timeperiod=10, multiplier=3.0)` → tuple[2] of ndarray

An ATR-scaled trailing band that follows price on one side at a time and flips to the other side when the close breaks through it. The trend rides the lower band while it is up and the upper band while it is down, so the line is usually below price in an uptrend and above it in a downtrend, and the flip is the signal. Attributed to Olivier Seban.

| | |
| :-- | :-- |
| Inputs | `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outSupertrend` · `outTrend` |
| `optInTimePeriod` → `timeperiod` | integer, default 10, 2–100000 — Smoothing period of the Average True Range |
| `optInMultiplier` → `multiplier` | real, default 3, ≥ 0 — Multiplier applied to the Average True Range to set the band width |
| Stability | Path-Dependent (It also computes ATR internally, so ATR's unstable period governs how many leading values are discarded.) |
| Version | TA-Lib 0.8.1 · flags: overlay |

**Formula.** Median = (High + Low) / 2 BasicUpper = Median + Multiplier * ATR(TimePeriod) BasicLower = Median - Multiplier * ATR(TimePeriod) Upper = BasicUpper, when BasicUpper < previous Upper or previous Close > previous Upper; otherwise the previous Upper Lower = BasicLower, when BasicLower > previous Lower or previous Close < previous Lower; otherwise the previous Lower SuperTrend = Lower while the trend is up, until Close < Lower flips it down SuperTrend = Upper while the trend is down, until Close > Upper flips it up

**Watch out.**
- Both bands are carried forward on every bar, and the trend is decided against the current bar's band. This is the form Investopedia, TradingView and ta4j all describe. A second published form, from the AmiBroker script attributed to Seban, carries only the band the trend is riding and lets the other float free; the two agree on almost every bar and part company at a flip, where this form hands back a band it has been carrying all along and that one hands back a fresh value.
- The recurrence has no value before the first bar it can be computed on, so the trend is seeded up there and both bands take their unclamped value. Published implementations are split on that seed; this is ta4j's. The choice stays visible for as long as the first trend lasts, it never washes out on a series whose close never leaves the band, and it is why the same bar computed from a later start index can differ.
- The direction is reported as +1 for an uptrend and -1 for a downtrend, the sign every other signed output in this library uses for bullish. TradingView's built-in `ta.supertrend` returns the opposite signs for the same two states, and seeds the other way; a strategy ported from Pine has to swap them.
- The two carried bands are released by different conditions, so nothing keeps the lower one below the upper one. Where they cross, a flip leaves the line on the far side of the close, and within a single trend the line can widen away from price instead of tightening toward it. Both are ordinary consequences of the published formula, not a variation on it; they are simply not the guarantees the indicator is usually described as giving.
- A multiplier of zero is degenerate but defined: the two basic bands collapse onto the median price exactly. The carried bands do not collapse with them — each is still released by its own condition — so they coincide on some bars and differ on others, and the trend flips on most bars rather than on every one.
- The band inherits the Average True Range's warm-up, so a caller who wants it converged sets `TA_FUNC_UNST_ATR`, exactly as when calling that function directly.

**See also.** `ATR`, `MEDPRICE`, `SAR`, `SAREXT`, `KC`

### SWAK_BUTTER — Swiss Army Knife - Butterworth Filter

`talib.SWAK_BUTTER(real, timeperiod=20)` → ndarray

The Butterworth row of John Ehlers' Swiss Army Knife filter: the Gaussian row's double real pole with two zeros added at Nyquist, giving a two-pole low-pass that cuts the shortest cycles harder than the Gaussian does while keeping the same pole placement. Read it as a smoothed price line. Its DC gain is 1, so a flat market returns the price itself and the line sits on the chart with price. The two Nyquist zeros are what separate it from `TA_SWAK_GAUSS`: a bar-to-bar alternation, the fastest motion a sampled series can carry, is removed outright rather than merely attenuated, which is why the numerator weights three consecutive bars 1, 2, 1. The name keeps the `SWAK` prefix on purpose. This is the Swiss Army Knife's Butterworth row, not the Butterworth filters of Ehlers' separate article, and not the SuperSmoother, which is a third two-pole low-pass with complex poles.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 20, 2–10000 — Cutoff period; shorter keeps more of the fast motion, longer smooths harder and lags more |
| Stability | Initial Unstable Period |
| Version | TA-Lib 0.8.3 · flags: overlay, transcendental |

**Formula.** ``` w = 2 * pi / optInTimePeriod b2p = 2.415 * (1 - cos(w)) a2p = -b2p + sqrt(b2p² + 2 * b2p) c0 = a2p² / 4 a1 = 2 * (1 - a2p) a2 = -(1 - a2p)² y[i] = c0 * (x[i] + 2 * x[i-1] + x[i-2]) + a1 * y[i-1] + a2 * y[i-2] ``` The quarter in `c0` offsets the numerator's total weight of 4, which is what holds the DC gain at 1. The filter is seeded in the steady state of a constant input equal to its first bar: both input slots and both output slots start at that bar's value.

**Watch out.**
- Every term of the recurrence exists at the first bar, so there is no structural lookback and nothing is dropped from the front of the request. What the first bars carry is the seed, which decays rather than ending: set `TA_FUNC_UNST_SWAK_BUTTER` to discard bars until that transient is below whatever matters for the caller.
- The output may alias the input. This row reads `x[i-1]` and `x[i-2]`, which an aliased write would already have overwritten, so both are carried in locals and never re-read from the input array.

**See also.** `SWAK_GAUSS`, `EMA`, `MEDPRICE`

### SWAK_GAUSS — Swiss Army Knife - Gaussian Filter

`talib.SWAK_GAUSS(real, timeperiod=20)` → ndarray

The Gaussian row of John Ehlers' Swiss Army Knife filter: a two-pole low-pass smoother whose impulse response approximates a Gaussian, so it lags price without the overshoot a sharper filter leaves behind a turn. Read it as a smoothed price line. Its DC gain is 1, so a flat market returns the price itself and the line sits on the chart with price rather than oscillating around zero. The cutoff period sets how much is removed: cycles far shorter than it are attenuated smoothly, cycles far longer pass essentially untouched, and there is no band in between where the filter rings. The alpha is the one the Gaussian construction asks for, not the exponential-moving-average alpha. Ehlers notes that the same shape can be had by taking an EMA of an EMA, but that doing so "leaves the computation of the correct alpha to be a little nebulous", and gives these coefficients instead. `TA_EMA` cannot stand in: its alpha is `2/(n+1)` for whole `n`, and at a cutoff period of 20 this filter's alpha is 0.38217, which would ask for `n = 4.233`.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 20, 2–10000 — Cutoff period; shorter keeps more of the fast motion, longer smooths harder and lags more |
| Stability | Initial Unstable Period |
| Version | TA-Lib 0.8.3 · flags: overlay, transcendental |

**Formula.** ``` w = 2 * pi / optInTimePeriod b2p = 2.415 * (1 - cos(w)) a2p = -b2p + sqrt(b2p² + 2 * b2p) c0 = a2p² a1 = 2 * (1 - a2p) a2 = -(1 - a2p)² y[i] = c0 * x[i] + a1 * y[i-1] + a2 * y[i-2] ``` The filter is seeded in the steady state of a constant input equal to its first bar: both output slots start at that bar's value, which is what a gain-1 row answers for a constant.

**Watch out.**
- `SWAK` is the abbreviation the trading platforms use for this filter, and the suffix is Ehlers' own label for the row. The prefix is load-bearing rather than decorative: the Swiss Army Knife's Butterworth row keeps this same double real pole and adds two zeros at Nyquist, while the Gaussian paper contrasts it with the Butterworth filters of a separate article, and the SuperSmoother is a third two-pole low-pass with complex poles. A bare `GAUSS` would claim all of them.
- Every term of the recurrence exists at the first bar, so there is no structural lookback and nothing is dropped from the front of the request. What the first bars do carry is the seed, which decays rather than ending: set `TA_FUNC_UNST_SWAK_GAUSS` to discard bars until that transient is below whatever matters for the caller.
- The output may alias the input. This row's `b1` and `b2` are zero, so it never re-reads an earlier input slot that an aliased write would already have overwritten.

**See also.** `SWAK_BUTTER`, `EMA`, `MEDPRICE`

### T3 — Triple Exponential Moving Average

`talib.T3(real, timeperiod=5, vfactor=0.7)` → ndarray

Tillson's T3: a low-lag moving average built from six chained EMAs, combined via volume-factor-weighted coefficients. Not the same as EMA3, despite both being called "triple EMA".

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 5, 1–100000 — EMA period for each of the six stages |
| `optInVFactor` → `vfactor` | real, default 0.7, 0–1 — Volume factor weighting the coefficients (0 = plain triple EMA, higher = more DEMA-like sharpening) |
| Stability | Initial Unstable Period |
| Version | TA-Lib 0.4.0 · flags: overlay, period-1 identity |

**Formula.** k = 2/(period+1); e1=EMA(x), e2=EMA(e1), ... e6=EMA(e5) (six chained EMAs). v = vFactor: c1 = -v^3; c2 = 3(v² - c1); c3 = -6v² - 3(v - c1); c4 = 1 + 3v - c1 + 3v². T3 = c1*e6 + c2*e5 + c3*e4 + c4*e3

**Watch out.**
- A period of 1 performs no smoothing: the output is a copy of the input. Allowed since 0.6.5 (issues #48/#59).

**See also.** `EMA`, `DEMA`, `TEMA`, `MA`

### TEMA — Triple Exponential Moving Average

`talib.TEMA(real, timeperiod=30)` → ndarray

Triple Exponential Moving Average: a smoothed price overlay built from three successively-applied EMAs to reduce lag versus a plain EMA. Distinct from EMA3, also called "triple EMA" in the literature.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 30, 1–100000 — EMA period used for all three passes |
| Stability | Initial Unstable Period (Inherited from EMA, which TEMA computes internally; tunable via EMA's unstable period.) |
| Version | TA-Lib 0.4.0 · flags: overlay, period-1 identity |

**Formula.** EMA1=EMA(t,period); EMA2=EMA(EMA1,period); EMA3=EMA(EMA2,period); TEMA = 3*EMA1 - 3*EMA2 + EMA3

**Watch out.**
- A period of 1 performs no smoothing: the output is a copy of the input. Allowed since 0.6.5 (issues #48/#59).

**See also.** `EMA`, `DEMA`, `T3`

### TRIMA — Triangular Moving Average

`talib.TRIMA(real, timeperiod=30)` → ndarray

Triangular Moving Average: a double-smoothed moving average that weights prices toward the middle of the window most heavily. Equivalent to an SMA of an SMA, computed here via an incremental triangular-weighted running numerator.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 30, 1–100000 — Number of bars in the averaging window |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: overlay, period-1 identity |

**Formula.** Weights rise then fall (4-period: (1a+2b+2c+1d)/6; 5-period: (1a+2b+3c+2d+1e)/9). With n = period>>1: odd divides by (n+1)², even by n(n+1). Equivalent to odd: SMA(SMA(x,(period+1)/2),(period+1)/2); even: SMA(SMA(x,period/2),period/2+1).

**Watch out.**
- Follows the generally accepted (Metastock) definition rather than the TradeStation variant.
- A period of 1 performs no smoothing: the output is a copy of the input. Allowed since 0.6.5 (issues #48/#59).

**See also.** `SMA`, `WMA`, `MA`

### VIDYA — Variable Index Dynamic Average

`talib.VIDYA(real, timeperiod=12, cmoperiod=9)` → ndarray

Variable Index Dynamic Average (Tushar Chande): an EMA whose smoothing factor is scaled every bar by the absolute value of the Chande Momentum Oscillator. It follows the price like an EMA in a one-way move and stops moving when up and down moves balance, so it flattens out in consolidations.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 12, 1–100000 — The EMA length whose alpha the CMO scales |
| `optInCMOPeriod` → `cmoperiod` | integer, default 9, 2–100000 — Number of trailing price changes in the CMO |
| Stability | Initial Unstable Period |
| Version | TA-Lib 0.8.3 · flags: overlay, period-1 identity |

**Formula.** n = optInTimePeriod, m = optInCMOPeriod, alpha = 2 / (n + 1) CMO[t] = the unsmoothed Chande Momentum Oscillator over the last m price changes (`CMOU`) k[t] = alpha * |CMO[t]| / 100 VIDYA[t] = VIDYA[t-1] + k[t] * (x[t] - VIDYA[t-1]) The recursion starts from the first price. Until m price changes are available, the CMO is taken over the changes seen so far. The first output is at bar m.

**Watch out.**
- A period of 1 performs no smoothing: the output is a copy of the input, consistent with `MA(period=1)` for every MAType.
- Chande's 1992 article drives the same step with a ratio of standard deviations; this is his 1995 form, driven by the CMO.
- The CMO is Chande's unsmoothed one. An implementation driven by a Wilder-smoothed CMO (`CMO`) computes a different line that does not converge to this one.
- Being recursive, an output depends on how much history precedes it, and the seed's influence decays more slowly the closer the CMO stays to 0. Implementations that seed differently agree with this one only once that influence has decayed.
- As an `MA` type, the one period is n and the CMO period is (3n + 2) / 4 in integer division, Chande's 12:9 ratio.

**See also.** `CMOU`, `EMA`, `KAMA`, `MA`

### VWMA — Volume Weighted Moving Average

`talib.VWMA(real, volume, timeperiod=30)` → ndarray

Volume Weighted Moving Average: the mean price over a trailing window of `optInTimePeriod` bars, each bar weighted by its own volume. Heavily traded bars pull the average toward their price; quiet bars barely move it. Read like any moving average — price above is strength, below is weakness. Against a plain `SMA` of the same window it leads on high-volume moves and lags on low-volume drift, so the gap between the two lines measures how volume-confirmed a move is. It has no attributable inventor — charting-package folklore — and every published definition agrees, so there is no competing variant.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) · `inVolume` (positive, zero) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 30, 1–100000 — Number of bars in the weighting window |
| Stability | Start-Independent |
| Version | TA-Lib 0.8.1 · flags: overlay, nan, period-1 identity |

**Formula.** VWMA = ( sum_k=t-N+1..t P[k] * V[k] ) / ( sum_k=t-N+1..t V[k] ), N = optInTimePeriod Equivalently, SMA(P * V, N) / SMA(V, N), the composition TradingView documents for `ta.vwma`. In TA-Lib the two are bit-identical for N of 2 or more, up to the first window whose volume is entirely zero. There is no seeding and no recursion, hence no unstable period.

**Watch out.**
- A period of 1 performs no smoothing: the output is a copy of the input, whatever the volume.
- Volume is expected to be non-negative. Individual zero-volume bars are fine: a bar that did not trade simply carries no weight, and the average stays well defined as long as some bar in the window has volume. At a period of 2 or more, a window in which *every* volume is zero has no weights at all; the weighted mean is then undefined and that element is NaN, as it is in every other implementation. Series carrying no volume on any bar, such as cash-index feeds, are outside what a volume-weighted average can describe — use SMA or WMA there.

**See also.** `SMA`, `WMA`, `MA`, `OBV`

### WMA — Weighted Moving Average

`talib.WMA(real, timeperiod=30)` → ndarray

Linearly weighted moving average: each of the last N prices is weighted by its position, oldest getting weight 1 and newest weight N. Smooths price while emphasizing recent bars.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 30, 1–100000 — Number of bars in the weighting window |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: overlay, period-1 identity |

**Formula.** WMA = ( sum_k=1..N k * P_k ) / (N(N+1)/2), where P_N is the most recent bar

**Watch out.**
- A period of 1 performs no smoothing: the output is a copy of the input. Allowed since 0.6.5 (issues #48/#59).

**See also.** `SMA`, `EMA`, `MA`, `DEMA`, `TEMA`

### ZIGZAG — Zig Zag

`talib.ZIGZAG(high, low, sensitivity=5.0, mintrendlength=1)` → tuple[3] of ndarray

The percent-filter swing line. A leg runs from the last confirmed pivot to the most extreme price since it, and it reverses only when price moves at least `optInSensitivity` percent away from that extreme and at least `optInMinTrendLength` bars have passed since the pivot's own bar. Achelis describes the chart form and warns that *"the last 'leg' displayed in a Zig Zag chart can change"*. This function does not emit the chart line, which is drawn with hindsight. It emits the causal state the line is drawn from, one row per bar and final once emitted: the price of the swing extreme currently being tracked, the absolute bar index of that extreme, and whether the current leg is up or down. The chart is rebuilt exactly from the outputs and the seed. A pivot is confirmed at bar `i > outBegIdx` whenever `outTrend[i]` differs from `outTrend[i-1]`, and that pivot is `(outPivotIdx[i-1], outZigZag[i-1])`. When `outTrend[outBegIdx]` is +1 a reversal fired on the first output bar, and the pivot it confirmed is the seed, `(outBegIdx - optInMinTrendLength, inLow[outBegIdx - optInMinTrendLength])`, which no output row carries. The last, still-open pivot is `(outPivotIdx[last], outZigZag[last])` — the leg Achelis warns about.

| | |
| :-- | :-- |
| Inputs | `inHigh` (positive) · `inLow` (positive) |
| Outputs | `outZigZag` · `outTrend` · `outPivotIdx` |
| `optInSensitivity` → `sensitivity` | real, default 5, 0–100 — Minimum move away from the current extreme that reverses the leg, in percent |
| `optInMinTrendLength` → `mintrendlength` | integer, default 1, 1–100000 — Minimum number of bars between two pivots |
| Stability | Path-Dependent |
| Version | TA-Lib 0.8.3 · flags: overlay |

**Formula.** With `H = inHigh`, `L = inLow`, `m = optInMinTrendLength`, `s = optInSensitivity / 100`: ``` up = 1 + s, dn = 1 - s seed at bar j0 = startIdx - m: trend = -1, P = L[j0], p = j0 for i = j0+1 .. endIdx: trend = -1: if H[i] >= P*up and i - p >= m then trend = +1, P = H[i], p = i else if L[i] <= P then P = L[i], p = i trend = +1: if L[i] <= P*dn and i - p >= m then trend = -1, P = L[i], p = i else if H[i] >= P then P = H[i], p = i outZigZag = P, outTrend = trend, outPivotIdx = p ```

**Watch out.**
- **Reversal is tested before extension.** On an outside bar that both makes a new extreme and clears the threshold, the leg reverses and the old pivot stays where it was. The other order moves the pivot to the new extreme and defers the reversal to the next bar, against a threshold that has just moved further away: on the 252-bar regtest corpus at 5 percent that costs one bar (R TTR, which takes that order, places the swing low at 148 where this places it at 147), but a range narrower than the sensitivity after the outside bar keeps it from ever firing, and the leg is then lost rather than delayed.
- **Ties extend.** The comparisons are `=`, so at an equal price the pivot moves to the later bar: `outZigZag` does not change and `outPivotIdx` does. That movement is the only thing the index output carries and the price output cannot.
- **The gate counts from the pivot's own bar, the seed included.** No reversal can fire before the first output bar; the first one can fire exactly there.
- **The seed is a low.** The first reversal is therefore always upward. A down reversal compares a bar's low with the tracked high, so a rising series stays on its up leg only while no low falls `optInSensitivity` percent under that high on a bar the gate allows.
- **The input must be positive.** The threshold is a percent of the pivot: at a pivot of 0 it sits on the pivot and below 0 on the wrong side of it, so the leg reverses on nearly every bar the gate allows. The output is undefined for such input and no error is returned. A series that crosses zero, such as an oscillator or a spread, needs an absolute reversal amount, which this function does not have.
- The lookback is `optInMinTrendLength` and does not depend on the sensitivity: the threshold decides whether a reversal fires, never how early it may.
- `optInSensitivity` is a percent, as Achelis, StockCharts, TTR, Skender and TradingView take it. 0 and 100 are degenerate but defined: at 0 a reversal fires on almost every bar the gate allows, and at 100 no downward reversal fires on positive prices.
- The value at a bar depends on where the caller started, through the seed; the function is `path_dependent` for that reason, as SAR and SUPERTREND are.

**See also.** `SAR`, `SUPERTREND`, `MINMAXINDEX`, `MIDPRICE`

### ZLEMA — Zero-Lag Exponential Moving Average

`talib.ZLEMA(real, timeperiod=30)` → ndarray

Zero-Lag Exponential Moving Average: an `EMA` applied not to price but to a de-lagged series that extrapolates price forward by the EMA's own lag, cancelling that lag to first order. It tracks a trend far more closely than an EMA of the same length, at the cost of overshooting sharp reversals — the extrapolation keeps pushing in the old direction for a bar or two. Read it as an EMA that turns sooner: crossings of price and average, and changes in its slope, arrive earlier than the equivalent EMA signal, and its overshoot after a spike is a property of the filter rather than a move in the market. ZLEMA is also selectable as a moving-average type (`TA_MAType_ZLEMA`) wherever an `optInMAType` parameter is accepted (`MA`, `BBANDS`, `STOCH`, `MACDEXT`, ...).

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 30, 1–100000 — Number of bars in the exponential average; the de-lag distance derives from it |
| Stability | Initial Unstable Period (Inherited from EMA, which ZLEMA computes internally; tunable via EMA's unstable period.) |
| Version | TA-Lib 0.8.1 · flags: overlay, period-1 identity |

**Formula.** lag = Integer( (n - 1) / 2 ) d = 2 * Price - Price[lag bars ago] ZLEMA(n) = EMA( d, n ) The inner average is the standard TA-Lib EMA: smoothing factor 2 / (n + 1), seeded with the simple average of the first n de-lagged values.

**Watch out.**
- **The paper this indicator is usually credited to describes a different filter.** Ehlers and Way's *Zero Lag (Well, Almost)* specifies an error-correcting EMA with a per-bar gain search; neither the de-lagged series nor the `(n-1)/2` lag appears anywhere in it. What TA-Lib ships here is the de-lagged-EMA construction published under the "zero lag" name by Tulip Indicators, pandas-ta, TradingView Pine and others, for which no primary source is traceable.
- `lag` **truncates**: `Integer((n-1)/2)`. For an even period that is one bar shorter than the round-to-nearest convention some descriptions use, which moves the whole line, not just its warm-up. Tulip Indicators, pandas-ta and Pine all truncate. R's TTR instead takes the lag as `(n+1)/2` without truncating, and for an even period interpolates between the two bars either side of it: a de-lag one to one and a half bars longer than this one, so its line stays apart from these values however long the series runs.
- The de-lag is computed as `2 * Price - Price[lag]` in one rounding, rather than the algebraically equal `Price + (Price - Price[lag])` that Tulip Indicators, TradingView Pine and the Wikipedia statement use. The second form's extra rounding is one unit in the last place of the larger price — negligible against the de-lagged value, except where that value nearly cancels. When price is near double its value `lag` bars ago the two forms differ by about 5e-12 relative, so expect that much disagreement against those implementations on a strongly trending series, and do not attribute it to the seed or the smoothing factor.
- Implementations disagree on how the inner EMA is seeded — TA-Lib uses its own EMA convention (the simple average of the first `n` de-lagged values), where Tulip Indicators seeds from a single raw price and so emits its first value earlier and converges to these values only after many bars. Under the EMA variation `FIRST_BAR_SEED`, TA-Lib seeds it with the first de-lagged value instead.
- ZLEMA inherits EMA's unstable period rather than owning one: `TA_SetUnstablePeriod(TA_FUNC_UNST_EMA, ...)` moves ZLEMA's first output too.
- A period of 1 performs no smoothing: the output is a copy of the input.

**See also.** `EMA`, `DEMA`, `TEMA`, `HMA`, `MA`
