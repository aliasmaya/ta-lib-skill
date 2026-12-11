# Volatility Indicators — 14 functions

Range- and dispersion-based measures: how much price moves, not which way.

Source: <https://ta-lib.org/functions/#volatility-indicators> · Python: `talib.<NAME>`

## Index

| Function | Summary | Inputs | Outputs | Stability | Version |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [ADR](#adr) | Average Day Range: the arithmetic mean of the last `optInTimePeriod` bar ranges, high minus low. It answ… | high, low | 1 | start-indep. | 0.8.1 |
| [ATR](#atr) | Wilder-smoothed average of the True Range over a period, measuring price volatility regardless of direct… | high, low, close | 1 | unstable | 0.4.0 |
| [BBW](#bbw) | Bollinger BandWidth: the distance between the upper and lower Bollinger Bands as a percentage of the mid… | real | 1 | MA-type | 0.8.3 |
| [CVI](#cvi) | Chaikin's Volatility: Marc Chaikin's reading of how fast a market's daily trading range is widening or n… | high, low | 1 | unstable | 0.8.1 |
| [MASSI](#massi) | Mass Index: Donald Dorsey's non-directional measure of how the trading range itself is expanding or cont… | high, low | 1 | unstable | 0.8.1 |
| [MAXDD](#maxdd) | The largest percent decline from a running peak to a later value within each N-bar window. It reads the… | real | 1 | start-indep. | 0.8.5* |
| [NATR](#natr) | Average True Range expressed as a percentage of the current close, making volatility comparable across p… | high, low, close | 1 | unstable | 0.4.0 |
| [PERCENTB](#percentb) | Bollinger Bands %B: where the input sits relative to its Bollinger Bands, 0 at the lower band and 1 at t… | real | 1 | MA-type | 0.8.3 |
| [ROGERSSATCHELL](#rogerssatchell) | Rogers-Satchell volatility: a range-based estimator that reads one bar's open, high, low and close as a… | open, high, low, close | 1 | start-indep. | 0.8.3 |
| [RVI](#rvi) | Relative Volatility Index: Donald Dorsey's volatility oscillator, built exactly like RSI except that the… | real | 1 | unstable | 0.8.1 |
| [RVIR](#rvir) | Relative Volatility Index, refined form: Donald Dorsey's 1995 revision of his own indicator, which runs… | high, low | 1 | unstable | 0.8.3 |
| [TRANGE](#trange) | True Range: the greatest of today's high-low span and the two gaps between yesterday's close and today's… | high, low, close | 1 | start-indep. | 0.4.0 |
| [ULCER](#ulcer) | Peter Martin's Ulcer Index: the root mean square of the percent drawdowns from the highest earlier value… | real | 1 | start-indep. | 0.8.4 |
| [ULCER_ROLL](#ulcer_roll) | The Ulcer Index over a rolling high: the root mean square of the last N percent drawdowns, each taken fr… | real | 1 | start-indep. | 0.8.4 |

\* not yet in ta-lib-python 0.8.4.

## Details

### ADR — Average Day Range

`talib.ADR(high, low, timeperiod=14)` → ndarray

Average Day Range: the arithmetic mean of the last `optInTimePeriod` bar ranges, high minus low. It answers how far price travels *within* a bar, and is read as a volatility budget — a stop or a target much smaller than ADR is inside the noise the instrument produces on an ordinary bar, one much larger asks for a move that rarely happens. Same family as ATR, and deliberately the narrower member: the range excludes the overnight gap, so on a gapping instrument ADR is systematically smaller than ATR. Having both is the point.

| | |
| :-- | :-- |
| Inputs | `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 14, 1–100000 — Number of bar ranges averaged. Published conventions differ and none is authoritative: TradingView's ADR indicator page works its example over 7 bars, TC2000's over 10, and the Qullamaggie screener community reads "ADR" as 20. The value shipped here is ATR's, so the two volatility measures are comparable out of the box. |
| Stability | Start-Independent |
| Version | TA-Lib 0.8.1 |

**Formula.** Range_t = High_t - Low_t; ADR_t = ( Σ Range over the last `optInTimePeriod` bars ) / optInTimePeriod The average is a plain SMA, so there is no seeding convention and none of the cross-library divergence that comes with one.

**Watch out.**
- The mean of the ranges, not the difference of the means. `SMA(high) - SMA(low)` is algebraically the same quantity and is what both TradingView pages spell, but it subtracts two price-magnitude averages to reach a range-magnitude answer and inherits the larger scale's rounding; TC2000's `AVG(H-L, x)` and kand's `SMA(High-Low, period)` spell the form implemented here.
- The "day" is not a calendar day or a trading session. No TA-Lib function takes a timestamp or a session boundary, so the bars the caller passes *are* the days — pass daily bars for a daily range, hourly bars for an hourly one. This is the convention VWAP already ships under.
- `high` below `low` is not rejected. The library validates ranges and parameters, not price sanity, so a bar entered upside down contributes a negative range and the average simply comes out lower, possibly negative, with no error.
- Not the width of a Donchian channel. `MAX(high, n) - MIN(low, n)` is how far the window's extremes lie apart; ADR is the mean of the per-bar ranges, which is smaller whenever the window trends. `DONCHIAN` ships the two extremes that width is built from, not the width itself.
- The request this function answers (`TA-Lib/ta-lib-python#575`) named "Average Day Range" but the freqtrade code behind it computes `MAX(close, 24) - MIN(close, 24)`, a channel width on the closes with no averaging and no high/low. That is a different series and already reachable, as `TA_SUB(TA_MAX(close, 24), TA_MIN(close, 24))`.
- No percentage form is emitted. The two published ones disagree by more than 20% on ordinary data — Qullamaggie's `100 · (SMA(high/low, 20) - 1)` averages ratios, TradingView's `(SMA(high, 14) - SMA(low, 14)) / close · 100` takes a ratio of averages — so picking one silently would ship a second indicator under this one's name.

**See also.** `ATR`, `DONCHIAN`, `NATR`, `QSTICK`, `TRANGE`

### ATR — Average True Range

`talib.ATR(high, low, close, timeperiod=14)` → ndarray

Wilder-smoothed average of the True Range over a period, measuring price volatility regardless of direction. Higher ATR means greater volatility; no directional bias.

| | |
| :-- | :-- |
| Inputs | `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 14, 1–100000 — Smoothing period |
| Stability | Initial Unstable Period |
| Version | TA-Lib 0.4.0 |

**Formula.** TR_t = max(high-low, |prevClose-high|, |prevClose-low|) ATR seed = simple average of first `period` TR values ATR_t = (ATR_t-1 * (period-1) + TR_t) / period

**See also.** `TRANGE`, `NATR`, `SMA`, `EMA`

### BBW — Bollinger BandWidth

`talib.BBW(real, timeperiod=20, nbdevup=2, nbdevdn=2, matype=MA_Type.SMA)` → ndarray

Bollinger BandWidth: the distance between the upper and lower Bollinger Bands as a percentage of the middle band. Low values mark contracting volatility, the setup John Bollinger calls the Squeeze; high values mark expanding volatility.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 20, 2–10000 — Periods for the MA and standard deviation |
| `optInNbDevUp` → `nbdevup` | real, default 2, any real — Standard-deviation multiplier for the upper band |
| `optInNbDevDn` → `nbdevdn` | real, default 2, any real — Standard-deviation multiplier for the lower band |
| `optInMAType` → `matype` | MAType, default SMA (0), any MAType — Moving-average type for the middle band |
| Stability | Depends on MA Type (This function's default, SMA, is start-independent.) |
| Version | TA-Lib 0.8.3 |

**Formula** (typeset at <https://ta-lib.org/functions/bbw.html>):

```text
$$
\mathrm{BBW}_t = 100 \cdot \frac{\mathrm{upper}_t - \mathrm{lower}_t}{\mathrm{middle}_t}, \text{ or } 0 \text{ when } \mathrm{middle}_t = 0
$$

where $\mathrm{upper}_t$, $\mathrm{middle}_t$ and $\mathrm{lower}_t$ are the `BBANDS` bands of $X$ with period $n$, moving-average type $\text{matype}$ and deviation multipliers $k_{\text{up}}$, $k_{\text{dn}}$. Since both bands sit on the middle band, $\mathrm{BBW}_t = 100\,(k_{\text{up}} + k_{\text{dn}})\,\sigma_t / \mathrm{middle}_t$, with $\sigma_t$ the population standard deviation of the last $n$ values of $X$.
```

**Watch out.**
- **The input is assumed positive.** The middle band is the divisor. Where it is exactly 0 the output is 0. Near zero the divisor is small and the output very large; no error is returned. A series that reaches or crosses zero, such as an oscillator or a spread, has no meaningful result here.
- With Bollinger's settings (a simple moving average and two deviations on each side) BBW is 400 times the window's coefficient of variation: its standard deviation divided by its mean.
- The two deviation multipliers enter only through their sum.
- The result is in percent: 10 means the bands are 10% of the middle band apart.
- Any `optInMAType` other than SMA is a TA-Lib generalisation, as it is for BBANDS: the deviation stays the population standard deviation about the simple mean.
- Wherever the middle band is not 0, BBW is bit for bit `((upper - lower) / middle) * 100` computed from BBANDS' own outputs.

**See also.** `BBANDS`, `PERCENTB`, `STDDEV`, `NATR`

### CVI — Chaikin's Volatility

`talib.CVI(high, low, timeperiod=10, rocperiod=10)` → ndarray

Chaikin's Volatility: Marc Chaikin's reading of how fast a market's daily trading range is widening or narrowing. The high-low spread is smoothed by an exponential moving average, and the indicator reports the percent that average has changed over a lookback of its own. Read it as a rate of expansion. Positive means the smoothed range is wider than it was; negative means it has contracted. Chaikin's own interpretation is contrarian on the fast side: a range that widens sharply over a short span is typical of the panic near a market bottom, while a range that narrows steadily over a long span is typical of a market topping out. It measures range, not direction, so it says nothing about which way price is heading.

| | |
| :-- | :-- |
| Inputs | `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 10, 2–100000 — Number of bars in the exponential average of the high-low spread |
| `optInROCPeriod` → `rocperiod` | integer, default 10, 1–100000 — How many bars back the percent change reaches |
| Stability | Initial Unstable Period (Inherited from EMA, which CVI computes internally; tunable via EMA's unstable period.) |
| Version | TA-Lib 0.8.1 |

**Formula.** HL = high - low E = EMA( HL, optInTimePeriod ) CVI = 100 * ( E - E[optInROCPeriod bars ago] ) / E[optInROCPeriod bars ago] The inner average is the standard TA-Lib EMA: smoothing factor 2 / (optInTimePeriod + 1), seeded with the simple average of the first optInTimePeriod spreads.

**Watch out.**
- The averaging length and the rate-of-change length are independent, as in Achelis's relay of the author ("an exponential moving average of the difference between the daily high and low prices ... then the percent that this moving average has changed over a specified time period") and in the MathWorks `chaikvolat` signature. Implementations that expose a single length are the special case where both are set to the same value.
- Some vendors default the rate-of-change length to 12 rather than to Achelis's recommendation, which is the same for both lengths.
- A window whose bars are all exactly flat, high equal to low, leaves the lagged average at zero. CVI reports 0 there. Tulip Indicators and pandas-ta-classic leave the division unguarded and emit NaN; trading-signals returns 0, as here.
- Implementations disagree on how the inner EMA is seeded. TA-Lib uses its own EMA convention, the simple average of the first `optInTimePeriod` spreads, where Tulip Indicators and trading-signals seed from a single raw spread and converge to these values only after many bars. Under the EMA variation `FIRST_BAR_SEED`, TA-Lib seeds it with the first spread instead.
- CVI inherits EMA's unstable period rather than owning one: `TA_SetUnstablePeriod(TA_FUNC_UNST_EMA, ...)` moves CVI's first output too.

**See also.** `ATR`, `NATR`, `TRANGE`, `EMA`, `ROCP`

### MASSI — Mass Index

`talib.MASSI(high, low, fastperiod=9, slowperiod=25)` → ndarray

Mass Index: Donald Dorsey's non-directional measure of how the trading range itself is expanding or contracting. The high-low range is smoothed by an exponential moving average, that average is smoothed again by a second one of the same length, and the ratio of the first to the second is summed over a trailing window. Read it as a bulge detector, not a direction. A ratio above one means the range is widening faster than its own smoothing can absorb, so the sum rises; a narrowing range pulls it back down. Dorsey's own rule is the "reversal bulge": the index rising above 27, then falling back under 26.5, warns that the prevailing trend is about to reverse. Which way it reverses has to come from a trend indicator, because the Mass Index has no sign of its own.

| | |
| :-- | :-- |
| Inputs | `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInFastPeriod` → `fastperiod` | integer, default 9, 2–100000 — Number of bars in each of the two exponential averages of the high-low range |
| `optInSlowPeriod` → `slowperiod` | integer, default 25, 2–100000 — Number of bars the ratio is summed over |
| Stability | Initial Unstable Period (Inherited from EMA, which MASSI computes internally; tunable via EMA's unstable period.) |
| Version | TA-Lib 0.8.1 |

**Formula.** HL = high - low single = EMA( HL, optInFastPeriod ) double = EMA( single, optInFastPeriod ) MASSI = SUM( single / double, optInSlowPeriod ) Both averages are the standard TA-Lib EMA: smoothing factor 2 / (optInFastPeriod + 1), seeded with the simple average of the first optInFastPeriod inputs of that stage.

**Watch out.**
- The two periods are not interchangeable and are never swapped: `optInFastPeriod` is the length of both exponential averages, `optInSlowPeriod` the length of the summation window. Some implementations reorder them when the summation window is the shorter of the two; this one does not.
- A window in which every bar is exactly flat, high equal to low, leaves both averages at zero. The ratio is reported as 1 there, its continuous limit, so a flat market yields exactly `optInSlowPeriod` rather than a spurious zero.
- Implementations disagree on how the exponential averages are seeded. TA-Lib uses its own EMA convention, the simple average of the first `optInFastPeriod` inputs, where Tulip Indicators, ta4j and trading-signals seed from a single raw value and converge to these values only after many bars. Published sample vectors, including the one in Achelis, are seeded that way and match only in the tail. Under the EMA variation `FIRST_BAR_SEED`, each is seeded with the first value it is fed instead.
- MASSI inherits EMA's unstable period rather than owning one, and inherits it twice: when `TA_FUNC_UNST_EMA`, set to a count or to an Auto level, discards `u` bars from an EMA of `optInFastPeriod`, MASSI's first output moves by 2u.

**See also.** `CVI`, `ATR`, `NATR`, `TRANGE`, `EMA`, `SUM`

### MAXDD — Rolling Maximum Drawdown

> Not in ta-lib-python 0.8.4 — Not in ta-lib-python 0.8.4 (added in TA-Lib C 0.8.5, unreleased); needs a newer build.

The largest percent decline from a running peak to a later value within each N-bar window. It reads the worst loss an investor holding through the window would have sat on: 0 while every bar is a new high, and larger as the deepest fall grows; recoveries after the trough do not reduce it. A standard risk statistic of fund and strategy reporting, and the denominator of the Calmar ratio.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 14, 2–10000 — Bars in each window |
| Stability | Start-Independent |
| Version | TA-Lib 0.8.5 |

**Formula** (typeset at <https://ta-lib.org/functions/maxdd.html>):

```text
For the N values in the window ending at t, scanned from oldest to newest:

$$
\mathrm{peak}_k = \max(x_{t-N+1}, \ldots, x_k), \qquad \mathrm{MAXDD}_t = 100\max_{k=t-N+1}^{t}\frac{\mathrm{peak}_k-x_k}{\mathrm{peak}_k}
$$

with $N$ = optInTimePeriod.
```

**Watch out.**
- **The input is assumed positive.** The highest earlier value in the window is the divisor. Where it is exactly 0 the bar counts as no drawdown. A series that reaches or crosses zero, such as an oscillator or a spread, has no meaningful result here: a peak near zero is a small divisor and the output can be very large; no error is returned.
- The peak starts over at the first bar of each window, so the first value needs N bars and a fall from a high before the window does not count.
- A period equal to the series length gives, at the last bar, the whole-sample maximum drawdown other libraries report.
- The result is a percent, from 0 to 100 on positive input: 25 is a fall of a quarter from the peak.

**See also.** `ULCER`, `MAX`, `STDDEV`

### NATR — Normalized Average True Range

`talib.NATR(high, low, close, timeperiod=14)` → ndarray

Average True Range expressed as a percentage of the current close, making volatility comparable across price levels and securities. Same computation as ATR, then normalized by close. Higher values mean greater relative volatility; unit is percent of price.

| | |
| :-- | :-- |
| Inputs | `inHigh` (positive) · `inLow` (positive) · `inClose` (positive) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 14, 1–100000 — Smoothing period for the true range average |
| Stability | Initial Unstable Period |
| Version | TA-Lib 0.4.0 |

**Formula.** NATR = (ATR / Close) * 100 ATR: first value = SMA of TRANGE over period; then Wilder smoothing ATR_t = (ATR_t-1*(period-1) + TR_t) / period

**Watch out.**
- **The input is assumed positive.** The close is the divisor. Where it is exactly 0 the output is 0. Near zero the divisor is small and the output very large; no error is returned. A series that reaches or crosses zero, such as an oscillator or a spread, has no meaningful result here.

**See also.** `ATR`, `TRANGE`, `SMA`

### PERCENTB — Bollinger Bands %B

`talib.PERCENTB(real, timeperiod=20, nbdevup=2, nbdevdn=2, matype=MA_Type.SMA)` → ndarray

Bollinger Bands %B: where the input sits relative to its Bollinger Bands, 0 at the lower band and 1 at the upper band. Values below 0 or above 1 mean the input is outside the bands.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 20, 2–10000 — Periods for the MA and standard deviation |
| `optInNbDevUp` → `nbdevup` | real, default 2, any real — Standard-deviation multiplier for the upper band |
| `optInNbDevDn` → `nbdevdn` | real, default 2, any real — Standard-deviation multiplier for the lower band |
| `optInMAType` → `matype` | MAType, default SMA (0), any MAType — Moving-average type for the middle band |
| Stability | Depends on MA Type (This function's default, SMA, is start-independent.) |
| Version | TA-Lib 0.8.3 |

**Formula** (typeset at <https://ta-lib.org/functions/percentb.html>):

```text
$$
\%B_t = \frac{X_t - \mathrm{lower}_t}{\mathrm{upper}_t - \mathrm{lower}_t}, \text{ or } 0.5 \text{ when } \mathrm{upper}_t = \mathrm{lower}_t
$$

where $\mathrm{upper}_t$ and $\mathrm{lower}_t$ are the `BBANDS` bands of $X$ with period $n$, moving-average type $\text{matype}$ and deviation multipliers $k_{\text{up}}$, $k_{\text{dn}}$.
```

**Watch out.**
- An input on the middle band reads `optInNbDevDn / (optInNbDevUp + optInNbDevDn)`: 0.5 with equal multipliers.
- With a simple moving average and both multipliers equal to k, %B = 0.5 + z / (2k), where z is the z-score of the input in its window.
- The result is a ratio; multiply by 100 to read it as a percentage.
- Any `optInMAType` other than SMA is a TA-Lib generalisation, as it is for BBANDS: the deviation stays the population standard deviation about the simple mean.
- PERCENTB is bit for bit `(inReal - lower) / (upper - lower)` computed from BBANDS' own outputs, and 0.5 wherever those two bands are equal.

**See also.** `BBANDS`, `BBW`, `STOCHF`

### ROGERSSATCHELL — Rogers-Satchell Volatility

`talib.ROGERSSATCHELL(open, high, low, close, timeperiod=10, annualization=252.0)` → ndarray

Rogers-Satchell volatility: a range-based estimator that reads one bar's open, high, low and close as a single unbiased estimate of that bar's variance, then reports the root of the mean over the last `n` bars, scaled to periods per year. What separates it from the other range estimators is that it is unbiased **whatever the drift**. A bar that opens at its low and closes at its high has travelled in one direction and dispersed nothing around that path, and this estimator reads it as exactly zero, where Parkinson and Garman-Klass read a wide range as volatility. The price of that is a blind spot of its own: the estimator has no close-to-open term, so overnight gaps are invisible to it. Read the output as a fraction in log-return units, not price units and not percent. At an `optInAnnualization` of 252 it is an annualised figure for daily bars; pass 1 to leave the per-bar figure, 52 for weekly bars, 12 for monthly.

| | |
| :-- | :-- |
| Inputs | `inOpen` (positive) · `inHigh` (positive) · `inLow` (positive) · `inClose` (positive) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 10, 1–100000 — Number of bars in the window. `n = 1` is the paper's own single-bar estimator. |
| `optInAnnualization` → `annualization` | real, default 252, ≥ 0 — Periods per year. Pass 1 for the per-bar figure. |
| Stability | Start-Independent |
| Version | TA-Lib 0.8.3 · flags: transcendental |

**Formula.** ``` S1[i] = ln(High[i]/Open[i]) I1[i] = ln(Low[i]/Open[i]) X1[i] = ln(Close[i]/Open[i]) term[i] = S1[i] * (S1[i] - X1[i]) + I1[i] * (I1[i] - X1[i]) = ln(High[i]/Close[i]) * ln(High[i]/Open[i]) + ln(Low[i]/Close[i]) * ln(Low[i]/Open[i]) S[i] = term[i-n+1] + ... + term[i] out[i] = sqrt(A) * sqrt(S[i] / n) when S[i] > 0 = 0 otherwise ``` with `n` = `optInTimePeriod` and `A` = `optInAnnualization`.

**Watch out.**
- The estimator is defined on a consistent bar, one whose low is at or below both the open and the close and whose high is at or above both. Such a bar always gives a term at or above zero. A bar whose high or low sits strictly between its open and close can give a negative term; the window sum is then floored at zero rather than rooted, as VAR floors its variance so STDDEV can root it unconditionally.
- A bar carrying a price at or below zero contributes a zero term and still counts toward the window's `n`. The test is exact rather than against a fixed band, so an instrument quoted in small units is not zeroed out by the threshold.
- The window sum is carried from bar to bar and rebuilt as a fresh sum whenever it collapses relative to the largest it has held, and periodically otherwise. A window of flat bars therefore reads exactly zero; a sum that is only ever added to and subtracted from would leave the rounding of earlier bars behind instead.
- `optInAnnualization` is applied as `sqrt(A)` computed once and multiplied in at the end, so the annualised output is exactly `sqrt(A)` times the per-bar one, and `A = 1` is an identity rather than a rounding.
- Every term reads only its own bar, so the lookback is `n - 1`: the first output lands on bar `n - 1`. An estimator that measures the bar against the previous close consumes one more bar and starts at `n`.

**See also.** `ATR`, `NATR`, `VAR`

### RVI — Relative Volatility Index

`talib.RVI(real, timeperiod=14, stddevperiod=10)` → ndarray

Relative Volatility Index: Donald Dorsey's volatility oscillator, built exactly like RSI except that the quantity routed to the up and down buckets is the rolling standard deviation of price rather than the size of the move. The direction of the close-to-close change still decides which bucket a bar feeds. Bounded in 0..100. High values mean the recent volatility arrived mostly on up bars, low values that it arrived mostly on down bars. Dorsey proposed it as a confirming filter rather than a stand-alone signal: take a long entry only while RVI is above 50, a short only while it is below.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 14, 1–100000 — Wilder smoothing period applied to both legs |
| `optInStdDevPeriod` → `stddevperiod` | integer, default 10, 2–100000 — Number of trailing values the standard deviation spans |
| Stability | Initial Unstable Period |
| Version | TA-Lib 0.8.1 |

**Formula.** With `S` the standard deviation of the last `optInStdDevPeriod` values of `inReal`, and `C` the input series: ``` U[i] = S[i] if C[i] > C[i-1], else 0 D[i] = S[i] if C[i] < C[i-1], else 0 Up = RMA(U, optInTimePeriod) Down = RMA(D, optInTimePeriod) RVI = 100 * Up / ( Up + Down ), or 50 when Up + Down = 0 ``` `RMA` is Wilder's smoothed moving average, seeded with the simple average of its first `optInTimePeriod` inputs. A bar whose close equals the previous close feeds neither bucket.

**Watch out.**
- RVI is the 1993 version; `RVIR` is the 1995 revision.
- A tie contributes to neither bucket, matching RSI's treatment of an unchanged close. Descriptions that write the denominator as a smoothed `S` instead of `Up + Down` are counting ties as down bars, which is a different indicator.
- Unrelated to the Relative Vigor Index, which several platforms also abbreviate RVI.

**See also.** `RSI`, `RMA`, `STDDEV`, `CMO`

### RVIR — Relative Volatility Index, refined high/low form

`talib.RVIR(high, low, timeperiod=14, stddevperiod=10)` → ndarray

Relative Volatility Index, refined form: Donald Dorsey's 1995 revision of his own indicator, which runs the 1993 RVI over the daily highs and again over the daily lows and averages the two indices. Output is bounded [0..100] and is interpreted like RVI: above 50 the highs and lows have been more volatile while rising than while falling, below 50 the reverse. Dorsey's stated reason for the revision is that a high and a low carry the day's range, so the pair answers the question the close alone can only approximate.

| | |
| :-- | :-- |
| Inputs | `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 14, 1–100000 — Wilder smoothing period applied to both legs of both indices |
| `optInStdDevPeriod` → `stddevperiod` | integer, default 10, 2–100000 — Number of trailing values each standard deviation spans |
| Stability | Initial Unstable Period (Inherited from RVI, which RVIR computes internally; tunable via RVI's unstable period.) |
| Version | TA-Lib 0.8.3 |

**Formula.** ``` RVIR[i] = 0.5 * ( RVI(high)[i] + RVI(low)[i] ) ``` Both legs use the same `optInTimePeriod` and `optInStdDevPeriod`, so they warm on the same bar.

**Watch out.**
- RVIR is the 1995 revision; `RVI` is the 1993 version.

**See also.** `RVI`, `STDDEV`, `ATR`

### TRANGE — True Range

`talib.TRANGE(high, low, close)` → ndarray

True Range: the greatest of today's high-low span and the two gaps between yesterday's close and today's high/low. Base volatility measure used to build ATR/NATR. Larger values mean wider or gappier bars (higher volatility).

| | |
| :-- | :-- |
| Inputs | `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) |
| Outputs | `outReal` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 |

**Formula.** TR = max( high - low, |prevClose - high|, |prevClose - low| )

**Watch out.**
- The first bar produces no value because it has no prior close; unlike some definitions, it does not fall back to the high-low range for that bar.

**See also.** `ATR`, `NATR`

### ULCER — Ulcer Index

`talib.ULCER(real, timeperiod=14)` → ndarray

Peter Martin's Ulcer Index: the root mean square of the percent drawdowns from the highest earlier value in each N-bar window. It reads downside volatility only: 0 while the series keeps making new highs, rising with the depth and the duration of declines; upside swings do not count. The Ulcer Index is the denominator of the Martin ratio (Ulcer Performance Index).

| | |
| :-- | :-- |
| Inputs | `inReal` (positive) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 14, 2–10000 — Bars in each window |
| Stability | Start-Independent |
| Version | TA-Lib 0.8.4 |

**Formula** (typeset at <https://ta-lib.org/functions/ulcer.html>):

```text
For the N values in the window ending at t, scanned from oldest to newest:

$$
\mathrm{peak}_k = \max(x_{t-N+1}, \ldots, x_k), \qquad R_k = 100\frac{x_k-\mathrm{peak}_k}{\mathrm{peak}_k}, \qquad \mathrm{UI}_t = \sqrt{\frac{1}{N}\sum_{k=t-N+1}^{t}R_k^2}
$$

with $N$ = optInTimePeriod.
```

**Watch out.**
- **The input is assumed positive.** The highest earlier value in the window is the divisor. Where it is exactly 0 the bar counts as no drawdown. A series that reaches or crosses zero, such as an oscillator or a spread, has no meaningful result here: a peak near zero is a small divisor and the output can be very large; no error is returned.
- The peak starts over at the first bar of each window, as in Martin's own computation, so the first value needs N bars. ULCER_ROLL measures each bar from the high of the N bars ending at it instead, the form StockCharts and TradingView publish.
- Every bar of the window counts in the mean, new highs included.
- The result is in percent, between 0 and 100 on positive input: 5 is a root-mean-square drawdown of 5% of the peak.

**See also.** `ULCER_ROLL`, `STDDEV`, `SORTINO`

### ULCER_ROLL — Ulcer Index, rolling high

`talib.ULCER_ROLL(real, timeperiod=14)` → ndarray

The Ulcer Index over a rolling high: the root mean square of the last N percent drawdowns, each taken from the highest value of the N bars ending there. It reads downside volatility only: 0 while the series keeps making new highs, rising with the depth and the duration of declines; upside swings do not count. The Ulcer Index is the denominator of the Martin ratio (Ulcer Performance Index).

| | |
| :-- | :-- |
| Inputs | `inReal` (positive) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 14, 2–10000 — Bars in the rolling high, and drawdowns in the mean |
| Stability | Start-Independent |
| Version | TA-Lib 0.8.4 |

**Formula** (typeset at <https://ta-lib.org/functions/ulcer_roll.html>):

```text
$$
\mathrm{peak}_k = \max(x_{k-N+1}, \dots, x_k), \qquad R_k = 100 \cdot \frac{x_k - \mathrm{peak}_k}{\mathrm{peak}_k}, \qquad \mathrm{UI}_t = \sqrt{\frac{1}{N}\sum_{k=t-N+1}^{t} R_k^2}
$$

with $N$ = optInTimePeriod.
```

**Watch out.**
- **The input is assumed positive.** The high of each bar's window is the divisor. Where it is exactly 0 the bar counts as no drawdown. A series that reaches or crosses zero, such as an oscillator or a spread, has no meaningful result here: a high near zero is a small divisor and the output can be very large; no error is returned.
- The high rolls with each bar, the form StockCharts and TradingView publish: a drawdown is measured from a high up to N-1 bars before its own bar. In Peter Martin's original the high starts over at the first bar of each N-bar window, so a drawdown there is measured only from a high inside the window.
- A drawdown reads the N-1 bars before its own and the mean spans N drawdowns, so the first value needs 2N-1 bars.
- The result is in percent, between 0 and 100 on positive input: 5 is a root-mean-square drawdown of 5% of the high.

**See also.** `ULCER`, `MAX`, `STDDEV`, `SORTINO`
