# Momentum Indicators — 66 functions

Oscillators and momentum measures: direction, strength, overbought/oversold. Most return a bounded or zero-centred value in their own pane.

Source: <https://ta-lib.org/functions/#momentum-indicators> · Python: `talib.<NAME>`

## Index

| Function | Summary | Inputs | Outputs | Stability | Version |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [AC](#ac) | Bill Williams' Accelerator/Decelerator Oscillator (*New Trading Dimensions*, 1998): the rate at which ma… | high, low | 1 | start-indep. | 0.8.1 |
| [ADX](#adx) | Wilder's Average Directional Movement Index, a smoothed measure of trend strength derived from the direc… | high, low, close | 1 | unstable | 0.4.0 |
| [ADXR](#adxr) | Smoothed variant of ADX: the average of the current ADX value and the ADX value from (period-1) bars ear… | high, low, close | 1 | unstable | 0.4.0 |
| [AO](#ao) | Bill Williams' Awesome Oscillator (*New Trading Dimensions*, 1998): market momentum read as the spread b… | high, low | 1 | start-indep. | 0.8.1 |
| [APO](#apo) | Absolute Price Oscillator: the difference between a fast and a slow moving average of the input, in pric… | real | 1 | MA-type | 0.4.0 |
| [AROON](#aroon) | Aroon reports how recently the highest high and lowest low occurred within a rolling window of length op… | high, low | 2 | start-indep. | 0.4.0 |
| [AROONOSC](#aroonosc) | Aroon Oscillator: AroonUp minus AroonDown over a lookback window. Measures trend direction and strength… | high, low | 1 | start-indep. | 0.4.0 |
| [ASI](#asi) | Wilder's Accumulative Swing Index: the running total of the Swing Index (SI), a line meant to trace the… | open, high, low, close | 1 | path-dep. | 0.8.3 |
| [BOP](#bop) | Balance Of Power compares where the close sits relative to the open, normalized by the bar's high-low ra… | open, high, low, close | 1 | start-indep. | 0.4.0 |
| [CCI](#cci) | Commodity Channel Index: measures the current typical price relative to its simple moving average, scale… | high, low, close | 1 | start-indep. | 0.4.0 |
| [CG](#cg) | John Ehlers' Center of Gravity oscillator: the balance point of the last `optInTimePeriod` values, each… | real | 1 | start-indep. | 0.8.3 |
| [CHOP](#chop) | Choppiness Index: a trend-versus-consolidation gauge, the true range travelled over a window against the… | high, low, close | 1 | start-indep. | 0.8.3 |
| [CHOPTR](#choptr) | Choppiness Index with a true-range box: the true range travelled over a window against the span from its… | high, low, close | 1 | start-indep. | 0.8.3 |
| [CMO](#cmo) | Chande Momentum Oscillator: bounded momentum measure from Wilder-smoothed average up-moves and down-move… | real | 1 | unstable | 0.4.0 |
| [CMOU](#cmou) | Chande Momentum Oscillator: Tushar Chande's original momentum oscillator, computed from **plain moving-w… | real | 1 | start-indep. | 0.8.1 |
| [COPPOCK](#coppock) | Coppock Curve: Edwin S. "Sedge" Coppock's long-term momentum oscillator (*Barron's*, originally publishe… | real | 1 | start-indep. | 0.8.1 |
| [CRSI](#crsi) | Connors RSI: a 0 to 100 oscillator, the plain average of three short-term momentum readings on that same… | real | 1 | unstable | 0.8.3 |
| [CTI](#cti) | John F. Ehlers' Correlation Trend Indicator: the Pearson correlation of the last `optInTimePeriod` close… | real | 1 | start-indep. | 0.8.3 |
| [DOSC](#dosc) | Derivative Oscillator: Wilder's RSI, smoothed by two exponential averages in series, with a simple avera… | real | 1 | unstable | 0.8.3 |
| [DPO](#dpo) | Detrended Price Oscillator: the price a half-cycle back, less the moving average that spans the cycle. R… | real | 1 | start-indep. | 0.8.1 |
| [DX](#dx) | Wilder's Directional Movement Index: the normalized spread between +DI and -DI. Measures the strength of… | high, low, close | 1 | unstable | 0.4.0 |
| [ER](#er) | Kaufman Efficiency Ratio (also searched as "KER"): Perry Kaufman's noise measure from *Smarter Trading*… | real | 1 | start-indep. | 0.8.1 |
| [ERI](#eri) | Elder Ray Index: Alexander Elder's Bull Power / Bear Power pair from *Trading for a Living* (1993) — how… | high, low, close | 2 | unstable | 0.8.1 |
| [FISHER](#fisher) | Ehlers' Fisher Transform: an oscillator that reshapes the midpoint's position in its rolling channel int… | high, low | 2 | unstable | 0.8.3 |
| [FOSC](#fosc) | Forecast Oscillator: the percentage by which the close deviates from the Time Series Forecast that was m… | real | 1 | start-indep. | 0.8.1 |
| [FRACTAL](#fractal) | Williams Fractal: a causal swing-pivot detector. A bar is a swing high when its high strictly exceeds th… | high, low | 2 | start-indep. | 0.8.1 |
| [GATOR](#gator) | Bill Williams' Gator Oscillator: how far apart the three Alligator lines are, as two histograms. The upp… | high, low | 2 | unstable | 0.8.4 |
| [IBS](#ibs) | Internal Bar Strength: where the close sits inside its own bar's range. It is 0 when the bar closes at i… | high, low, close | 1 | start-indep. | 0.8.3 |
| [IMI](#imi) | Intraday Momentum Index: an RSI-like 0-100 oscillator built from the open-to-close body of each bar. Ove… | open, close | 1 | start-indep. | 0.6.0 |
| [KDJ](#kdj) | The stochastic oscillator as it is drawn on Chinese-market platforms: the Slow-%K and Slow-%D lines plus… | high, low, close | 3 | MA-type | 0.8.1 |
| [KST](#kst) | Know Sure Thing: Martin J. Pring's momentum oscillator, a weighted sum of four smoothed rates of change… | real | 2 | start-indep. | 0.8.3 |
| [KSTEXT](#kstext) | Know Sure Thing with selectable moving averages: Pring's weighted sum of four smoothed rates of change,… | real | 2 | MA-type | 0.8.3 |
| [MACD](#macd) | Moving Average Convergence/Divergence: the difference between a fast and a slow EMA of the input, plus a… | real | 3 | unstable | 0.4.0 |
| [MACDEXT](#macdext) | MACD variant where the fast, slow, and signal moving averages each use a user-selectable MA type. Output… | real | 3 | MA-type | 0.4.0 |
| [MACDFIX](#macdfix) | MACD with the fast/slow EMAs fixed to the classic 12/26 periods (with the classic fixed smoothing factor… | real | 3 | unstable | 0.4.0 |
| [MACDV](#macdv) | MACD-V, Alex Spiroglou's volatility-normalised MACD: the spread of a fast and a slow EMA of the close ov… | high, low, close | 3 | unstable | 0.8.4 |
| [MFI](#mfi) | Money Flow Index: a volume-weighted momentum oscillator (0-100) comparing positive vs negative money flo… | high, low, close, volume | 1 | start-indep. | 0.4.0 |
| [MINUS_DI](#minus_di) | Wilder's Minus Directional Indicator: the Wilder-smoothed downward directional movement (-DM) normalized… | high, low, close | 1 | unstable | 0.4.0 |
| [MINUS_DM](#minus_dm) | Minus Directional Movement, the downward component of Wilder's directional movement system. Measures Wil… | high, low | 1 | unstable | 0.4.0 |
| [MOM](#mom) | Momentum: current price minus the price optInTimePeriod bars ago. The absolute (unnormalized) rate of ch… | real | 1 | start-indep. | 0.4.0 |
| [PLUS_DI](#plus_di) | Plus Directional Indicator: the Wilder-smoothed positive directional movement expressed as a percentage… | high, low, close | 1 | unstable | 0.4.0 |
| [PLUS_DM](#plus_dm) | Plus Directional Movement: the Wilder-smoothed accumulation of upward directional movement (+DM1). A com… | high, low | 1 | unstable | 0.4.0 |
| [PPO](#ppo) | Percentage Price Oscillator: the difference between a fast and slow moving average expressed as a percen… | real | 1 | MA-type | 0.4.0 |
| [PSO](#pso) | Premier Stochastic Oscillator: a short-period Fast %K, recentred on zero and rescaled, double-smoothed a… | high, low, close | 1 | unstable | 0.8.3 |
| [PSY](#psy) | Psychological Line (PSY) measures the percentage of bars in a trailing window that closed strictly highe… | real | 1 | start-indep. | 0.8.4 |
| [QSTICK](#qstick) | Tushar Chande and Stanley Kroll's Qstick (*The New Technical Trader*, 1994): a simple moving average of… | open, close | 1 | start-indep. | 0.8.1 |
| [ROC](#roc) | Rate-of-change momentum oscillator: the percent change of price versus the price optInTimePeriod bars ea… | real | 1 | start-indep. | 0.4.0 |
| [ROCP](#rocp) | Rate of change expressed as a fraction of the price optInTimePeriod bars ago. Normalized and centered at… | real | 1 | start-indep. | 0.4.0 |
| [ROCR](#rocr) | Rate of Change Ratio: the ratio of the current price to the price optInTimePeriod bars ago. A momentum m… | real | 1 | start-indep. | 0.4.0 |
| [ROCR100](#rocr100) | Rate-of-change ratio scaled by 100: current price as a percentage of the price optInTimePeriod bars ago.… | real | 1 | start-indep. | 0.4.0 |
| [RSI](#rsi) | Wilder's Relative Strength Index, a momentum oscillator bounded 0-100 from the ratio of average gains to… | real | 1 | unstable | 0.4.0 |
| [SI](#si) | Wilder's Swing Index: one number rating each bar against the bar before it, from both bars' open and clo… | open, high, low, close | 1 | start-indep. | 0.8.3 |
| [SMI](#smi) | Stochastic Momentum Index: where the close sits relative to the **midpoint** of the recent high/low rang… | high, low, close | 2 | unstable | 0.8.1 |
| [SQZMOM](#sqzmom) | John Carter's TTM Squeeze, in the form LazyBear published on TradingView in 2014. Volatility compression… | high, low, close | 2 | start-indep. | 0.8.3 |
| [STC](#stc) | Schaff Trend Cycle (Doug Schaff): a MACD line passed twice through a stochastic, each pass smoothed by h… | real | 1 | unstable | 0.8.3 |
| [STOCH](#stoch) | Slow Stochastic oscillator: locates the close within the high-low range over a lookback period, then dou… | high, low, close | 2 | MA-type | 0.4.0 |
| [STOCHF](#stochf) | Fast Stochastic Oscillator: the raw %K line and its moving-average-smoothed %D line. Unlike STOCH (which… | high, low, close | 2 | MA-type | 0.4.0 |
| [STOCHRSI](#stochrsi) | Applies the Fast Stochastic (STOCHF) oscillator to an RSI series instead of price, measuring where RSI s… | real | 2 | unstable | 0.4.0 |
| [TRIX](#trix) | 1-day Rate-Of-Change of a triple-smoothed EMA of the input. Momentum oscillator that filters out price m… | real | 1 | unstable | 0.4.0 |
| [TSI](#tsi) | True Strength Index: William Blau's double-smoothed momentum oscillator. The one-bar price change is smo… | real | 1 | unstable | 0.8.1 |
| [ULTOSC](#ultosc) | Ultimate Oscillator: momentum indicator combining buying-pressure/true-range ratios over three time peri… | high, low, close | 1 | start-indep. | 0.4.0 |
| [VHF](#vhf) | Vertical Horizontal Filter: Adam White's trend-versus-range filter, the range a window covered divided b… | real | 1 | start-indep. | 0.8.1 |
| [VORTEX](#vortex) | Vortex Indicator: Etienne Botes and Douglas Siepman's two-line trend indicator (*Technical Analysis of S… | high, low, close | 2 | start-indep. | 0.8.1 |
| [WAD](#wad) | Williams' Accumulation/Distribution: a cumulative line meant to expose whether a security is quietly und… | high, low, close | 1 | path-dep. | 0.8.1 |
| [WAVETREND](#wavetrend) | WaveTrend Oscillator: how far the typical price sits from its own exponential average, divided by an exp… | high, low, close | 2 | unstable | 0.8.3 |
| [WILLR](#willr) | Williams' %R momentum oscillator over a rolling period, bounded in [-100, 0]. Measures where the current… | high, low, close | 1 | start-indep. | 0.4.0 |

\* not yet in ta-lib-python 0.8.4.

## Details

### AC — Accelerator/Decelerator Oscillator

`talib.AC(high, low, fastperiod=5, slowperiod=34, signalperiod=5)` → ndarray

Bill Williams' Accelerator/Decelerator Oscillator (*New Trading Dimensions*, 1998): the rate at which market momentum is itself speeding up or slowing down. Where the Awesome Oscillator (`AO`) measures momentum, this measures the change in that momentum, by taking the oscillator's distance above or below its own moving average. Because acceleration turns before speed does, the reading changes sign ahead of the oscillator it is built from — it is meant as the early half of a pair, not as a signal on its own. Above zero acceleration is with the bulls, below zero with the bears, and it is drawn as a zero-centred histogram whose colour convention is the bar-to-bar change: rising bars accelerating, falling bars decelerating. Williams' rule of thumb is that two same-coloured bars are what confirms the turn, which is why the sign and the direction matter more than the level. The oscillator is one leg of Williams' Profitunity system, alongside the Awesome Oscillator (`AO`) and the Alligator.

| | |
| :-- | :-- |
| Inputs | `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInFastPeriod` → `fastperiod` | integer, default 5, 2–100000 — Number of bars in the short moving average of the median price. |
| `optInSlowPeriod` → `slowperiod` | integer, default 34, 2–100000 — Number of bars in the long moving average of the median price. |
| `optInSignalPeriod` → `signalperiod` | integer, default 5, 2–100000 — Number of bars in the moving average taken over the oscillator. |
| Stability | Start-Independent |
| Version | TA-Lib 0.8.1 |

**Formula.** median_t = ( high_t + low_t ) / 2 ; AO_t = SMA(median, fast)_t − SMA(median, slow)_t ; AC_t = AO_t − SMA(AO, signal)_t

**See also.** `AO`, `MACD`, `MEDPRICE`, `PPO`, `SMA`

### ADX — Average Directional Movement Index

`talib.ADX(high, low, close, timeperiod=14)` → ndarray

Wilder's Average Directional Movement Index, a smoothed measure of trend strength derived from the directional indicators (+DI/-DI). Quantifies how strongly a market is trending, regardless of direction. Higher values indicate a stronger trend (a common convention treats >25 as trending); says nothing about direction.

| | |
| :-- | :-- |
| Inputs | `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 14, 2–100000 — Smoothing/averaging period for DM, TR, and ADX |
| Stability | Initial Unstable Period |
| Version | TA-Lib 0.4.0 |

**Formula.** +DI = 100*(+DM_p/TR_p), -DI = 100*(-DM_p/TR_p); DX = 100*|(-DI)-(+DI)| / ((-DI)+(+DI)); first ADX = mean of the first `period` DX; then ADX = (prevADX*(period-1) + DX)/period. +DM_p/-DM_p/TR_p use Wilder smoothing: X = X - X/period + today's one-bar value.

**Watch out.**
- Wilder's original integer rounding is not applied.

**See also.** `ADXR`, `DX`, `PLUS_DI`, `MINUS_DI`, `PLUS_DM`, `MINUS_DM`, `TRANGE`

### ADXR — Average Directional Movement Index Rating

`talib.ADXR(high, low, close, timeperiod=14)` → ndarray

Smoothed variant of ADX: the average of the current ADX value and the ADX value from (period-1) bars earlier. Further damps ADX to gauge trend strength. Higher values mean a stronger trend; smoother and more lagging than ADX.

| | |
| :-- | :-- |
| Inputs | `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 14, 2–100000 — Smoothing period, also the bar gap between the two averaged ADX values |
| Stability | Initial Unstable Period (Inherited from ADX, which ADXR computes internally; tunable via ADX's unstable period.) |
| Version | TA-Lib 0.4.0 |

**Formula.** ADXR[i] = (ADX[i] + ADX[i-(period-1)]) / 2

**Watch out.**
- Wilder's original integer rounding is not applied (unreliable when values are near 1).

**See also.** `ADX`, `DX`, `PLUS_DI`, `MINUS_DI`

### AO — Awesome Oscillator

`talib.AO(high, low, fastperiod=5, slowperiod=34)` → ndarray

Bill Williams' Awesome Oscillator (*New Trading Dimensions*, 1998): market momentum read as the spread between a short and a long simple moving average of the median price. It contrasts what the recent bars have done against a longer stretch of the same market, using the bar midpoint rather than the close so that intrabar range, not the settle, drives the reading. Above zero the short window sits higher than the long one and momentum is with the bulls; below zero it is with the bears. It is drawn as a zero-centred histogram, and the readings that get traded are the zero-line crossings, the twin-peaks divergence, and the run of consecutive same-side bars — which is why the sign and the bar-to-bar change matter more than the level. The oscillator is the first leg of Williams' Profitunity system, alongside the Alligator and the Accelerator/Decelerator (`AC`).

| | |
| :-- | :-- |
| Inputs | `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInFastPeriod` → `fastperiod` | integer, default 5, 2–100000 — Number of bars in the short moving average. |
| `optInSlowPeriod` → `slowperiod` | integer, default 34, 2–100000 — Number of bars in the long moving average. |
| Stability | Start-Independent |
| Version | TA-Lib 0.8.1 |

**Formula.** median_t = ( high_t + low_t ) / 2 ; AO_t = SMA(median, fast)_t − SMA(median, slow)_t An inverted pair is not swapped: passing a fast period longer than the slow one is well defined and simply yields −AO.

**See also.** `APO`, `MACD`, `MEDPRICE`, `PPO`, `ULTOSC`

### APO — Absolute Price Oscillator

`talib.APO(real, fastperiod=12, slowperiod=26, matype=MA_Type.EMA)` → ndarray

Absolute Price Oscillator: the difference between a fast and a slow moving average of the input, in price units. Measures short- vs long-term momentum. Positive when fast MA > slow MA (upward momentum); negative otherwise.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInFastPeriod` → `fastperiod` | integer, default 12, 2–10000 — Period of the fast moving average |
| `optInSlowPeriod` → `slowperiod` | integer, default 26, 2–10000 — Period of the slow moving average |
| `optInMAType` → `matype` | MAType, default EMA (1), any MAType — Moving-average type used for both MAs |
| Stability | Depends on MA Type (This function's default, EMA, has an initial unstable period.) |
| Version | TA-Lib 0.4.0 |

**Formula.** APO = MA_fast(inReal) - MA_slow(inReal), both MAs of type optInMAType The standard form is exponential — APO with EMA and periods 12/26 is the fast-minus-slow EMA construction underlying the MACD (in price units). `optInMAType` therefore **defaults to EMA** — the moving average Gerald Appel used for the original MACD; pass another type (e.g. `TA_MAType_SMA`) to override.

**Watch out.**
- `optInMAType` applies to both the fast and slow moving average. `TA_MAType_MAMA` ignores its period argument, so with `optInMAType = TA_MAType_MAMA` the fast and slow MAs are identical and the output is zero at every bar.
- If the slow period is set smaller than the fast period, the two are swapped, as in `MACD`.

**See also.** `PPO`, `MACD`, `MA`, `EMA`, `SMA`

### AROON — Aroon

`talib.AROON(high, low, timeperiod=14)` → tuple[2] of ndarray

Aroon reports how recently the highest high and lowest low occurred within a rolling window of length optInTimePeriod, as two 0-100 oscillators. Indicates trend strength and direction. Up near 100 = a very recent new high (strong uptrend); Down near 100 = a very recent new low. Up/Down crossovers signal trend shifts.

| | |
| :-- | :-- |
| Inputs | `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) |
| Outputs | `outAroonDown` · `outAroonUp` |
| `optInTimePeriod` → `timeperiod` | integer, default 14, 2–100000 — Lookback window length |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 |

**Formula.** Up = 100*(period-(today-highestIdx))/period; Down = 100*(period-(today-lowestIdx))/period, where highestIdx/lowestIdx index the highest high / lowest low over the window [today-period .. today].

**See also.** `AROONOSC`, `MINMAXINDEX`, `MIN`, `MAX`

### AROONOSC — Aroon Oscillator

`talib.AROONOSC(high, low, timeperiod=14)` → ndarray

Aroon Oscillator: AroonUp minus AroonDown over a lookback window. Measures trend direction and strength on a -100..+100 scale. Positive when the high is more recent than the low (up-trend); negative when the low is more recent (down-trend).

| | |
| :-- | :-- |
| Inputs | `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 14, 2–100000 — Lookback window for locating the highest high and lowest low |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 |

**Formula.** factor = 100 / optInTimePeriod AroonUp = factor * (period - (today - highestIdx)) AroonDown = factor * (period - (today - lowestIdx)) AroonOsc = AroonUp - AroonDown = factor * (highestIdx - lowestIdx) highestIdx/lowestIdx = bar index of the highest high / lowest low in the last (period+1) bars.

**See also.** `AROON`, `MINMAX`

### ASI — Wilder Accumulative Swing Index

`talib.ASI(open, high, low, close, limitmove=3)` → ndarray

Wilder's Accumulative Swing Index: the running total of the Swing Index (SI), a line meant to trace the market's real swings through the noise of the daily closes. Wilder draws trendlines and breakout points on it as on a price chart: a breakout of the ASI that the price has not confirmed yet is his signal. J. Welles Wilder Jr. introduced both in 1978. The line starts at 0 on the first bar of the requested range, so only its shape carries meaning, not its level.

| | |
| :-- | :-- |
| Inputs | `inOpen` (positive, negative, zero) · `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInLimitMove` → `limitmove` | real, default 3, ≥ 0.00000001 — Limit move, the largest one-bar price move the index is scaled against, in price units |
| Stability | Path-Dependent |
| Version | TA-Lib 0.8.3 |

**Formula** (typeset at <https://ta-lib.org/functions/asi.html>):

```text
$$
\mathrm{ASI}_s = 0 \qquad \mathrm{ASI}_t = \mathrm{ASI}_{t-1} + \mathrm{SI}_t \quad (t > s)
$$

where $s$ is the first bar of the requested range and $\mathrm{SI}_t$ is the Swing Index of bar $t$ against bar $t-1$ at the same `optInLimitMove`.
```

**Watch out.**
- Wilder accumulates Swing Index values rounded to whole numbers; the running total here is of the unrounded values.

**See also.** `SI`, `WAD`, `CUMSUM`

### BOP — Balance Of Power

`talib.BOP(open, high, low, close)` → ndarray

Balance Of Power compares where the close sits relative to the open, normalized by the bar's high-low range. A per-bar oscillator with no smoothing. Positive: close above open (buyers dominated); negative: sellers dominated.

| | |
| :-- | :-- |
| Inputs | `inOpen` (positive, negative, zero) · `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outReal` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 |

**Formula.** BOP = (Close - Open) / (High - Low)

**See also.** `IMI`, `QSTICK`

### CCI — Commodity Channel Index

`talib.CCI(high, low, close, timeperiod=14)` → ndarray

Commodity Channel Index: measures the current typical price relative to its simple moving average, scaled by mean absolute deviation. Momentum oscillator flagging overbought/oversold extremes. CCI > +100 overbought; CCI < -100 oversold.

| | |
| :-- | :-- |
| Inputs | `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 14, 2–100000 — Number of bars in the averaging/deviation window |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 |

**Formula.** TP_i = (High_i + Low_i + Close_i)/3 SMA = (1/N) * sum(TP over N bars) meanDev = (1/N) * sum(|TP - SMA| over N bars) CCI = (TP_last - SMA) / (0.015 * meanDev)

**See also.** `TYPPRICE`, `SMA`

### CG — Center of Gravity Oscillator

`talib.CG(real, timeperiod=10)` → ndarray

John Ehlers' Center of Gravity oscillator: the balance point of the last `optInTimePeriod` values, each weighted by its value and placed at its position counting back from the current bar, which is position 1, negated so that it rises with price. It is smooth and has essentially no lag. Ehlers reads turning points from it and trades its crossings with a copy of itself delayed by one bar. For a positive series it stays between -optInTimePeriod and -1, and a flat window sits at the midpoint, -(optInTimePeriod+1)/2.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 10, 2–100000 — Number of bars in the window |
| Stability | Start-Independent |
| Version | TA-Lib 0.8.3 |

**Formula** (typeset at <https://ta-lib.org/functions/cg.html>):

```text
$$
\mathrm{CG}_t = -\frac{\sum_{i=0}^{n-1} (i+1)\,X_{t-i}}{\sum_{i=0}^{n-1} X_{t-i}}, \text{ or } -\frac{n+1}{2} \text{ when } \sum_{i=0}^{n-1} X_{t-i} = 0
$$

where $X$ is the input series, $n$ is `optInTimePeriod` and $i$ counts bars back from the current bar, which carries the smallest weight.
```

**Watch out.**
- **The input is assumed positive.** The sum of the window is the divisor. Near zero the divisor is small and the output very large; no error is returned. A series that reaches or crosses zero, such as an oscillator or a spread, has no meaningful result here.
- Ehlers' default input is the median price (H+L)/2: pass the output of MEDPRICE to reproduce it.
- His 2004 book presents the same oscillator shifted up by (optInTimePeriod+1)/2, so that a flat window reads 0: add (optInTimePeriod+1)/2 to the output to obtain that form.
- Where the window sums to exactly zero the author's listing keeps its previous value; TA-Lib returns -(optInTimePeriod+1)/2, so every value depends on its own window alone.
- Both sums are exact before the divide, so a window summing to exactly zero is always recognised and the value does not depend on where the call started. The exception is a window holding a non-finite value, a value with bits below 2^-1022 (every subnormal, and only values under about 2e-292), or values that together span more binary digits than the sums can hold exactly (97 at the default period, 84 at 1000, 58 at 100000): it is summed in floating point, oldest value first.

**See also.** `WMA`, `MEDPRICE`, `CTI`

### CHOP — Choppiness Index

`talib.CHOP(high, low, close, timeperiod=14)` → ndarray

Choppiness Index: a trend-versus-consolidation gauge, the true range travelled over a window against the height of the box its bars span. Devised by Bill Dreiss. Log-scaled so that a straight run reads 0 and bars that each fill the whole box read 100. Like ADX and VHF it measures whether the market is trending, not in which direction: low values mean a directional run, high values sideways chop.

| | |
| :-- | :-- |
| Inputs | `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 14, 2–100000 — Number of bars in the window |
| Stability | Start-Independent |
| Version | TA-Lib 0.8.3 · flags: transcendental |

**Formula.** TR[j] = max(High[j], Close[j-1]) - min(Low[j], Close[j-1]), the true range. S = SUM( TR[j] ) and R = MAX( High[j] ) - MIN( Low[j] ), both over j = t-optInTimePeriod+1 .. t. CHOP = 100 * log10( S / R ) / log10( optInTimePeriod ). The first true range reads the close one bar before the window, so the first value needs `optInTimePeriod` + 1 bars.

**Watch out.**
- The box is the window's highest high minus its lowest low. The 1993 publication instead spans the highest true high and the lowest true low, which also reach the close just before each bar; that form is CHOPTR. The two differ only on bars where the close before the window lies outside the window's high-low range: a gap into the window.
- Because a gap into the window adds to the true range but not to the box, CHOP has no upper bound and can exceed 100.
- A window with no box height, or no true range, reports 100.
- Dreiss's 3-bar smoothing of the index is not built in; apply a moving average to `outReal` to obtain it.

**See also.** `CHOPTR`, `VHF`, `ADX`, `TRANGE`

### CHOPTR — Choppiness Index (True Range Box)

`talib.CHOPTR(high, low, close, timeperiod=14)` → ndarray

Choppiness Index with a true-range box: the true range travelled over a window against the span from its highest true high to its lowest true low. Bill Dreiss's form as published in 1993. Log-scaled so that a straight run reads 0 and bars that each fill the whole box read 100. Measures whether the market is trending, not in which direction: low values mean a directional run, high values sideways chop.

| | |
| :-- | :-- |
| Inputs | `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 14, 2–100000 — Number of bars in the window |
| Stability | Start-Independent |
| Version | TA-Lib 0.8.3 · flags: transcendental |

**Formula.** TH[j] = max(High[j], Close[j-1]) and TL[j] = min(Low[j], Close[j-1]), the true high and true low. TR[j] = TH[j] - TL[j]. S = SUM( TR[j] ) and R = MAX( TH[j] ) - MIN( TL[j] ), both over j = t-optInTimePeriod+1 .. t. CHOPTR = 100 * log10( S / R ) / log10( optInTimePeriod ). The first true range reads the close one bar before the window, so the first value needs `optInTimePeriod` + 1 bars.

**Watch out.**
- The box reaches the close just before each bar. Most charting platforms instead use the window's highest high minus its lowest low; that form is CHOP. The two differ only on bars where the close before the window lies outside the window's high-low range: a gap into the window.
- With every close inside its own bar's high-low range, the value stays within 0 to 100, up to rounding.
- A window with no true range reports 100.
- Dreiss's 3-bar smoothing of the index is not built in; apply a moving average to `outReal` to obtain it.

**See also.** `CHOP`, `VHF`, `ADX`, `TRANGE`

### CMO — Chande Momentum Oscillator

`talib.CMO(real, timeperiod=14)` → ndarray

Chande Momentum Oscillator: bounded momentum measure from Wilder-smoothed average up-moves and down-moves. Identical to RSI except the numerator uses (gain-loss) instead of gain. Bounded in [-100,+100]; positive = net upward momentum, negative = net downward.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 14, 2–100000 — Bars over which gains/losses are smoothed |
| Stability | Initial Unstable Period |
| Version | TA-Lib 0.4.0 |

**Formula.** d = P[t]-P[t-1]; over the initial period accumulate gain = sum of positive d, loss = sum of -d for negative d. Wilder-smooth each: prevGain = (prevGain*(period-1) + gain_today)/period (same for loss). CMO = 100 * (prevGain-prevLoss)/(prevGain+prevLoss); 0 when prevGain+prevLoss == 0.

**Watch out.**
- Gains and losses are smoothed with Wilder's method (as in RSI) rather than the simple period sums of Chande's original definition.

**See also.** `RSI`

### CMOU — Chande Momentum Oscillator (Unsmoothed)

`talib.CMOU(real, timeperiod=14)` → ndarray

Chande Momentum Oscillator: Tushar Chande's original momentum oscillator, computed from **plain moving-window sums** of the up-moves and down-moves over the period. Bounded in [-100,+100]; positive = net upward momentum, negative = net downward. CMOU is the version as defined by Chande in his book *The New Technical Trader* (1994), and is the more common implementation used by TradingView (`ta.cmo`) and pandas-ta's default. See `CMO` for a smoothed variant of CMOU.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 14, 2–100000 — Number of trailing price changes summed |
| Stability | Start-Independent |
| Version | TA-Lib 0.8.1 |

**Formula.** d = P[t]-P[t-1]; over the trailing `optInTimePeriod` changes accumulate Su = sum of the positive d, Sd = sum of -d for negative d. CMOU = 100 * (Su-Sd)/(Su+Sd); 0 when Su+Sd == 0 (an exactly flat window). Unlike CMO, the sums are the plain period totals (a moving-window sum), not Wilder-smoothed averages, so there is no unstable period.

**See also.** `CMO`, `RSI`

### COPPOCK — Coppock Curve

`talib.COPPOCK(real, wmaperiod=10, roc1period=11, roc2period=14)` → ndarray

Coppock Curve: Edwin S. "Sedge" Coppock's long-term momentum oscillator (*Barron's*, originally published as the "Trendex Model"), computed as a weighted moving average of the **sum** of two rates of change. Unbounded; positive turns from below zero are the signal the indicator was designed for (long-term buying opportunities on monthly index data).

| | |
| :-- | :-- |
| Inputs | `inReal` (positive) |
| Outputs | `outReal` |
| `optInWMAPeriod` → `wmaperiod` | integer, default 10, 1–100000 — Smoothing period for the ROC sum |
| `optInROC1Period` → `roc1period` | integer, default 11, 1–100000 — Short rate-of-change period |
| `optInROC2Period` → `roc2period` | integer, default 14, 1–100000 — Long rate-of-change period |
| Stability | Start-Independent |
| Version | TA-Lib 0.8.1 |

**Formula.** `COPPOCK = WMA(ROC(optInROC1Period) + ROC(optInROC2Period), optInWMAPeriod)` Each ROC carries `ROC`'s own zero guard — a zero price `optInROC*Period` bars back yields 0.0 for that term, never an infinity. The two ROCs are **summed**, not averaged: every published definition sums them. (Tulip's `copp` averages, so it reads at exactly half this amplitude — a clean 2.0x ratio against Tulip is Tulip's variant, not a defect.) The formula is symmetric in the two ROC periods and the lookback keys off their max, so `optInROC1Period > optInROC2Period` is accepted rather than rejected. The classic defaults are 11/14/10 on monthly data. Wikipedia's daily-scale variant (231/294-bar ROC, 210-bar WMA) is a parameter choice reachable through this API, not a competing formula.

**Watch out.**
- **The input is assumed positive.** The price each rate of change looks back to is its divisor. Near zero the divisor is small and the output very large; no error is returned. A series that reaches or crosses zero, such as an oscillator or a spread, has no meaningful result here.
- The single fused pass is bit-identical to running `ROC + ROC` into `WMA`.
- First output at `max(optInROC1Period, optInROC2Period) + optInWMAPeriod - 1`. Not start-dependent: each output depends only on its finite trailing window.

**See also.** `ROC`, `WMA`, `KST`

### CRSI — Connors Relative Strength Index

`talib.CRSI(real, timeperiod=3, streakperiod=2, rankperiod=100)` → ndarray

Connors RSI: a 0 to 100 oscillator, the plain average of three short-term momentum readings on that same scale. The first is Wilder's RSI of the closes over `optInTimePeriod` bars. The second is an RSI over `optInStreakPeriod` bars of the up/down streak, the signed length of the current run of higher or lower closes (+3 after three higher closes in a row, -2 after two lower ones); an unchanged close resets the streak to 0. The third is the percent rank of the bar's one-bar return, (close - previous close) / previous close, among the `optInRankPeriod` returns before it: the percentage of them strictly below it. High readings mark a short-term overbought market and low readings an oversold one.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 3, 2–100000 — Period of the RSI of the closes |
| `optInStreakPeriod` → `streakperiod` | integer, default 2, 2–100000 — Period of the RSI of the up/down streak |
| `optInRankPeriod` → `rankperiod` | integer, default 100, 2–10000 — Number of earlier one-bar returns each return is ranked against |
| Stability | Initial Unstable Period (Inherited from RSI, which CRSI computes internally; tunable via RSI's unstable period.) |
| Version | TA-Lib 0.8.3 |

**Formula** (typeset at <https://ta-lib.org/functions/crsi.html>):

```text
$$
\begin{aligned}
\mathrm{CRSI}_t &= \frac{\mathrm{RSI}(\mathrm{Close}, m_1)_t + \mathrm{RSI}(\mathrm{Streak}, m_2)_t + \mathrm{PercentRank}(\mathrm{ROC1}, P)_t}{3} [6pt]
\mathrm{Streak}_t &= \begin{cases}
    \max(\mathrm{Streak}_{t-1},\ 0) + 1 & \text{if } \mathrm{Close}_t > \mathrm{Close}_{t-1} \
    \min(\mathrm{Streak}_{t-1},\ 0) - 1 & \text{if } \mathrm{Close}_t < \mathrm{Close}_{t-1} \
    0                                   & \text{if } \mathrm{Close}_t = \mathrm{Close}_{t-1}
  \end{cases} [6pt]
\mathrm{ROC1}_t &= \frac{\mathrm{Close}_t - \mathrm{Close}_{t-1}}{\mathrm{Close}_{t-1}} [6pt]
\mathrm{PercentRank}(\mathrm{ROC1}, P)_t &= \frac{\left|\lbrace\, j : t-P \le j \le t-1,\ \mathrm{ROC1}_j < \mathrm{ROC1}_t \,\rbrace\right|}{P} \times 100
\end{aligned}
$$

where $\mathrm{Close}$ is the input series, $m_1$ is `optInTimePeriod`, $m_2$ is `optInStreakPeriod` and $P$ is `optInRankPeriod`. Both RSIs are Wilder's `RSI`. The streak is defined from the second bar, taking the streak before it as 0, and $\mathrm{ROC1}_t$ is 0 when $\mathrm{Close}_{t-1} = 0$.
```

**Watch out.**
- CRSI has no unstable period of its own: both RSI legs take `TA_FUNC_UNST_RSI`. They start warming up on the first bar the call reads (the streak's RSI one bar later, the streak being a change), so a leg that needs fewer bars than the lookback warms up over the spare ones.
- **The input is assumed positive.** A close of 0 makes the next bar's one-bar return, which the percent-rank leg ranks, 0 in place of a division by zero, and a negative close reverses the sign of that return; no error is returned.
- Finite input is a precondition. A NaN close does not propagate: the output stays finite and no error is reported, but the values that follow it are wrong.

**See also.** `RSI`, `PERCENTRANK`, `STOCHRSI`

### CTI — Correlation Trend Indicator

`talib.CTI(real, timeperiod=20)` → ndarray

John F. Ehlers' Correlation Trend Indicator: the Pearson correlation of the last `optInTimePeriod` closes against a straight line of positive slope. Bounded in -1..+1 by construction — `+1` is a perfectly linear uptrend, `-1` a perfectly linear downtrend, `0` no linear trend. Trend strength and direction in one bounded number, with no smoothing, no recursion and no filter coefficients. Arithmetically it is `CORREL` of the series against a ramp, with the ramp side collapsed to closed-form constants.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 20, 2–100000 — Number of trailing values correlated against the ramp |
| Stability | Start-Independent |
| Version | TA-Lib 0.8.3 |

**Formula.** With `n` = `optInTimePeriod`, `x` the window's closes and `y` a straight line rising with time: ``` CTI = ( n·Σxy − Σx·Σy ) / sqrt( ( n·Σx² − (Σx)² ) · ( n·Σy² − (Σy)² ) ), or 0 when the window is flat ``` A rising series therefore reads positive. The `y` side is data-independent and collapses exactly: `n·Σy² − (Σy)² = n²(n²−1)/12`.

**Watch out.**
- A flat window returns exactly `0.0` rather than holding the previous value as the author's listing does; holding would make the function path-dependent.
- The result is clamped into -1..+1, as `CORREL` is: rounding in three sums can put a coefficient slightly outside its own range.
- `optInTimePeriod` starts at 2, not 1: at `n = 1` the closed form `n²(n²−1)/12` is identically zero and every window is degenerate.

**See also.** `CORREL`, `LINEARREG_SLOPE`, `VHF`

### DOSC — Derivative Oscillator

`talib.DOSC(real, timeperiod=14, firstperiod=5, secondperiod=3, signalperiod=9)` → ndarray

Derivative Oscillator: Wilder's RSI, smoothed by two exponential averages in series, with a simple average of that smoothed line subtracted from it. Constance Brown's reading is that the RSI's own swings are too noisy to time with, so she smooths it twice and then plots the distance from its own average as a histogram — MACD's histogram construction, applied to a smoothed RSI rather than to price. The result is in RSI points, centred on zero: crossings of the zero line mark the turn, and the height measures how far the smoothed RSI has run from its mean.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 14, 2–100000 — Period of the RSI |
| `optInFirstPeriod` → `firstperiod` | integer, default 5, 2–100000 — Period of the first smoothing, applied to the RSI |
| `optInSecondPeriod` → `secondperiod` | integer, default 3, 2–100000 — Period of the second smoothing, applied to the first |
| `optInSignalPeriod` → `signalperiod` | integer, default 9, 2–100000 — Period of the simple average subtracted from the smoothed line |
| Stability | Initial Unstable Period (Inherited from EMA and RSI, which DOSC computes internally; tunable via EMA and RSI's unstable period.) |
| Version | TA-Lib 0.8.3 |

**Formula.** RSI = RSI(inReal, timePeriod) (Wilder, SMA-seeded) S1 = EMA(RSI, firstPeriod) DS = EMA(S1, secondPeriod) DOSC = DS - SMA(DS, signalPeriod)

**Watch out.**
- Every stage is a function TA-Lib already ships, and the output is identical, bit for bit, to `TA_RSI` followed by two `TA_EMA` calls, a `TA_SMA` and a `TA_SUB`. That chain takes five calls and their intermediate buffers; this computes it in one pass without materialising them.
- Each exponential average is seeded with a simple average of its own first inputs, the same seeding TA-Lib's EMA uses, and the second seeds on what the first publishes. `TA_SetUnstablePeriod` on either `TA_FUNC_UNST_RSI` or `TA_FUNC_UNST_EMA` discards more of that warm-up, and the EMA setting counts twice because there are two exponential stages. Implementations seeding each stage from a single first sample differ over the transient and agree once it decays. Under the EMA variation `FIRST_BAR_SEED`, each is seeded with the first value it is fed instead.
- The degenerate reading is whatever `TA_RSI` answers when neither a gain nor a loss has been seen since the seed. Some other implementations answer 100 there and will disagree over that stretch.
- The periods are independent: no ordering between the two smoothing periods is required or checked. Swapping them changes the outputs, most at the start: each average is seeded on its own inputs, and that difference decays to rounding level. A signal period of 1 would make the output identically zero, so the minimum is 2.

**See also.** `RSI`, `STOCHRSI`, `MACD`, `AC`

### DPO — Detrended Price Oscillator

`talib.DPO(real, timeperiod=20)` → ndarray

Detrended Price Oscillator: the price a half-cycle back, less the moving average that spans the cycle. Removing the average removes the trend, leaving the shorter oscillation that the trend was hiding. It crosses zero as price crosses its own average, so peaks and troughs mark the cycle rather than the direction of the market. The distance between successive peaks estimates the cycle length, and the amplitude is in price units, so it is comparable across time only for one instrument.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 20, 2–100000 — Number of bars spanned by the moving average being removed; the displacement is derived from it |
| Stability | Start-Independent |
| Version | TA-Lib 0.8.1 · flags: shift |

**Formula.** Let `t = optInTimePeriod / 2 + 1`, an integer division, so a period and its odd successor share the same displacement. ``` DPO[i] = P[i - t] - SMA(P, optInTimePeriod)[i] ```

**Watch out.**
- The value is emitted at the bar whose moving average produced it. Charting packages usually draw it `t` bars to the left instead, which is a plotting convention rather than a different series; a caller wanting that view shifts `outReal` itself, by the display shift the function reports, `-t`.
- A causal variant, `P[i] - SMA(P, optInTimePeriod)[i - t]`, displaces the average instead of the price. It is a genuinely different series, not a re-indexing of this one, and is not implemented here.

**See also.** `SMA`, `MOM`, `APO`

### DX — Directional Movement Index

`talib.DX(high, low, close, timeperiod=14)` → ndarray

Wilder's Directional Movement Index: the normalized spread between +DI and -DI. Measures the strength of directional (trending) movement, irrespective of direction. Higher DX = stronger trend (either direction); low DX = ranging market.

| | |
| :-- | :-- |
| Inputs | `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 14, 2–100000 — Smoothing period for the DM and TR sums |
| Stability | Initial Unstable Period |
| Version | TA-Lib 0.4.0 |

**Formula.** Seed +DM14, -DM14, TR14 as sums of the first (period-1) one-period values, then Wilder-smooth each: X = X - X/period + today. +DI = 100*(+DM14/TR14), -DI = 100*(-DM14/TR14). DX = 100 * |(-DI) - (+DI)| / ((-DI) + (+DI)).

**Watch out.**
- Wilder's original integer rounding is not applied (it can be unreliable when values are near 1).
- When +DI and -DI sum to zero the value is undefined; the previous bar's DX is carried forward instead (the first such bar outputs zero).

**See also.** `ADX`, `ADXR`, `PLUS_DI`, `MINUS_DI`, `PLUS_DM`, `MINUS_DM`, `TRANGE`

### ER — Kaufman Efficiency Ratio

`talib.ER(real, timeperiod=10)` → ndarray

Kaufman Efficiency Ratio (also searched as "KER"): Perry Kaufman's noise measure from *Smarter Trading* (1995) — the net directional movement over the period divided by the total path travelled to get there. 1.0 is a perfectly efficient (straight-line) move; values near 0 are churn. This is exactly the efficiency ratio `KAMA` computes internally to set its adaptive smoothing constant, exposed standalone and kept bit-identical to it.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 10, 2–100000 — Number of one-bar changes in the path sum (`KAMA`'s `optInTimePeriod` is the same window, under its own default) |
| Stability | Start-Independent |
| Version | TA-Lib 0.8.1 |

**Formula.** `ER[t] = |close[t] − close[t−P]| / Σ |close[k] − close[k−1]|` over the same `P` bars. Two guards, both shared with `KAMA`: a ratio that floating point would nudge just above 1.0 on a straight-line advance is pinned to exactly 1.0, and a dead-flat window (0/0) also reports 1.0 — a flat market therefore reads as "perfectly efficient", which is `KAMA`'s own convention and what keeps the two reconstructible from each other. The output is a hard 0..1 — the net move can never exceed the path travelled. TC2000 documents a signed ×100 variant (−100..+100); the absolute 0..1 form here is the author's, StockCharts', LEAN's, backtrader's and pandas-ta's.

**Watch out.**
- First output at index `P` (`P` one-bar changes need `P+1` prices). No unstable period, not start-dependent.

**See also.** `KAMA`, `MAMA`, `STDDEV`, `VHF`

### ERI — Elder Ray Index (Bull Power / Bear Power)

`talib.ERI(high, low, close, timeperiod=13)` → tuple[2] of ndarray

Elder Ray Index: Alexander Elder's Bull Power / Bear Power pair from *Trading for a Living* (1993) — how far the bar's high and low sit from an EMA of the close. Bulls strong enough to push the high above the average read as positive Bull Power; bears dragging the low below it read as negative Bear Power.

| | |
| :-- | :-- |
| Inputs | `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outBullPower` · `outBearPower` |
| `optInTimePeriod` → `timeperiod` | integer, default 13, 1–100000 — Number of bars in the EMA of close |
| Stability | Initial Unstable Period (Inherited from EMA, which ERI computes internally; tunable via EMA's unstable period.) |
| Version | TA-Lib 0.8.1 |

**Formula.** `Bull Power = High − EMA(Close, n)` and `Bear Power = Low − EMA(Close, n)`, both lines against the **same** EMA. Bull ≥ Bear on every bar since high ≥ low. TradingView's built-in *Bull Bear Power* — which its own support page calls "otherwise known as the Elder-Ray Index" — plots only the sum of the two, not the pair; StockCharts, TC2000 and pandas-ta all ship the two lines. Because the underlying average is an `EMA`, ERI inherits its unstable period: its warm-up is exactly that of `EMA` at the same period, whether `TA_FUNC_UNST_EMA` is set to a count or to an Auto level.

**Watch out.**
- ERI is a cancelling difference: near the zero crossings that carry its signal, tiny EMA discrepancies are amplified without bound in relative terms. Compare against external values with an absolute tolerance.
- No MAType parameter: every canonical source fixes the EMA, and a selectable average would invent a variant nobody ships.

**See also.** `EMA`, `EFI`, `MACD`

### FISHER — Fisher Transform

`talib.FISHER(high, low, timeperiod=10)` → tuple[2] of ndarray

Ehlers' Fisher Transform: an oscillator that reshapes the midpoint's position in its rolling channel into a near-normal distribution. Extreme values become rare and turning points sharp, where a plain channel position spends much of its time pinned near the edges. The output is centred on zero and stays within about ±7.6: the smoothed position is limited to ±0.999 before the transform. A peak or trough marks a likely turn, and the Fisher line crossing its Trigger, the same line one bar later, is the author's entry signal.

| | |
| :-- | :-- |
| Inputs | `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) |
| Outputs | `outFisher` · `outTrigger` |
| `optInTimePeriod` → `timeperiod` | integer, default 10, 2–100000 — Number of bars in the channel the midpoint is located in |
| Stability | Initial Unstable Period |
| Version | TA-Lib 0.8.3 · flags: transcendental |

**Formula.** With `P = (high + low) / 2` and `MaxP`, `MinP` its highest and lowest value over the last `optInTimePeriod` bars: ``` r = ( P - MinP ) / ( MaxP - MinP ), or 0.5 when MaxP = MinP v = 0.66 * ( r - 0.5 ) + 0.67 * v[prev] v = 0.999 if v > 0.99, -0.999 if v < -0.99 Fisher = 0.5 * ln( ( 1 + v ) / ( 1 - v ) ) + 0.5 * Fisher[prev] Trigger = Fisher[prev] ``` `v` and `Fisher` start from 0, so the first Trigger is 0, and the limited `v` is the one the next bar reads.

**Watch out.**
- A window whose midpoints are all equal takes the neutral position, so a market that does not move decays toward 0. The original divides by the zero range there.

**See also.** `STOCHF`, `WILLR`, `MIDPRICE`, `IBS`

### FOSC — Forecast Oscillator

`talib.FOSC(real, timeperiod=5)` → ndarray

Forecast Oscillator: the percentage by which the close deviates from the Time Series Forecast that was made one bar earlier for the current bar. Positive means price came in above what the regression projected, negative below; the value oscillates around zero and crosses it whenever price meets its own forecast. Persistent readings far from zero say the trend is running ahead of, or lagging, its regression line.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 5, 2–100000 — Number of bars in the regression window |
| Stability | Start-Independent |
| Version | TA-Lib 0.8.1 |

**Formula.** FOSC[t] = 100 * (P[t] - TSF[t-1]) / P[t], where TSF[t-1] is the Time Series Forecast fitted over the N bars ending at t-1 and evaluated one x-step beyond that window — the forecast for bar t made without seeing it.

**Watch out.**
- **The input is assumed positive.** The current value is the divisor. Where it is exactly 0 the output is 0. Near zero the divisor is small and the output very large; no error is returned. A series that reaches or crosses zero, such as an oscillator or a spread, has no meaningful result here.
- Several vendors publish a "Chande Forecast Oscillator (CFO)" that compares the close to the regression value of the window *ending at the same bar*, with no lag. FOSC is the lagged form Chande and Achelis describe.
- The default window is Chande's own suggestion, shorter than the one TA-Lib's TSF and LINEARREG default to.

**See also.** `TSF`, `LINEARREG`, `CMOU`

### FRACTAL — Williams Fractal

`talib.FRACTAL(high, low, leftbars=2, rightbars=2)` → tuple[2] of ndarray

Williams Fractal: a causal swing-pivot detector. A bar is a swing high when its high strictly exceeds the highs of the `optInLeftBars` bars before it and the `optInRightBars` bars after it; a swing low is the mirror on the lows. Bill Williams' original is the symmetric five-candle case; independent left and right arms generalise it. The right arm cannot be known until it has closed, so the value is written on the bar that completes the pivot, `optInRightBars` bars after the pivot itself. Each output value therefore describes the bar `optInRightBars` back, not the bar it is written at: a flag at output index `k` names input bar `outBegIdx + k - optInRightBars`, whose price is `inHigh[...]` / `inLow[...]` at that index. The display shift both outputs report, `-optInRightBars`, is that offset: a chart draws each flag that many bars to the left. The two outputs are independent flags rather than one signed value, because an outside bar can be a swing high and a swing low at once.

| | |
| :-- | :-- |
| Inputs | `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) |
| Outputs | `outSwingHigh` · `outSwingLow` |
| `optInLeftBars` → `leftbars` | integer, default 2, 1–100000 — Bars before the pivot that it must strictly dominate |
| `optInRightBars` → `rightbars` | integer, default 2, 1–100000 — Bars after the pivot that it must strictly dominate, and the delay before the verdict is reported |
| Stability | Start-Independent |
| Version | TA-Lib 0.8.1 · flags: shift |

**Formula.** With `L = optInLeftBars`, `R = optInRightBars` and pivot `c = i - R`: swingHigh(i) = 100 if High[c] > High[j] for every j in [c-L, c+R] other than c, else 0. swingLow(i) = 100 if Low[c] < Low[j] for every j in [c-L, c+R] other than c, else 0.

**Output values.**

| Value | Meaning |
| --: | :-- |
| 0 | The bar `optInRightBars` back is not a swing high |
| 100 | The bar `optInRightBars` back is a strict swing high |
| 0 | The bar `optInRightBars` back is not a swing low |
| 100 | The bar `optInRightBars` back is a strict swing low |

**Watch out.**
- Strict on both sides: a bar tied with any other bar of its window is not a pivot. TradingView's Pine runtime differs: its `ta.pivothigh` / `ta.pivotlow` let a tie with an older bar stand and let a tie with a newer bar cancel, i.e. non-strict left and strict right — so a plateau Pine reports as a pivot is not one here.
- Each output is decided on its own side: a high tied with any other high in the window forces `outSwingHigh` to 0 while leaving `outSwingLow` free to fire 100, and the mirror holds. Only a window flat in both series emits 0 on both.

**See also.** `AROON`, `MAXINDEX`, `MININDEX`, `MINMAXINDEX`

### GATOR — Gator Oscillator

`talib.GATOR(high, low, jawperiod=13, jawshift=8, teethperiod=8, teethshift=5, lipsperiod=5, lipsshift=3)` → tuple[2] of ndarray

Bill Williams' Gator Oscillator: how far apart the three Alligator lines are, as two histograms. The upper bars are the gap between Jaw and Teeth, the lower bars the gap between Teeth and Lips drawn below zero. Both growing is the alligator eating, a trend under way; both shrinking toward zero is it falling asleep, the lines converging in a range. One side growing while the other shrinks is it waking or sated, the turn from one state into the other. It is read under the Alligator (`ALLIGATOR`), the Profitunity leg it measures.

| | |
| :-- | :-- |
| Inputs | `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) |
| Outputs | `outUpper` · `outLower` |
| `optInJawPeriod` → `jawperiod` | integer, default 13, 1–100000 — Number of bars in the jaw's smoothed moving average. |
| `optInJawShift` → `jawshift` | integer, default 8, 0–100000 — Bars ahead of the computing bar at which a chart draws the jaw. |
| `optInTeethPeriod` → `teethperiod` | integer, default 8, 1–100000 — Number of bars in the teeth's smoothed moving average. |
| `optInTeethShift` → `teethshift` | integer, default 5, 0–100000 — Bars ahead of the computing bar at which a chart draws the teeth. |
| `optInLipsPeriod` → `lipsperiod` | integer, default 5, 1–100000 — Number of bars in the lips' smoothed moving average. |
| `optInLipsShift` → `lipsshift` | integer, default 3, 0–100000 — Bars ahead of the computing bar at which a chart draws the lips. |
| Stability | Initial Unstable Period (Inherited from RMA, which GATOR computes internally; tunable via RMA's unstable period.) |
| Version | TA-Lib 0.8.4 · flags: shift |

**Formula.** Jaw, Teeth and Lips are the three `ALLIGATOR` lines, each drawn its own shift ahead. The histograms compare them where a chart draws them: Upper = | Jaw − Teeth | ; Lower = −| Teeth − Lips |

**Watch out.**
- Each line is drawn ahead by its own shift, so the line drawn further ahead is read back by the difference of the two shifts. `TA_GATOR_DisplayShift` reports where a chart draws each histogram, the smaller of its two lines' shifts; it changes nothing about the values or the returned range.
- Each histogram computes its own lines, each seeded over the bars its own lookback reaches back, so the Teeth an output reads can differ from the `TA_ALLIGATOR` Teeth by the seed until it has decayed; setting the `RMA` unstable period closes the gap.
- A zero Lower is `+0.0`.

**See also.** `ALLIGATOR`, `AO`, `AC`, `RMA`

### IBS — Internal Bar Strength

`talib.IBS(high, low, close)` → ndarray

Internal Bar Strength: where the close sits inside its own bar's range. It is 0 when the bar closes at its low, 1 at its high and 0.5 at the midpoint, and it reads one bar only, with no window and no state. It is the closing half of a stochastic oscillator taken over a single bar, which is how the paper that named the effect describes it. Low readings say the session ended on weakness, high readings on strength, and the published use is mean reversion on the next bar rather than trend confirmation.

| | |
| :-- | :-- |
| Inputs | `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outReal` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.8.3 |

**Formula.** range[i] = high[i] - low[i] IBS[i] = (close[i] - low[i]) / range[i], when range[i] > 0 IBS[i] = 0.5, when range[i] <= 0

**Watch out.**
- A bar with no range -- one traded price, or none -- has no inside to locate the close in, and answers 0.5, the bar's own midpoint. The same value is returned for an inverted bar, one whose high is below its low. Zero is not that neutral point: it is the reading for a close at the low, which is the published signal to buy.
- The test on the range is exact rather than a tolerance band. A bar's range is the difference of two prices within a factor of two of each other, so it is exact in IEEE arithmetic and is never a residue of cancellation. A fixed band would instead scale with the quote unit and would zero out any instrument quoted small enough to fall under it.
- The output is not clamped. A close outside its own bar, which is bad data rather than a market event, passes through as a value below 0 or above 1.
- Multiplying by 100 gives the percent form used by some platforms, and a moving average over this output gives the smoothed form.

### IMI — Intraday Momentum Index

`talib.IMI(open, close, timeperiod=14)` → ndarray

Intraday Momentum Index: an RSI-like 0-100 oscillator built from the open-to-close body of each bar. Over a rolling window it ratios cumulative up-body moves against total up+down body moves.

| | |
| :-- | :-- |
| Inputs | `inOpen` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 14, 2–100000 — Rolling window length for the up/down body sums |
| Stability | Start-Independent |
| Version | TA-Lib 0.6.0 |

**Formula.** upsum = Σ(close-open) for bars with close>open; downsum = Σ(open-close) for bars with close<=open, over window [i-lookback, i]; IMI = 100 * upsum/(upsum+downsum)

**See also.** `RSI`

### KDJ — KDJ Stochastic

`talib.KDJ(high, low, close, fastk_period=9, slowk_period=3, slowk_matype=MA_Type.RMA, slowd_period=3, slowd_matype=MA_Type.RMA)` → tuple[3] of ndarray

The stochastic oscillator as it is drawn on Chinese-market platforms: the Slow-%K and Slow-%D lines plus a third line J that amplifies the gap between them. K and D are read like any stochastic — above 80 overbought, below 20 oversold, a K/D crossing signalling a momentum shift — while J is a divergence gauge whose excursions outside the 0-100 band mark the strongest moves. Both smoothing stages default to Wilder's moving average, which is the smoother the original formula language specifies; selecting a simple moving average for both reproduces the classic Slow Stochastic with a J line attached.

| | |
| :-- | :-- |
| Inputs | `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outK` · `outD` · `outJ` |
| `optInFastK_Period` → `fastk_period` | integer, default 9, 1–100000 — Lookback window for the raw stochastic high-low range |
| `optInSlowK_Period` → `slowk_period` | integer, default 3, 1–10000 — Smoothing period turning the raw stochastic into K |
| `optInSlowK_MAType` → `slowk_matype` | MAType, default RMA (13), any MAType — MA type used to smooth into K |
| `optInSlowD_Period` → `slowd_period` | integer, default 3, 1–10000 — Smoothing period for the D signal line |
| `optInSlowD_MAType` → `slowd_matype` | MAType, default RMA (13), any MAType — MA type used for the D line |
| Stability | Depends on MA Type (This function's default, RMA, has an initial unstable period.) |
| Version | TA-Lib 0.8.1 |

**Formula.** RSV = 100*(Close - LL_n)/(HH_n - LL_n), n = FastK_Period (LL/HH = lowest low / highest high over n) K = MA(RSV, SlowK_Period, SlowK_MAType) D = MA(K, SlowD_Period, SlowD_MAType) J = 3*K - 2*D

**Watch out.**
- The default smoothing is Wilder's moving average. The originating 通达信 (Tongdaxin) formula language writes each stage as `SMA(X, N, 1)`, a recurrence with weight 1/N on the new value, which is Wilder's smoothing under another name — not a simple average.
- How that recurrence is started is a TA-Lib house convention, not something the originating specification settles: like every other Wilder-smoothed function here, the first value is the simple average of the first N inputs, and callers who want the transient gone set the unstable period. Platforms that seed the recurrence at 50, or at the first raw value, differ for the first several dozen bars.
- J is deliberately unbounded. It leaves the 0-100 band routinely and is never clamped.
- When the high-low range over the window is zero, the raw stochastic is set to 0 instead of being undefined.

**See also.** `STOCH`, `STOCHF`, `RMA`, `MA`

### KST — Know Sure Thing (Pring)

`talib.KST(real, roc1period=10, roc2period=15, roc3period=20, roc4period=30, sma1period=10, sma2period=10, sma3period=10, sma4period=15, signalperiod=9)` → tuple[2] of ndarray

Know Sure Thing: Martin J. Pring's momentum oscillator, a weighted sum of four smoothed rates of change with a moving-average signal line. Each leg smooths a rate of change over a different span, and the longer legs carry the larger weights, so the line follows the dominant trend while the short legs make it turn early. Readings above zero mean the combined momentum is positive. The usual signals are the line crossing its signal line and the line changing direction. The level is unbounded, and the usual comparison is against the line's own history.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive) |
| Outputs | `outKST` · `outKSTSignal` |
| `optInROC1Period` → `roc1period` | integer, default 10, 1–100000 — Rate-of-change period of leg 1 (weight 1) |
| `optInROC2Period` → `roc2period` | integer, default 15, 1–100000 — Rate-of-change period of leg 2 (weight 2) |
| `optInROC3Period` → `roc3period` | integer, default 20, 1–100000 — Rate-of-change period of leg 3 (weight 3) |
| `optInROC4Period` → `roc4period` | integer, default 30, 1–100000 — Rate-of-change period of leg 4 (weight 4) |
| `optInSMA1Period` → `sma1period` | integer, default 10, 1–100000 — Simple-moving-average period smoothing leg 1 |
| `optInSMA2Period` → `sma2period` | integer, default 10, 1–100000 — Simple-moving-average period smoothing leg 2 |
| `optInSMA3Period` → `sma3period` | integer, default 10, 1–100000 — Simple-moving-average period smoothing leg 3 |
| `optInSMA4Period` → `sma4period` | integer, default 15, 1–100000 — Simple-moving-average period smoothing leg 4 |
| `optInSignalPeriod` → `signalperiod` | integer, default 9, 1–100000 — Simple-moving-average period of the signal line |
| Stability | Start-Independent |
| Version | TA-Lib 0.8.3 |

**Formula.** ROC_k[t] = (price[t] / price[t - X_k] - 1) × 100 RCMA_k = SMA(ROC_k, A_k), for k = 1..4 KST = 1 × RCMA_1 + 2 × RCMA_2 + 3 × RCMA_3 + 4 × RCMA_4 Signal = SMA(KST, S) X_k = optInROCkPeriod, A_k = optInSMAkPeriod, S = optInSignalPeriod

**Watch out.**
- **The input is assumed positive.** The price each rate of change looks back to is its divisor. Near zero the divisor is small and the output very large; no error is returned. A series that reaches or crosses zero, such as an oscillator or a spread, has no meaningful result here.
- The weights are 1 to 4 and nothing divides by their total. Pring's daily table prints each leg's SMA period times its weight (a total of 120) only to show how much the longest leg dominates.
- Both outputs start at the first bar where the signal line exists, so the first few bars where the KST line alone is defined are not emitted. Setting the signal period to 1 returns the line from its own first bar, and the signal output is then a copy of it.
- Each rate of change follows `ROC`: a zero price in the denominator makes that term 0.
- The legs can be in any order. The weights go with leg position, not with the length of the rate of change.
- Pring's daily page uses a 10-day signal. The default signal period follows the charting platforms instead.

**See also.** `KSTEXT`, `ROC`, `SMA`, `COPPOCK`, `MACD`

### KSTEXT — Know Sure Thing with controllable MA type

`talib.KSTEXT(real, roc1period=10, roc2period=15, roc3period=20, roc4period=30, ma1period=10, ma2period=10, ma3period=10, ma4period=15, signalperiod=9, rocmatype=MA_Type.SMA, signalmatype=MA_Type.SMA)` → tuple[2] of ndarray

Know Sure Thing with selectable moving averages: Pring's weighted sum of four smoothed rates of change, with a signal line. One MA type smooths the four legs and another the signal line. `KST` is Pring's definition, with simple averages throughout. Formulas published since then smooth the legs exponentially, and Pring allows a simple or an exponential signal line. The reading is the same as `KST`'s: above zero the combined momentum is positive, and the usual signals are the line crossing its signal line and the line changing direction.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive) |
| Outputs | `outKST` · `outKSTSignal` |
| `optInROC1Period` → `roc1period` | integer, default 10, 1–100000 — Rate-of-change period of leg 1 (weight 1) |
| `optInROC2Period` → `roc2period` | integer, default 15, 1–100000 — Rate-of-change period of leg 2 (weight 2) |
| `optInROC3Period` → `roc3period` | integer, default 20, 1–100000 — Rate-of-change period of leg 3 (weight 3) |
| `optInROC4Period` → `roc4period` | integer, default 30, 1–100000 — Rate-of-change period of leg 4 (weight 4) |
| `optInMA1Period` → `ma1period` | integer, default 10, 1–10000 — Period of the MA smoothing leg 1 |
| `optInMA2Period` → `ma2period` | integer, default 10, 1–10000 — Period of the MA smoothing leg 2 |
| `optInMA3Period` → `ma3period` | integer, default 10, 1–10000 — Period of the MA smoothing leg 3 |
| `optInMA4Period` → `ma4period` | integer, default 15, 1–10000 — Period of the MA smoothing leg 4 |
| `optInSignalPeriod` → `signalperiod` | integer, default 9, 1–10000 — Period of the signal-line MA |
| `optInROCMAType` → `rocmatype` | MAType, default SMA (0), any MAType — MA type smoothing the four legs |
| `optInSignalMAType` → `signalmatype` | MAType, default SMA (0), any MAType — MA type for the signal line |
| Stability | Depends on MA Type (This function's default, SMA, is start-independent.) |
| Version | TA-Lib 0.8.3 |

**Formula.** ROC_k[t] = (price[t] / price[t - X_k] - 1) × 100 RCMA_k = MA_roc(ROC_k, A_k), for k = 1..4 KST = 1 × RCMA_1 + 2 × RCMA_2 + 3 × RCMA_3 + 4 × RCMA_4 Signal = MA_signal(KST, S) X_k = optInROCkPeriod, A_k = optInMAkPeriod, S = optInSignalPeriod MA_roc uses optInROCMAType, MA_signal uses optInSignalMAType

**Watch out.**
- **The input is assumed positive.** The price each rate of change looks back to is its divisor. Near zero the divisor is small and the output very large; no error is returned. A series that reaches or crosses zero, such as an oscillator or a spread, has no meaningful result here.
- With both MA types set to `TA_MAType_SMA` the outputs are those of `KST`.
- Both outputs start at the first bar where the signal line exists. A signal period of 1 disables signal-line smoothing for every signal MAType: the signal is then a copy of the line.
- The unstable period of a selected MA type lengthens the lookback, for the legs and for the signal line separately.
- `TA_MAType_MAMA` ignores its period argument, so where it is selected every period above 1 gives the same average.
- Each rate of change follows `ROC`: a zero price in the denominator makes that term 0.
- The weights go with leg position, not with the length of the rate of change.

**See also.** `KST`, `ROC`, `MA`, `MACDEXT`, `COPPOCK`

### MACD — Moving Average Convergence/Divergence

`talib.MACD(real, fastperiod=12, slowperiod=26, signalperiod=9)` → tuple[3] of ndarray

Moving Average Convergence/Divergence: the difference between a fast and a slow EMA of the input, plus an EMA-smoothed signal line and their histogram. MACD crossing its signal line and histogram sign changes flag momentum shifts.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outMACD` · `outMACDSignal` · `outMACDHist` |
| `optInFastPeriod` → `fastperiod` | integer, default 12, 2–100000 — Period of the fast EMA |
| `optInSlowPeriod` → `slowperiod` | integer, default 26, 2–100000 — Period of the slow EMA |
| `optInSignalPeriod` → `signalperiod` | integer, default 9, 1–100000 — Smoothing period of the signal line |
| Stability | Initial Unstable Period (Inherited from EMA, which MACD computes internally; tunable via EMA's unstable period.) |
| Version | TA-Lib 0.4.0 |

**Formula.** MACD = EMA_fast - EMA_slow; Signal = EMA(MACD, signalPeriod); Hist = MACD - Signal

**Watch out.**
- If the slow period is set smaller than the fast period, the two are swapped so the slow EMA is always the longer one.
- A signal period of 1 disables signal-line smoothing: the signal equals the MACD line and the histogram is zero. Before 0.6.5 this parameter value produced misaligned output (issues #48/#59).

**See also.** `MACDEXT`, `MACDFIX`, `EMA`, `APO`

### MACDEXT — MACD with controllable MA type

`talib.MACDEXT(real, fastperiod=12, fastmatype=MA_Type.SMA, slowperiod=26, slowmatype=MA_Type.SMA, signalperiod=9, signalmatype=MA_Type.SMA)` → tuple[3] of ndarray

MACD variant where the fast, slow, and signal moving averages each use a user-selectable MA type. Outputs the MACD line, its signal line, and their difference (histogram). Hist sign change (MACD crossing its signal line) flags momentum shifts.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outMACD` · `outMACDSignal` · `outMACDHist` |
| `optInFastPeriod` → `fastperiod` | integer, default 12, 2–10000 — Period of the fast MA |
| `optInFastMAType` → `fastmatype` | MAType, default SMA (0), any MAType — MA type for the fast MA |
| `optInSlowPeriod` → `slowperiod` | integer, default 26, 2–10000 — Period of the slow MA |
| `optInSlowMAType` → `slowmatype` | MAType, default SMA (0), any MAType — MA type for the slow MA |
| `optInSignalPeriod` → `signalperiod` | integer, default 9, 1–10000 — Period of the signal-line MA |
| `optInSignalMAType` → `signalmatype` | MAType, default SMA (0), any MAType — MA type for the signal line |
| Stability | Depends on MA Type (This function's default, SMA, is start-independent.) |
| Version | TA-Lib 0.4.0 |

**Formula.** MACD = MA_fast(inReal) - MA_slow(inReal) Signal = MA_signal(MACD) Hist = MACD - Signal (each MA_* uses its own MA type and period)

**Watch out.**
- If the slow period is set smaller than the fast period, the fast and slow periods and their MA types are swapped so the slow moving average is always the longer one.
- A signal period of 1 disables signal-line smoothing for every signal MAType: the signal equals the MACD line and the histogram is zero.
- `TA_MAType_MAMA` ignores its period argument, so it always produces the same series regardless of the period requested. If both `optInFastMAType` and `optInSlowMAType` are set to MAMA, the fast and slow lines are therefore identical and MACD, Signal, and Hist are all zero at every bar. Select MAMA for only one side to get a meaningful spread.

**See also.** `MACD`, `MACDFIX`, `MA`, `EMA`, `APO`, `PPO`

### MACDFIX — Moving Average Convergence/Divergence Fix 12/26

`talib.MACDFIX(real, signalperiod=9)` → tuple[3] of ndarray

MACD with the fast/slow EMAs fixed to the classic 12/26 periods (with the classic fixed smoothing factors 0.15 and 0.075), exposing only the signal period. Signal-line crossovers and histogram sign flag momentum shifts.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outMACD` · `outMACDSignal` · `outMACDHist` |
| `optInSignalPeriod` → `signalperiod` | integer, default 9, 1–100000 — Smoothing period for the signal line |
| Stability | Initial Unstable Period (Inherited from EMA, which MACDFIX computes internally; tunable via EMA's unstable period.) |
| Version | TA-Lib 0.4.0 |

**Formula.** MACD = EMA_12 - EMA_26 (fixed k: 0.15 for 12, 0.075 for 26) Signal = EMA(MACD, signalPeriod), k = 2/(signalPeriod+1) Hist = MACD - Signal

**Watch out.**
- A signal period of 1 disables signal-line smoothing: the signal equals the MACD line and the histogram is zero. Before 0.6.5 this parameter value produced misaligned output (issues #48/#59).

**See also.** `MACD`, `MACDEXT`, `EMA`, `APO`

### MACDV — MACD-V, Volatility Normalised Momentum

`talib.MACDV(high, low, close, fastperiod=12, slowperiod=26, signalperiod=9)` → tuple[3] of ndarray

MACD-V, Alex Spiroglou's volatility-normalised MACD: the spread of a fast and a slow EMA of the close over the Average True Range, times 100. Like MACD it comes with an EMA-smoothed signal line and their histogram. Dividing by the ATR expresses momentum in units of the instrument's own volatility, so one reading means the same thing across instruments, timeframes and volatility regimes, where the raw MACD spread does not. Spiroglou reads the line in ranges: beyond 150 or -150 is an overextended move, between -50 and 50 a ranging market, and the bands in between a trend.

| | |
| :-- | :-- |
| Inputs | `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outMACDV` · `outMACDVSignal` · `outMACDVHist` |
| `optInFastPeriod` → `fastperiod` | integer, default 12, 2–100000 — Period of the fast EMA |
| `optInSlowPeriod` → `slowperiod` | integer, default 26, 2–100000 — Period of the slow EMA and of the Average True Range |
| `optInSignalPeriod` → `signalperiod` | integer, default 9, 1–100000 — Smoothing period of the signal line |
| Stability | Initial Unstable Period (Inherited from ATR and EMA, which MACDV computes internally; tunable via ATR and EMA's unstable period.) |
| Version | TA-Lib 0.8.4 |

**Formula.** MACDV = (EMA(Close, fastPeriod) - EMA(Close, slowPeriod)) / ATR(slowPeriod) * 100 Signal = EMA(MACDV, signalPeriod) Hist = MACDV - Signal

**Watch out.**
- The Average True Range is Wilder's, over the slow period: the publication's `ATR(26)` beside the 26-bar slow EMA, so one parameter sets both. Without price movement the line falls to 0, its neutral point.
- The two price EMAs and the Average True Range each warm up as when calling `EMA` and `ATR` directly, so a caller who wants the line converged sets `TA_FUNC_UNST_EMA` and `TA_FUNC_UNST_ATR`, as for those functions.
- If the slow period is set smaller than the fast period, the two are swapped so the slow EMA is always the longer one, as `MACD` does; the ATR period follows the slow period after the swap.
- A signal period of 1 disables signal-line smoothing: the signal equals the MACD-V line and the histogram is zero.
- The publication's MACD section writes the histogram as the signal line minus the MACD line; its reading of the histogram ("above 40" is stretched to the upside) holds only for MACD-V minus the signal, which is what is emitted here, as for `MACD`.

**See also.** `MACD`, `ATR`, `EMA`, `APO`, `PPO`

### MFI — Money Flow Index

`talib.MFI(high, low, close, volume, timeperiod=14)` → ndarray

Money Flow Index: a volume-weighted momentum oscillator (0-100) comparing positive vs negative money flow over a period. A volume-based analog of RSI. >80 overbought, <20 oversold.

| | |
| :-- | :-- |
| Inputs | `inHigh` (positive, zero) · `inLow` (positive, zero) · `inClose` (positive, zero) · `inVolume` (positive, zero) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 14, 2–100000 — Lookback window for summing money flow |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 |

**Formula.** TP = (High+Low+Close)/3; MF = TP*Volume, classed positive if TP>prevTP, negative if TP<prevTP, neither if equal. MFI = 100 * posSumMF/(posSumMF+negSumMF).

**Watch out.**
- **The prices are assumed positive or zero.** A negative typical price makes its bar's money flow negative, which can drive the window's total money flow to zero or below; the index is then written as 0, and no error is returned.
- When the typical price is unchanged from the prior bar, that bar's money flow is counted as neither positive nor negative.
- A window in which no bar contributed any money flow — every typical price unchanged, or no volume traded — leaves the index undefined (0/0); 0 is returned. The result does not otherwise depend on the size of the money flow: scaling every volume, or quoting the instrument in a different unit, leaves the index unchanged.

**See also.** `RSI`, `AD`, `ADOSC`

### MINUS_DI — Minus Directional Indicator

`talib.MINUS_DI(high, low, close, timeperiod=14)` → ndarray

Wilder's Minus Directional Indicator: the Wilder-smoothed downward directional movement (-DM) normalized by smoothed True Range. Measures the strength of downward price movement. Higher -DI indicates a stronger downtrend; compared against +DI to gauge directional dominance.

| | |
| :-- | :-- |
| Inputs | `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 14, 1–100000 — Smoothing/lookback period for -DM and TR |
| Stability | Initial Unstable Period |
| Version | TA-Lib 0.4.0 |

**Formula.** -DM1 = (prevLow - low) if (prevLow-low)>0 and (high-prevHigh)<(prevLow-low), else 0. Seed -DM/TR = sum of first (period-1) -DM1/TR1, then Wilder-smooth each: X = X - X/period + today. -DI = 100 * (-DM / TR); TR from ta_true_range. If period<=1: -DI1 = -DM1/TR1 (no ×100).

**Watch out.**
- Wilder's original integer rounding is not applied (it was removed as unreliable when values are near 1).

**See also.** `PLUS_DI`, `MINUS_DM`, `DX`, `ADX`, `ADXR`, `TRANGE`

### MINUS_DM — Minus Directional Movement

`talib.MINUS_DM(high, low, timeperiod=14)` → ndarray

Minus Directional Movement, the downward component of Wilder's directional movement system. Measures Wilder-smoothed downward price motion over the period. Higher -DM indicates stronger downward directional movement.

| | |
| :-- | :-- |
| Inputs | `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 14, 1–100000 — Wilder smoothing period |
| Stability | Initial Unstable Period |
| Version | TA-Lib 0.4.0 |

**Formula.** diffP = high - prevHigh; diffM = prevLow - low -DM1 = diffM if (diffM > 0 and diffP < diffM) else 0 period<=1: output raw -DM1 per bar. period>1: seed = sum of first (period-1) -DM1; then Wilder smooth each bar: -DM = prevMinusDM - prevMinusDM/period (+ -DM1 when the bar qualifies)

**See also.** `PLUS_DM`, `MINUS_DI`, `PLUS_DI`, `DX`, `ADX`, `ADXR`

### MOM — Momentum

`talib.MOM(real, timeperiod=10)` → ndarray

Momentum: current price minus the price optInTimePeriod bars ago. The absolute (unnormalized) rate of change. Positive = price rose over the period, negative = fell; centered at zero.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 10, 1–100000 — Lookback distance in bars |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 |

**Formula.** MOM[i] = inReal[i] - inReal[i - optInTimePeriod]

**See also.** `ROC`, `ROCP`, `ROCR`, `ROCR100`

### PLUS_DI — Plus Directional Indicator

`talib.PLUS_DI(high, low, close, timeperiod=14)` → ndarray

Plus Directional Indicator: the Wilder-smoothed positive directional movement expressed as a percentage of the true range. Measures the strength of upward price movement. Rising +DI signals strengthening upward direction; compared against MINUS_DI to judge trend direction.

| | |
| :-- | :-- |
| Inputs | `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 14, 1–100000 — Wilder smoothing period |
| Stability | Initial Unstable Period |
| Version | TA-Lib 0.4.0 |

**Formula.** +DM1 = (H-Hprev) if (H-Hprev) > 0 and (H-Hprev) > (Lprev-L), else 0. TR1 = true range = max(H-L, |H-Cprev|, |L-Cprev|). Seed +DM/TR = sum of first (period-1) one-period values; then Wilder smooth: X = X - X/period + X1. +DI = 100 * (+DM / TR); if TR = 0, +DI = 0. When period <= 1: +DI = +DM1 / TR1 (no *100).

**Watch out.**
- Wilder's original integer rounding of intermediate values is not applied (it was unreliable when values are near 1).

**See also.** `MINUS_DI`, `DX`, `ADX`, `ADXR`, `PLUS_DM`, `TRANGE`

### PLUS_DM — Plus Directional Movement

`talib.PLUS_DM(high, low, timeperiod=14)` → ndarray

Plus Directional Movement: the Wilder-smoothed accumulation of upward directional movement (+DM1). A component of the Directional Movement System used to build +DI/DX/ADX.

| | |
| :-- | :-- |
| Inputs | `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 14, 1–100000 — Wilder smoothing period |
| Stability | Initial Unstable Period |
| Version | TA-Lib 0.4.0 |

**Formula.** +DM1 = (high - prevHigh) if (high-prevHigh) > 0 and > (prevLow-low), else 0. period<=1: output = +DM1 per bar. period>1: seed = sum of first (period-1) +DM1; then Wilder smoothing: +DM = prevPlusDM - prevPlusDM/period + +DM1(today)

**See also.** `MINUS_DM`, `PLUS_DI`, `MINUS_DI`, `DX`, `ADX`, `ADXR`

### PPO — Percentage Price Oscillator

`talib.PPO(real, fastperiod=12, slowperiod=26, matype=MA_Type.EMA)` → ndarray

Percentage Price Oscillator: the difference between a fast and slow moving average expressed as a percentage of the slow MA. A normalized (scale-invariant) variant of APO. Positive when the fast MA is above the slow MA (upward momentum), negative otherwise; magnitude is the % deviation.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive) |
| Outputs | `outReal` |
| `optInFastPeriod` → `fastperiod` | integer, default 12, 2–10000 — Period of the fast MA |
| `optInSlowPeriod` → `slowperiod` | integer, default 26, 2–10000 — Period of the slow MA |
| `optInMAType` → `matype` | MAType, default EMA (1), any MAType — Moving average type used for both MAs |
| Stability | Depends on MA Type (This function's default, EMA, has an initial unstable period.) |
| Version | TA-Lib 0.4.0 |

**Formula.** PPO = ((fastMA(inReal) - slowMA(inReal)) / slowMA(inReal)) * 100, both MAs of type optInMAType; output = 0 when slowMA == 0 The standard form is exponential with periods 12 and 26 — ((12-day EMA - 26-day EMA) / 26-day EMA) * 100, i.e. the MACD oscillator expressed as a percentage. `optInMAType` therefore **defaults to EMA** — the moving average Gerald Appel used for the original PPO/MACD; pass another type (e.g. `TA_MAType_SMA`) to override.

**Watch out.**
- **The input is assumed positive.** The slow moving average is the divisor. Near zero the divisor is small and the output very large; no error is returned. A series that reaches or crosses zero, such as an oscillator or a spread, has no meaningful result here.
- `optInMAType` applies to both the fast and slow moving average. `TA_MAType_MAMA` ignores its period argument, so with `optInMAType = TA_MAType_MAMA` the fast and slow MAs are identical, making the numerator — and therefore the output — zero at every bar.
- If the slow period is set smaller than the fast period, the two are swapped, as in `MACD`.

**See also.** `APO`, `MACD`, `MA`

### PSO — Premier Stochastic Oscillator

`talib.PSO(high, low, close, fastk_period=8, emaperiod=5)` → ndarray

Premier Stochastic Oscillator: a short-period Fast %K, recentred on zero and rescaled, double-smoothed and then squashed into the range -1 to +1. Leibfarth's reading is that the plain stochastic spends most of its life pinned at one end or the other, so the extremes stop meaning anything; the two exponential passes strip the bar-to-bar noise out of it, and the squash gives back a scale on which the extremes are rare again. Readings beyond ±0.9 are the extremes, and ±0.2 the band Leibfarth watches for the crossing back toward the middle.

| | |
| :-- | :-- |
| Inputs | `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInFastK_Period` → `fastk_period` | integer, default 8, 1–100000 — Time period for building the Fast-K line |
| `optInEMAPeriod` → `emaperiod` | integer, default 5, 1–100000 — Period of each of the two smoothing passes |
| Stability | Initial Unstable Period (Inherited from EMA, which PSO computes internally; tunable via EMA's unstable period.) |
| Version | TA-Lib 0.8.3 · flags: transcendental |

**Formula.** K = STOCHF(high, low, close, fastKPeriod) (Fast-K only) NSK = 0.1 * (K - 50) SS = EMA(EMA(NSK, emaPeriod), emaPeriod) PSO = (e^SS - 1) / (e^SS + 1) = tanh(SS / 2)

**Watch out.**
- The affine step comes before the smoothing, as the author's listing spells it. Smoothing first and recentring after is the same value in real arithmetic and differs in the last bit or two in doubles.
- The squash is computed as `tanh(SS/2)`, which is the published quotient rewritten. The quotient form is `inf/inf` once `SS` exceeds 709.78, which a bar whose close lies outside its own high/low range can reach; `tanh` saturates at ±1 instead.
- A Fast-K window whose range is zero reads 50, the midpoint, so a flat market reads PSO 0 rather than the near-extreme the Fast-K convention of 0 would give it. The flatness test is the one STOCHF applies, against the window's own extremes rather than a fixed band.
- Each exponential pass is seeded with a simple average of its own first inputs, the same seeding TA-Lib's EMA uses, and the second pass seeds on what the first publishes. `TA_SetUnstablePeriod(TA_FUNC_UNST_EMA, ...)` discards more of that warm-up, through both passes. Implementations seeding each pass from a single first sample differ over the transient and agree once it decays. Under the EMA variation `FIRST_BAR_SEED`, each is seeded with the first value it is fed instead.
- Leibfarth parameterises the smoothing as the square root of a longer period, 25 in his article. The length is taken here directly, as an integer, because the sources that follow the square root disagree over how to round it.

**See also.** `STOCHF`, `STOCH`, `SMI`, `WILLR`

### PSY — Psychological Line

`talib.PSY(real, timeperiod=12)` → ndarray

Psychological Line (PSY) measures the percentage of bars in a trailing window that closed strictly higher than the previous bar. Bounded in [0, 100], it tracks short-term buying sentiment: readings above 75 are commonly treated as overbought and readings below 25 as oversold.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 12, 1–100000 — Number of trailing bar-to-bar changes counted |
| Stability | Start-Independent |
| Version | TA-Lib 0.8.4 |

**Formula** (typeset at <https://ta-lib.org/functions/psy.html>):

```text
$$
\mathrm{PSY}_t = \frac{100}{N} \sum_{i=t-N+1}^{t} \mathbf{1}!\left[x_i > x_{i-1}\right]
$$

with $N$ = `optInTimePeriod`.
```

**Watch out.**
- A flat bar (`x[i] == x[i-1]`) is not counted as an up bar.
- Because each comparison uses the previous bar, the first output requires `optInTimePeriod + 1` input values.

**See also.** `CMOU`, `RSI`, `MOM`

### QSTICK — Qstick

`talib.QSTICK(open, close, timeperiod=10)` → ndarray

Tushar Chande and Stanley Kroll's Qstick (*The New Technical Trader*, 1994): a simple moving average of the candle body, close minus open. It measures how bullish or bearish the bodies have been over the window, independently of the wicks — above zero the bodies closed up on balance, below zero they closed down, and the zero-line crossings are the signal.

| | |
| :-- | :-- |
| Inputs | `inOpen` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 10, 1–100000 — Number of bars averaged. Default 10, matching Tulip Indicators and pandas-ta-classic. Other packages differ: TraderEvolution documents 1, and AmiBroker community code commonly uses 8. |
| Stability | Start-Independent |
| Version | TA-Lib 0.8.1 |

**Formula.** body_t = close_t - open_t; QSTICK_t = ( Σ body over the last `optInTimePeriod` bars ) / optInTimePeriod The moving average is a plain SMA, so there is no seeding convention and none of the cross-library divergence that comes with one. `optInTimePeriod` of 1 leaves the raw body.

**See also.** `CMO`, `IMI`, `MOM`, `SMA`

### ROC — Rate of change : ((price/prevPrice)-1)*100

`talib.ROC(real, timeperiod=10)` → ndarray

Rate-of-change momentum oscillator: the percent change of price versus the price optInTimePeriod bars earlier. Centered at zero with positive and negative values. Positive when price rose over the period, negative when it fell; magnitude scales the move.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 10, 1–100000 — Lookback distance to the prior price |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 |

**Formula.** ROC = ((price / prevPrice) - 1) * 100, where prevPrice = inReal[i - optInTimePeriod]

**Watch out.**
- **The input is assumed positive.** The price `optInTimePeriod` bars back is the divisor. Where it is exactly 0 the output is 0. Near zero the divisor is small and the output very large; no error is returned. A series that reaches or crosses zero, such as an oscillator or a spread, has no meaningful result here.

**See also.** `MOM`, `ROCP`, `ROCR`, `ROCR100`

### ROCP — Rate of change Percentage: (price-prevPrice)/prevPrice

`talib.ROCP(real, timeperiod=10)` → ndarray

Rate of change expressed as a fraction of the price optInTimePeriod bars ago. Normalized and centered at zero (positive or negative). >0 rising vs N bars ago, <0 falling; equals ROC/100.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 10, 1–100000 — Lookback distance to the previous price |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 |

**Formula.** ROCP = (price - prevPrice) / prevPrice, prevPrice = inReal[i - optInTimePeriod]

**Watch out.**
- **The input is assumed positive.** The price `optInTimePeriod` bars back is the divisor. Where it is exactly 0 the output is 0. Near zero the divisor is small and the output very large; no error is returned. A series that reaches or crosses zero, such as an oscillator or a spread, has no meaningful result here.

**See also.** `ROC`, `ROCR`, `ROCR100`, `MOM`

### ROCR — Rate of change ratio: (price/prevPrice)

`talib.ROCR(real, timeperiod=10)` → ndarray

Rate of Change Ratio: the ratio of the current price to the price optInTimePeriod bars ago. A momentum measure centered at 1. Always positive, centered at 1: >1 rising, <1 falling.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 10, 1–100000 — Lookback distance in bars for the prior price |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 |

**Formula.** ROCR = price / price[t - optInTimePeriod]

**Watch out.**
- **The input is assumed positive.** The price `optInTimePeriod` bars back is the divisor. Where it is exactly 0 the output is 0. Near zero the divisor is small and the output very large; no error is returned. A series that reaches or crosses zero, such as an oscillator or a spread, has no meaningful result here.

**See also.** `ROC`, `ROCP`, `ROCR100`, `MOM`

### ROCR100 — Rate of change ratio 100 scale: (price/prevPrice)*100

`talib.ROCR100(real, timeperiod=10)` → ndarray

Rate-of-change ratio scaled by 100: current price as a percentage of the price optInTimePeriod bars ago. Momentum measure centered at 100 and always positive. Above 100 = price rose vs n bars ago; below 100 = price fell.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 10, 1–100000 — Lookback distance (bars back) for the reference price |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 |

**Formula.** ROCR100_t = price_tprice_t-n × 100, where n = optInTimePeriod

**Watch out.**
- **The input is assumed positive.** The price `optInTimePeriod` bars back is the divisor. Where it is exactly 0 the output is 0. Near zero the divisor is small and the output very large; no error is returned. A series that reaches or crosses zero, such as an oscillator or a spread, has no meaningful result here.

**See also.** `ROCR`, `ROC`, `ROCP`, `MOM`

### RSI — Relative Strength Index

`talib.RSI(real, timeperiod=14)` → ndarray

Wilder's Relative Strength Index, a momentum oscillator bounded 0-100 from the ratio of average gains to average losses over the period. Used to gauge overbought/oversold conditions. >70 overbought, <30 oversold.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 14, 2–100000 — Lookback for the gain/loss averaging |
| Stability | Initial Unstable Period |
| Version | TA-Lib 0.4.0 |

**Formula** (typeset at <https://ta-lib.org/functions/rsi.html>):

```text
$$
\begin{aligned}
U_t &= \max(X_t - X_{t-1},\ 0)
   &  D_t &= \max(X_{t-1} - X_t,\ 0) [4pt]
\overline{U}_t &= \begin{cases}
    \operatorname{SMA}(U, n)_t                 & \text{if } t = n [4pt]
    \dfrac{(n-1)\,\overline{U}_{t-1} + U_t}{n} & \text{if } t > n
  \end{cases}
   &  \overline{D}_t &= \begin{cases}
    \operatorname{SMA}(D, n)_t                 & \text{if } t = n [4pt]
    \dfrac{(n-1)\,\overline{D}_{t-1} + D_t}{n} & \text{if } t > n
  \end{cases} [4pt]
\mathrm{RS}_t &= \frac{\overline{U}_t}{\overline{D}_t}
   &  \mathrm{RSI}_t &= 100 - \frac{100}{1 + \mathrm{RS}_t}
\end{aligned}
$$

where $X$ is the input series and $n$ the period.
```

**Watch out.**
- While the input has not changed since the first bar the call reads, there is neither a gain nor a loss and RSI is 0/0: the output is the neutral 50. Up to 0.8.1 it was 0, which read as oversold. Input that has only risen gives 100 and input that has only fallen gives 0.
- After a move, an unchanged input holds the last value until the two averages decay to rounding residue: about a thousand unchanged bars at period 2, about ten thousand at period 14. The output then drifts and settles on 50. Input that had only risen or only fallen stays at 100 or 0, except at period 2.

**See also.** `CMO`, `STOCHRSI`

### SI — Wilder Swing Index

`talib.SI(open, high, low, close, limitmove=3)` → ndarray

Wilder's Swing Index: one number rating each bar against the bar before it, from both bars' open and close and the current bar's high and low, signed by the direction of the swing. A strong close above the prior close on a wide range reads high and positive, a strong down swing reads high and negative. It is scaled against the limit move, the largest one-bar move the market allows, and stays between -100 and +100 while every move is within that limit. J. Welles Wilder Jr. introduced it in 1978 and trades its running total, ASI.

| | |
| :-- | :-- |
| Inputs | `inOpen` (positive, negative, zero) · `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInLimitMove` → `limitmove` | real, default 3, ≥ 0.00000001 — Limit move, the largest one-bar price move the index is scaled against, in price units |
| Stability | Start-Independent |
| Version | TA-Lib 0.8.3 |

**Formula** (typeset at <https://ta-lib.org/functions/si.html>):

```text
$$
\mathrm{SI}_t = 50 \cdot \frac{N_t}{R_t} \cdot \frac{K_t}{T}, \text{ or } 0 \text{ when } R_t = 0
$$

$$
N_t = (C_t - C_{t-1}) + \tfrac{1}{2}(C_t - O_t) + \tfrac{1}{4}(C_{t-1} - O_{t-1}) \qquad K_t = \max(a, b)
$$

$$
R_t = \begin{cases} a - \tfrac{1}{2}b + q & \text{if } a \ge b \text{ and } a \ge d \ b - \tfrac{1}{2}a + q & \text{else if } b \ge d \ d + q & \text{otherwise} \end{cases}
$$

where $a = |H_t - C_{t-1}|$, $b = |L_t - C_{t-1}|$, $d = |H_t - L_t|$, $q = \tfrac{1}{4}|C_{t-1} - O_{t-1}|$, and $T$ is `optInLimitMove` (Wilder writes it $L$).
```

**Watch out.**
- Wilder rounds each value to a whole number when working by hand; the output is not rounded.
- A bar that moves more than the limit move can read beyond -100 or +100; the output is not clamped.

**See also.** `ASI`, `WAD`, `TRANGE`, `BOP`

### SMI — Stochastic Momentum Index

`talib.SMI(high, low, close, timeperiod=13, fastperiod=2, slowperiod=25, signalperiod=9)` → tuple[2] of ndarray

Stochastic Momentum Index: where the close sits relative to the **midpoint** of the recent high/low range, double-smoothed. Lane's stochastic measures the close against the bottom of the range; Blau measures it against the middle, then smooths numerator and denominator separately with two exponential averages before dividing, which is what buys the low-lag, smooth-contoured curve. The result runs -100 to +100 rather than 0 to 100, so the zero line is the reference: positive means the close is above the midpoint of its range, negative below. Extreme readings mark overbought and oversold conditions, and crossings of the signal line are the usual trade trigger.

| | |
| :-- | :-- |
| Inputs | `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outSMI` · `outSMISignal` |
| `optInTimePeriod` → `timeperiod` | integer, default 13, 2–100000 — Period of the high/low range |
| `optInFastPeriod` → `fastperiod` | integer, default 2, 2–100000 — Period of the second smoothing, applied to the first |
| `optInSlowPeriod` → `slowperiod` | integer, default 25, 2–100000 — Period of the first smoothing, applied to the raw momentum |
| `optInSignalPeriod` → `signalperiod` | integer, default 9, 2–100000 — Smoothing period of the signal line |
| Stability | Initial Unstable Period (Inherited from EMA, which SMI computes internally; tunable via EMA's unstable period.) |
| Version | TA-Lib 0.8.1 |

**Formula.** HH = MAX(high, timePeriod); LL = MIN(low, timePeriod) num = close - 0.5 * (HH + LL); den = HH - LL SMI = 100 * EMA(EMA(num, slowPeriod), fastPeriod) / (0.5 * EMA(EMA(den, slowPeriod), fastPeriod)) Signal = EMA(SMI, signalPeriod)

**Watch out.**
- A window whose bars are all flat (every high equal to its low) leaves both the numerator and the denominator at zero. Rather than divide, SMI emits 0 there, its neutral value, as CCI and IMI emit theirs. Some implementations divide unguarded and return a non-finite value.
- Each exponential average is seeded with a simple average of its own first inputs, the same seeding TA-Lib's EMA uses, so the first published values converge toward an unlimited-history result rather than reproducing it exactly. `TA_SetUnstablePeriod(TA_FUNC_UNST_EMA, ...)` discards more of that warm-up. Implementations seeding from a single first sample — Tulip among them — differ over the transient and agree once it decays. Under the EMA variation `FIRST_BAR_SEED`, each is seeded with the first value it is fed instead.
- One output range covers both outputs, so the SMI values consumed by the signal line's own warm-up are not published.

**See also.** `STOCH`, `STOCHRSI`, `WILLR`, `MACD`

### SQZMOM — Squeeze Momentum and Level

`talib.SQZMOM(high, low, close, bbperiod=20, nbdev=2, kcperiod=20, factorwide=2, factornormal=1.5, factornarrow=1)` → tuple[2] of ndarray

John Carter's TTM Squeeze, in the form LazyBear published on TradingView in 2014. Volatility compression is read by comparing the Bollinger Bands against a Keltner Channel: when the bands sit inside the channel the market is coiled, and when they push outside it the coil has released. LazyBear replaced Carter's simple momentum with a linear regression of the close against a Donchian/SMA anchor, which is the histogram that StockCharts, ta4j and trading-signals compute, and pandas-ta with `lazybear=True`. "Squeeze Pro" tests the bands against three Keltner widths instead of one, so compression becomes a level rather than a boolean. `outSqueeze` carries that level: 3, 2 and 1 for the narrow, normal and wide channels, -1 once the bands are outside the wide channel, and 0 in between. The classic squeeze-on flag is `outSqueeze >= 2`, and with `wide == normal` the three states are exactly LazyBear's on / off / none.

| | |
| :-- | :-- |
| Inputs | `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outMomentum` · `outSqueeze` |
| `optInBBPeriod` → `bbperiod` | integer, default 20, 2–100000 — Number of bars in the Bollinger Band window |
| `optInNbDev` → `nbdev` | real, default 2, ≥ 0 — Number of standard deviations the Bollinger Bands are placed at |
| `optInKCPeriod` → `kcperiod` | integer, default 20, 2–100000 — Number of bars in the Keltner Channel, the true-range mean and the regression |
| `optInFactorWide` → `factorwide` | real, default 2, ≥ 0 — Keltner width, in true-range means, of the widest channel |
| `optInFactorNormal` → `factornormal` | real, default 1.5, ≥ 0 — Keltner width of the classic channel |
| `optInFactorNarrow` → `factornarrow` | real, default 1, ≥ 0 — Keltner width of the tightest channel |
| Stability | Start-Independent |
| Version | TA-Lib 0.8.3 |

**Formula.** With `b = optInBBPeriod` and `k = optInKCPeriod`: ``` BBU, BBL = SMA(close, b) +/- optInNbDev * STDDEV(close, b) KCM = SMA(close, k) BAND = SMA(TRANGE(high, low, close), k) DMID = MIDPRICE(high, low, k) DEV = close - ( DMID + KCM ) / 2 outMomentum = LINEARREG(DEV, k) inside(m) = BBL > KCM - m*BAND and BBU < KCM + m*BAND outSqueeze = 3 if inside(optInFactorNarrow) 2 if inside(optInFactorNormal) 1 if inside(optInFactorWide) -1 if BBL < KCM - optInFactorWide*BAND and BBU > KCM + optInFactorWide*BAND 0 otherwise ```

**Watch out.**
- `BAND` is the simple mean of the true range over `k` bars, not an ATR: no Wilder smoothing, and so no unstable period anywhere in this function.
- The anchor is written three ways across the sources — `avg(avg(HH,LL), SMA)`, `((HH+LL)/2 + SMA)/2` and `0.25*(HH+LL) + 0.5*SMA`. All three give the same double, because scaling by a power of two is exact.
- The three channels share a centre and `BAND >= 0`, so they nest: inside the narrow one implies inside the normal one implies inside the wide one. The ordinal is therefore monotone, and the factors are required only to be ordered `wide >= normal >= narrow >= 0`, not strictly. Factors out of that order are rejected with `TA_BAD_PARAM`.
- The momentum window is the Keltner period, as in LazyBear's script, pandas and trading-signals.
- The three chains that feed the outputs do not reach their first value together. The first output bar is the latest of them, so where `b` is much larger than `k` the momentum exists before the state does and is still withheld until both do. pandas emits the earlier momentum; a capture compared against it must start at the later bar.

**See also.** `BBANDS`, `KC`, `TRANGE`, `MIDPRICE`, `LINEARREG`

### STC — Schaff Trend Cycle

`talib.STC(real, fastperiod=23, slowperiod=50, cycleperiod=10)` → ndarray

Schaff Trend Cycle (Doug Schaff): a MACD line passed twice through a stochastic, each pass smoothed by half. Bounded 0 to 100, read against 25 and 75: turning up from below 25 is bullish, turning down from above 75 bearish.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInFastPeriod` → `fastperiod` | integer, default 23, 2–100000 — Period of the fast EMA |
| `optInSlowPeriod` → `slowperiod` | integer, default 50, 2–100000 — Period of the slow EMA |
| `optInCyclePeriod` → `cycleperiod` | integer, default 10, 2–100000 — Window of both stochastic stages |
| Stability | Initial Unstable Period (Tunable via STC's own unstable period and EMA's, which STC computes internally.) |
| Version | TA-Lib 0.8.3 |

**Formula.** MACD[t] = EMA(x, fast)[t] - EMA(x, slow)[t] Frac1[t] = 100 * (MACD[t] - min(MACD, cycle)) / (max(MACD, cycle) - min(MACD, cycle)) PF[t] = PF[t-1] + 0.5 * (Frac1[t] - PF[t-1]) Frac2[t] = 100 * (PF[t] - min(PF, cycle)) / (max(PF, cycle) - min(PF, cycle)) STC[t] = PFF[t] = PFF[t-1] + 0.5 * (Frac2[t] - PFF[t-1]) min and max are taken over the last cycle values, current one included. When a range is zero, the fraction keeps its previous value (0 before any). Each smoother starts on its first input.

**Watch out.**
- The smoothing factor is fixed at 0.5, as in Schaff's published code.
- The MACD line is TA-Lib's: both EMAs are seeded with a simple average over windows ending on the same bar. The published code runs the EMAs from the first bar of the data. Under the EMA variation `FIRST_BAR_SEED`, both are seeded with the first bar.
- If the slow period is set smaller than the fast period, the two are swapped, as in `MACD`.
- Being recursive, an output depends on how much history precedes it. The unstable period warms the two smoothers; the EMA unstable period warms the MACD line.

**See also.** `MACD`, `STOCHF`, `STOCHRSI`

### STOCH — Stochastic

`talib.STOCH(high, low, close, fastk_period=5, slowk_period=3, slowk_matype=MA_Type.SMA, slowd_period=3, slowd_matype=MA_Type.SMA)` → tuple[2] of ndarray

Slow Stochastic oscillator: locates the close within the high-low range over a lookback period, then double-smooths it. Returns the Slow-%K and Slow-%D lines. SlowK/SlowD > 80 overbought, < 20 oversold; %K crossing %D signals momentum shifts.

| | |
| :-- | :-- |
| Inputs | `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outSlowK` · `outSlowD` |
| `optInFastK_Period` → `fastk_period` | integer, default 5, 1–100000 — Lookback window for the raw %K high-low range |
| `optInSlowK_Period` → `slowk_period` | integer, default 3, 1–10000 — Smoothing period turning FastK into SlowK |
| `optInSlowK_MAType` → `slowk_matype` | MAType, default SMA (0), any MAType — MA type used to smooth into SlowK |
| `optInSlowD_Period` → `slowd_period` | integer, default 3, 1–10000 — Smoothing period for the SlowD signal line |
| `optInSlowD_MAType` → `slowd_matype` | MAType, default SMA (0), any MAType — MA type used for the SlowD line |
| Stability | Depends on MA Type (This function's default, SMA, is start-independent.) |
| Version | TA-Lib 0.4.0 |

**Formula.** FastK = 100*(Close - LL_n)/(HH_n - LL_n), n = FastK_Period (LL/HH = lowest low / highest high over n) SlowK = MA(FastK, SlowK_Period, SlowK_MAType) SlowD = MA(SlowK, SlowD_Period, SlowD_MAType)

**Watch out.**
- When the high-low range over the window is zero, the raw stochastic is set to 0 instead of being undefined.

**See also.** `STOCHF`, `STOCHRSI`, `MA`

### STOCHF — Stochastic Fast

`talib.STOCHF(high, low, close, fastk_period=5, fastd_period=3, fastd_matype=MA_Type.SMA)` → tuple[2] of ndarray

Fast Stochastic Oscillator: the raw %K line and its moving-average-smoothed %D line. Unlike STOCH (which slows both lines), STOCHF returns the unsmoothed FastK and FastD. Oscillates 0-100; >80 overbought, <20 oversold.

| | |
| :-- | :-- |
| Inputs | `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outFastK` · `outFastD` |
| `optInFastK_Period` → `fastk_period` | integer, default 5, 1–100000 — Lookback window for the highest-high/lowest-low of Fast-K |
| `optInFastD_Period` → `fastd_period` | integer, default 3, 1–10000 — Smoothing period for the Fast-D line |
| `optInFastD_MAType` → `fastd_matype` | MAType, default SMA (0), any MAType — Moving-average type used to smooth Fast-D |
| Stability | Depends on MA Type (This function's default, SMA, is start-independent.) |
| Version | TA-Lib 0.4.0 |

**Formula.** FastK = 100 * (Close - LowestLow) / (HighestHigh - LowestLow), over the last FastK_Period bars (incl. today) FastD = MA(FastK, FastD_Period, FastD_MAType)

**Watch out.**
- When the high-low range over the window is zero, %K is set to 0 instead of being undefined.

**See also.** `STOCH`, `STOCHRSI`, `MA`

### STOCHRSI — Stochastic Relative Strength Index

`talib.STOCHRSI(real, timeperiod=14, fastk_period=5, fastd_period=3, fastd_matype=MA_Type.SMA)` → tuple[2] of ndarray

Applies the Fast Stochastic (STOCHF) oscillator to an RSI series instead of price, measuring where RSI sits within its recent min/max range. Oscillates 0-100; high = RSI near its recent top, low = near its recent bottom.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outFastK` · `outFastD` |
| `optInTimePeriod` → `timeperiod` | integer, default 14, 2–100000 — RSI period |
| `optInFastK_Period` → `fastk_period` | integer, default 5, 1–100000 — Lookback window for the RSI min/max stochastic |
| `optInFastD_Period` → `fastd_period` | integer, default 3, 1–10000 — Smoothing period for %D |
| `optInFastD_MAType` → `fastd_matype` | MAType, default SMA (0), any MAType — MA type used to smooth %D |
| Stability | Initial Unstable Period (Inherited from RSI, which STOCHRSI computes internally; tunable via RSI's unstable period. The MA type selected may add one of its own.) |
| Version | TA-Lib 0.4.0 |

**Formula.** rsi = RSI(inReal, optInTimePeriod) FastK = 100 * (rsi_t - min(rsi, FastK_Period)) / (max(rsi, FastK_Period) - min(rsi, FastK_Period)) FastD = MA(FastK, FastD_Period, FastD_MAType)

**Watch out.**
- To reproduce the original article's unsmoothed Stochastic RSI, set the RSI period equal to the %K period and read the raw %K output.
- When the RSI's recent range is zero, %K is set to 0 instead of being undefined.

**See also.** `RSI`, `STOCHF`, `STOCH`, `MA`

### TRIX — 1-day Rate-Of-Change (ROC) of a Triple Smooth EMA

`talib.TRIX(real, timeperiod=30)` → ndarray

1-day Rate-Of-Change of a triple-smoothed EMA of the input. Momentum oscillator that filters out price moves shorter than the chosen period. Oscillates around zero; sign, zero-crossings and slope signal momentum direction.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 30, 1–100000 — EMA period used at each of the three smoothing passes |
| Stability | Initial Unstable Period (Inherited from EMA, which TRIX computes internally; tunable via EMA's unstable period.) |
| Version | TA-Lib 0.4.0 |

**Formula.** E1 = EMA(inReal, n); E2 = EMA(E1, n); E3 = EMA(E2, n); TRIX = ROC_1(E3) = 100 * (E3_today/E3_yesterday - 1)

**Watch out.**
- **The input is assumed positive.** The previous triple-smoothed value is the divisor. Near zero the divisor is small and the output very large; no error is returned. A series that reaches or crosses zero, such as an oscillator or a spread, has no meaningful result here.
- The final rate-of-change step yields 0 when the previous smoothed value is exactly zero, rather than being undefined.

**See also.** `EMA`, `ROC`, `ROCR`, `TEMA`

### TSI — True Strength Index

`talib.TSI(real, firstperiod=25, secondperiod=13)` → ndarray

True Strength Index: William Blau's double-smoothed momentum oscillator. The one-bar price change is smoothed twice with exponential averages, and the same pair of averages is applied to the magnitude of that change; the ratio of the two is scaled by 100. Dividing the smoothed signed momentum by the smoothed absolute momentum normalises the reading, so the result is bounded by -100 and +100 and comparable across instruments. The double smoothing is what separates it from a raw momentum plot: the curve is smooth enough to read while keeping far less lag than a single average of the same total length. Zero is the reference line — positive means the smoothed momentum is net upward, negative net downward — and its crossings are the usual trade trigger. Extreme readings mark overbought and oversold conditions, and divergence against price is the classic Blau reading. A signal line is not part of the output; apply `EMA` to `outReal` to obtain one, since no source agrees on its period.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInFirstPeriod` → `firstperiod` | integer, default 25, 2–100000 — Period of the first smoothing, applied to the raw momentum |
| `optInSecondPeriod` → `secondperiod` | integer, default 13, 2–100000 — Period of the second smoothing, applied to the first |
| Stability | Initial Unstable Period (Inherited from EMA, which TSI computes internally; tunable via EMA's unstable period.) |
| Version | TA-Lib 0.8.1 |

**Formula.** m = close - previous close TSI = 100 * EMA(EMA(m, firstPeriod), secondPeriod) / EMA(EMA(|m|, firstPeriod), secondPeriod) The first period is applied first, to the raw change; the second smooths its result. The order matters: the two averages do not commute, because each is seeded from a simple average of its own inputs.

**Watch out.**
- An input whose every change is exactly zero leaves both the numerator and the denominator at zero. Rather than divide, TSI emits 0 there, its neutral value, as CCI and IMI emit theirs. Some implementations divide unguarded and return a non-finite value.
- Each exponential average is seeded with a simple average of its own first inputs, the same seeding TA-Lib's EMA uses, so the first published values converge toward an unlimited-history result rather than reproducing it exactly. `TA_SetUnstablePeriod(TA_FUNC_UNST_EMA, ...)` discards more of that warm-up. Implementations seeding from a single first sample — trading-signals among them — differ over the transient and agree once it decays. Under the EMA variation `FIRST_BAR_SEED`, each is seeded with the first value it is fed instead.
- The parameters are named by the order they are applied in, not fast and slow. Blau's published pair applies the longer average first, the inverse of the differenced fast/slow pairs elsewhere in the library, so swapping them silently returns a different indicator with the same lookback.

**See also.** `SMI`, `MACD`, `CMO`, `RSI`

### ULTOSC — Ultimate Oscillator

`talib.ULTOSC(high, low, close, timeperiod1=7, timeperiod2=14, timeperiod3=28)` → ndarray

Ultimate Oscillator: momentum indicator combining buying-pressure/true-range ratios over three time periods into one 0-100 weighted average. Blends short-, medium-, and long-term momentum to damp single-period noise. Ranges 0-100; conventionally >70 overbought, <30 oversold.

| | |
| :-- | :-- |
| Inputs | `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInTimePeriod1` → `timeperiod1` | integer, default 7, 1–100000 — Bars for one averaging window |
| `optInTimePeriod2` → `timeperiod2` | integer, default 14, 1–100000 — Bars for another averaging window |
| `optInTimePeriod3` → `timeperiod3` | integer, default 28, 1–100000 — Bars for another averaging window |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 |

**Formula.** trueLow = min(low, prevClose); BP = close - trueLow TR = max(high-low, |prevClose-high|, |prevClose-low|) avg_n = (sum BP over n bars) / (sum TR over n bars) ULTOSC = 100 * (4*avg_short + 2*avg_mid + avg_long) / 7

**Watch out.**
- The three periods are sorted internally, so the 4/2/1 weighting always applies to the shortest, middle, and longest period regardless of the order in which you pass them.

**See also.** `ATR`, `TRANGE`, `RSI`

### VHF — Vertical Horizontal Filter

`talib.VHF(real, timeperiod=28)` → ndarray

Vertical Horizontal Filter: Adam White's trend-versus-range filter, the range a window covered divided by the path it actually travelled. Bounded in [0,1]. Values near 1 mean the market covered most of its path in one direction (trending); values near 0 mean it retraced repeatedly and went nowhere (choppy). Like ADX it measures trend *strength*, not direction, but it uses no smoothing and carries no recursion. A common use is regime selection: run trend-following logic while VHF is high, oscillator logic while it is low.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 28, 2–100000 — Number of trailing closes spanned by the range |
| Stability | Start-Independent |
| Version | TA-Lib 0.8.1 |

**Formula.** num = MAX(C[t-optInTimePeriod+1..t]) - MIN(C[t-optInTimePeriod+1..t]), the range spanned by the `optInTimePeriod` most recent closes. den = SUM( |C[j] - C[j-1]| ) for j = t-optInTimePeriod+1 .. t, the total absolute movement over the same number of changes, which therefore reaches one close further back. VHF = num / den. The two windows are deliberately not co-terminal: the extrema span `optInTimePeriod` closes, the changes consume one more. Because `num` is the distance between two points the changes connect, `num <= den` always, so the result never leaves [0,1].

**Watch out.**
- A window whose closes are all identical has no vertical movement and no horizontal movement. VHF reports 0 there. Other libraries differ: Tulip Indicators leaves the division unguarded and emits NaN, pandas-ta-classic perturbs the numerator and emits +Inf.
- Adam White later described an 18-bar VHF smoothed by a 6-bar moving average. That variant is not implemented here; apply a moving average to `outReal` to obtain it.

**See also.** `ADX`, `CMO`, `CMOU`

### VORTEX — Vortex Indicator

`talib.VORTEX(high, low, close, timeperiod=14)` → tuple[2] of ndarray

Vortex Indicator: Etienne Botes and Douglas Siepman's two-line trend indicator (*Technical Analysis of Stocks & Commodities* 28:1, January 2010). Positive and negative "vortex movement" — the reach from today's high to yesterday's low and from today's low to yesterday's high — each summed over the period and normalized by the summed true range. A +VI line crossing above −VI is the bullish signal the authors describe; the two lines are conventionally plotted together.

| | |
| :-- | :-- |
| Inputs | `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outPlusVI` · `outMinusVI` |
| `optInTimePeriod` → `timeperiod` | integer, default 14, 1–100000 — Number of bars in the rolling sums |
| Stability | Start-Independent |
| Version | TA-Lib 0.8.1 |

**Formula.** Per bar, `TR[i] = max(H[i]−L[i], |C[i−1]−H[i]|, |C[i−1]−L[i]|)` (exactly `TRANGE`), `VMP[i] = |H[i] − L[i−1]|` and `VMM[i] = |L[i] − H[i−1]|`. Then `+VI = SUM(VMP, n) / SUM(TR, n)` and `−VI = SUM(VMM, n) / SUM(TR, n)`. No smoothing, no recursion, no seeding — three rolling sums over per-bar terms. Every source (the original TASC article, StockCharts, Wikipedia, TradingView) states the identical formula; the only cross-source difference is the suggested period (14 vs Wikipedia's worked 21). A window whose every bar is flat sums the true range to zero; both lines then emit 0.0, the convention the external implementations share.

**Watch out.**
- Bar 0 has no term (all three need a prior bar) and is consumed exactly as `TRANGE` consumes it, so the first output sits at index `optInTimePeriod`, not `optInTimePeriod − 1`.
- Not start-dependent: each output depends only on the finite trailing window. No unstable period.

**See also.** `TRANGE`, `PLUS_DI`, `MINUS_DI`, `ADX`

### WAD — Williams' Accumulation/Distribution

`talib.WAD(high, low, close)` → ndarray

Williams' Accumulation/Distribution: a cumulative line meant to expose whether a security is quietly under accumulation (informed buying) or distribution (informed selling) beneath the surface of price. Larry Williams built it to catch that shift before price confirms it — traders watch for the line to diverge from price, since a line that keeps rising while price stalls or falls points to accumulation, and one that stalls while price pushes to a new high points to distribution. **It consumes no volume.** Larry Williams' original multiplies each move by that bar's volume; Steven Achelis published the modification that drops the multiplier (*Technical Analysis from A to Z*, 2nd ed., p.368), and the industry kept Williams' name on that no-volume form. That industry-wide decision is enough for TA-Lib to ship the same form under the same name. What remains once the multiplier is dropped is a signed close-to-close move measured on the true range, so it is grouped as a momentum indicator, not a volume one.

| | |
| :-- | :-- |
| Inputs | `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outReal` |
| Parameters | none |
| Stability | Path-Dependent |
| Version | TA-Lib 0.8.1 |

**Formula.** For each bar t: ``` TRH_t = max(close_t-1, high_t) TRL_t = min(close_t-1, low_t) if close_t > close_t-1 then AD_t = close_t - TRL_t if close_t < close_t-1 then AD_t = close_t - TRH_t otherwise AD_t = 0 WAD_t = WAD_t-1 + AD_t ``` The first bar of the requested range has no previous close, so the first output is always AD_t = 0. A different `startIdx` shifts WAD's whole line by a constant.

**See also.** `AD`, `ADOSC`, `NVI`, `OBV`, `PVI`

### WAVETREND — WaveTrend Oscillator

`talib.WAVETREND(high, low, close, channelperiod=10, averageperiod=21, signalperiod=4)` → tuple[2] of ndarray

WaveTrend Oscillator: how far the typical price sits from its own exponential average, divided by an exponential average of that distance and by Lambert's CCI constant, then smoothed. The reading is the plain stochastic's complaint answered a different way — rather than bounding the oscillator by construction, it scales it by how far price has recently been travelling, so the same numeric level means the same thing in a quiet market and a fast one. The oscillator line and its short simple average cross; the crossings that matter are the ones beyond the extremes, which the author draws at ±53 and ±60.

| | |
| :-- | :-- |
| Inputs | `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outWT1` · `outWT2` |
| `optInChannelPeriod` → `channelperiod` | integer, default 10, 2–100000 — Period of the price channel, used by both the average and the deviation |
| `optInAveragePeriod` → `averageperiod` | integer, default 21, 1–100000 — Smoothing for the oscillator line |
| `optInSignalPeriod` → `signalperiod` | integer, default 4, 1–100000 — Period of the simple average making the signal line |
| Stability | Initial Unstable Period (Inherited from EMA, which WAVETREND computes internally; tunable via EMA's unstable period.) |
| Version | TA-Lib 0.8.3 |

**Formula.** ap = (high + low + close) / 3 esa = EMA(ap, channelPeriod) d = EMA(|ap - esa|, channelPeriod) ci = (ap - esa) / (0.015 * d) WT1 = EMA(ci, averagePeriod) WT2 = SMA(WT1, signalPeriod)

**Watch out.**
- The middle stage is an exponential CCI, not `TA_CCI`: CCI averages with a simple moving average and takes the mean deviation around that window's own average, where this uses two exponential averages.
- On a market that has stopped moving, the exponential average stops moving too — once its step falls under half an ulp it freezes, a few ulps away from the price. That frozen gap is a real non-zero distance, so dividing by its own average walks the oscillator to ±66.67, an extreme reading produced by nothing but rounding. This answers 0 instead, by taking the distance as zero whenever the price and its average both repeat. Implementations without that test drift to the extreme on flat data, at a bar that depends on their arithmetic.
- A zero divisor is tested on the scaled deviation, the quantity the division actually uses, and answers the neutral 0 rather than dividing.
- Each exponential average is seeded with a simple average of its own first inputs, the same seeding TA-Lib's EMA uses, and each seeds on what the stage before it publishes. `TA_SetUnstablePeriod(TA_FUNC_UNST_EMA, ...)` discards more of that warm-up, and it counts three times because there are three exponential stages. Under the EMA variation `FIRST_BAR_SEED`, each is seeded with the first value it is fed instead.
- The difference the author also plots is `TA_SUB(outWT1, outWT2)`.

**See also.** `CCI`, `SMI`, `STOCHRSI`, `TSI`

### WILLR — Williams' %R

`talib.WILLR(high, low, close, timeperiod=14)` → ndarray

Williams' %R momentum oscillator over a rolling period, bounded in [-100, 0]. Measures where the current close sits relative to the high-low range of the last N bars. Near 0 = close at period high (overbought); near -100 = close at period low (oversold).

| | |
| :-- | :-- |
| Inputs | `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 14, 2–100000 — Lookback bars for the high/low range |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 |

**Formula.** %R = ((highestHigh - close) / (highestHigh - lowestLow)) * -100 over the trailing optInTimePeriod bars, clamped to [-100, 0]; if highestHigh == lowestLow, output 0.

**See also.** `STOCH`, `STOCHF`, `MINMAX`
