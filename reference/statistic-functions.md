# Statistic Functions — 17 functions

Rolling statistics over a window or over two series: regression, correlation, dispersion, and risk ratios.

Source: <https://ta-lib.org/functions/#statistic-functions> · Python: `talib.<NAME>`

## Index

| Function | Summary | Inputs | Outputs | Stability | Version |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [BETA](#beta) | Beta: the slope of a least-squares linear regression of one series' percentage returns (y, from inReal1)… | real0, real1 | 1 | start-indep. | 0.4.0 |
| [CORREL](#correl) | Pearson's correlation coefficient (r) between two input series over a rolling window of optInTimePeriod… | real0, real1 | 1 | start-indep. | 0.4.0 |
| [KURTOSIS](#kurtosis) | An estimate, from the trailing window, of the excess kurtosis of the distribution its values come from:… | real | 1 | start-indep. | 0.8.3 |
| [LINEARREG](#linearreg) | Least-squares straight-line fit over the last optInTimePeriod bars, reported as the fitted line value at… | real | 1 | start-indep. | 0.4.0 |
| [LINEARREG_ANGLE](#linearreg_angle) | The angle, in degrees, of the least-squares best-fit line over the last N points. It is the LINEARREG_SL… | real | 1 | start-indep. | 0.4.0 |
| [LINEARREG_INTERCEPT](#linearreg_intercept) | Returns the y-intercept (b) of the least-squares regression line fitted over the last optInTimePeriod va… | real | 1 | start-indep. | 0.4.0 |
| [LINEARREG_SLOPE](#linearreg_slope) | Slope 'm' of the least-squares best-fit line (y = b + m*x) over the last optInTimePeriod bars. Reports t… | real | 1 | start-indep. | 0.4.0 |
| [MEDIAN](#median) | The middle order statistic of the trailing window: the central value when `optInTimePeriod` is odd, the… | real | 1 | start-indep. | 0.8.3 |
| [PERCENTILE](#percentile) | Rolling percentile by the nearest-rank method: sort the trailing window ascending and report the value w… | real | 1 | start-indep. | 0.8.1 |
| [PERCENTRANK](#percentrank) | Percent Rank: where the current value sits inside the distribution of the values that came before it, as… | real | 1 | start-indep. | 0.8.1 |
| [SHARPE](#sharpe) | The rolling Sharpe ratio: the mean return in excess of a risk-free rate, divided by the standard deviati… | real | 1 | start-indep. | 0.8.4 |
| [SKEW](#skew) | An estimate, from the trailing window, of the skewness of the distribution its values come from: the thi… | real | 1 | start-indep. | 0.8.4 |
| [SORTINO](#sortino) | The rolling Sortino ratio: the mean return in excess of a minimum acceptable return (MAR), divided by th… | real | 1 | start-indep. | 0.8.4 |
| [STDDEV](#stddev) | Rolling standard deviation of a series over a window, scaled by a deviations multiplier. Delegates to VA… | real | 1 | start-indep. | 0.4.0 |
| [TSF](#tsf) | Time Series Forecast: fits a least-squares linear regression line over the last N bars and projects it o… | real | 1 | start-indep. | 0.4.0 |
| [VAR](#var) | Rolling population variance of a real series over a given period. Measures dispersion of values around t… | real | 1 | start-indep. | 0.4.0 |
| [ZSCORE](#zscore) | How many standard deviations the value sits above or below the mean of its own trailing window: the roll… | real | 1 | start-indep. | 0.8.5* |

\* not yet in ta-lib-python 0.8.4.

## Details

### BETA — Beta

`talib.BETA(real0, real1, timeperiod=5)` → ndarray

Beta: the slope of a least-squares linear regression of one series' percentage returns (y, from inReal1) against another's (x, from inReal0) over a rolling window. Measures how much a security moves relative to a market index. Beta = 1 moves with the index; < 1 less volatile, > 1 more volatile.

| | |
| :-- | :-- |
| Inputs | `inReal0` (positive) · `inReal1` (positive) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 5, 1–100000 — Rolling window length (number of returns) for the regression sums |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 |

**Formula.** Per-bar returns: x_i=(p^0_i-p^0_i-1)/p^0_i-1 from inReal0, y_i=(p^1_i-p^1_i-1)/p^1_i-1 from inReal1. With n=period over the window: beta = dfracn S_xy-S_x S_yn S_xx-S_x², where S_xx=Σ x², S_xy=Σ xy, S_x=Σ x, S_y=Σ y.

**Watch out.**
- **The inputs are assumed positive.** The previous price is each return's divisor. Where it is exactly 0 the return counts as 0; no error is returned. A series that reaches or crosses zero, such as an oscillator or a spread, has no meaningful result here.

**See also.** `CORREL`, `LINEARREG_SLOPE`, `VAR`, `STDDEV`

### CORREL — Pearson's Correlation Coefficient (r)

`talib.CORREL(real0, real1, timeperiod=30)` → ndarray

Pearson's correlation coefficient (r) between two input series over a rolling window of optInTimePeriod bars. Measures how linearly the two series move together. r near +1: strong positive co-movement; near -1: strong inverse; near 0: no linear relationship.

| | |
| :-- | :-- |
| Inputs | `inReal0` (positive, negative, zero) · `inReal1` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 30, 1–100000 — Rolling window length |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 |

**Formula.** r = (sumXY - sumX*sumY/n) / sqrt((sumX2 - sumX²/n) * (sumY2 - sumY²/n)), n = optInTimePeriod, sums over the window

**Watch out.**
- When the correlation is undefined for a window (for example a constant series), the output is 0 rather than an error or NaN.

**See also.** `BETA`, `STDDEV`, `VAR`

### KURTOSIS — Rolling Excess Kurtosis

`talib.KURTOSIS(real, timeperiod=30)` → ndarray

An estimate, from the trailing window, of the excess kurtosis of the distribution its values come from: the fourth standardised moment minus 3, so a normal distribution reads 0. A tail-weight measure: above 0 the distribution has heavier tails than a normal one with the same variance, below 0 lighter ones. The companion to the shipped `VAR` and `STDDEV` in the same group.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 30, 4–10000 — Number of trailing values in the window |
| Stability | Start-Independent |
| Version | TA-Lib 0.8.3 · flags: nan |

**Formula.** Sample-adjusted Fisher excess kurtosis, the estimator usually written `G2`. With window size `n`, window mean `x̄`, and sample variance `s² = Σ(x−x̄)²/(n−1)`: ``` G2 = [ n(n+1) / ((n−1)(n−2)(n−3)) ] · [ Σ(x−x̄)⁴ / s⁴ ] − 3(n−1)² / ((n−2)(n−3)) ``` The result is NaN when `s² = 0`, that is when every value in the window is equal. `optInTimePeriod` must be at least 4: the `(n−2)(n−3)` denominators are undefined below it. The bound is enforced by the parameter range, so a shorter period is refused rather than silently degraded.

**Watch out.**
- This is `G2`, the form Excel `KURT` and `scipy.stats.kurtosis(bias=False)` compute. The other form in circulation is the biased `g2 = m₄/m₂² − 3` over population moments, a different estimator rather than a rounding convention: `G2 = (n−1)((n+1)·g2 + 6) / ((n−2)(n−3))`.
- A point mass has no defensible excess kurtosis, so the degenerate window is NaN rather than a number: `0` would assert normality and `−1.2` uniformity. This is deliberately unlike `VAR`, which floors to zero — a variance of zero says something true about the window.
- The result is at most `n`, the value of one reading apart from `n−1` equal ones, so a window dominated by one outlier is legitimately far above 0.

**See also.** `VAR`, `STDDEV`, `BBANDS`

### LINEARREG — Linear Regression

`talib.LINEARREG(real, timeperiod=14)` → ndarray

Least-squares straight-line fit over the last optInTimePeriod bars, reported as the fitted line value at the window endpoint (b + m*(period-1)).

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 14, 2–100000 — Number of bars in each regression window |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: overlay |

**Formula.** Fit y = b + m·x over the window, with x = 0 at the oldest bar and x = n−1 at the current bar (n=period, y=inReal), then report the line at the current bar. With SumX = n(n−1)/2, SumXSqr = n(n−1)(2n−1)/6, Divisor = SumX² − n·SumXSqr: m = (n·SumXY − SumX·SumY) / Divisor b = (SumY − m·SumX) / n LINEARREG = b + m·(n−1) SumXY = Σ i·y[today−i], SumY = Σ y[today−i], i=0..n−1

**See also.** `LINEARREG_SLOPE`, `LINEARREG_ANGLE`, `LINEARREG_INTERCEPT`, `TSF`

### LINEARREG_ANGLE — Linear Regression Angle

`talib.LINEARREG_ANGLE(real, timeperiod=14)` → ndarray

The angle, in degrees, of the least-squares best-fit line over the last N points. It is the LINEARREG_SLOPE value passed through atan and converted to degrees. Positive angle = rising fit line, negative = falling; magnitude reflects steepness.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 14, 2–100000 — Number of points in the regression window |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: transcendental |

**Formula.** m = (N·SumXY − SumX·SumY) / (SumX² − N·SumXSqr), with SumX=N(N−1)/2, SumXSqr=N(N−1)(2N−1)/6; angle = atan(m)·(180/π)

**See also.** `LINEARREG`, `LINEARREG_SLOPE`, `LINEARREG_INTERCEPT`, `TSF`

### LINEARREG_INTERCEPT — Linear Regression Intercept

`talib.LINEARREG_INTERCEPT(real, timeperiod=14)` → ndarray

Returns the y-intercept (b) of the least-squares regression line fitted over the last optInTimePeriod values. Part of the linear-regression family (LINEARREG, SLOPE, ANGLE, TSF).

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 14, 2–100000 — Window length of the regression |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: overlay |

**Formula.** Fit y = b + m·x over the window with x = bars-ago (x=0 is the current bar, x=period-1 the oldest). With SumX = period(period-1)/2, SumXSqr = period(period-1)(2·period-1)/6, Divisor = SumX² − period·SumXSqr: m = (period·SumXY − SumX·SumY) / Divisor b = (SumY − m·SumX) / period ← output

**See also.** `LINEARREG`, `LINEARREG_SLOPE`, `LINEARREG_ANGLE`, `TSF`

### LINEARREG_SLOPE — Linear Regression Slope

`talib.LINEARREG_SLOPE(real, timeperiod=14)` → ndarray

Slope 'm' of the least-squares best-fit line (y = b + m*x) over the last optInTimePeriod bars. Reports the per-bar rate of change of the fitted trend line. Positive slope = rising trend, negative = falling; magnitude is price change per bar.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 14, 2–100000 — Number of bars in the regression window |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 |

**Formula.** m = (n·SumXY − SumX·SumY) / Divisor SumX = n(n−1)/2, SumXSqr = n(n−1)(2n−1)/6, Divisor = SumX² − n·SumXSqr SumXY = Σ i·y[today−i], SumY = Σ y[today−i], i=0..n−1, n=period, y=inReal

**See also.** `LINEARREG`, `LINEARREG_INTERCEPT`, `LINEARREG_ANGLE`, `TSF`

### MEDIAN — Rolling Median

`talib.MEDIAN(real, timeperiod=30)` → ndarray

The middle order statistic of the trailing window: the central value when `optInTimePeriod` is odd, the mean of the two central values when it is even. A robust measure of central tendency — unlike `SMA`, a single spike moves it by at most one rank however large the spike is, which is what makes it useful as a filter rather than as a level. Not to be confused with `MEDPRICE`, which is `(High + Low) / 2` of one bar and is not an order statistic.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 30, 2–10000 — Number of trailing values in the window |
| Stability | Start-Independent |
| Version | TA-Lib 0.8.3 · flags: overlay |

**Formula.** With `W` the window sorted ascending and `W[1]` its smallest value: ``` n odd : MEDIAN = W[(n+1)/2] n even: MEDIAN = ( W[n/2] + W[n/2 + 1] ) / 2 ```

**Watch out.**
- This is not `PERCENTILE` at 50. `PERCENTILE` reports the nearest rank, which at even `n` selects the **lower** of the two central values: on a 4-bar window of `1, 2, 3, 4` this function returns `2.5` and `PERCENTILE` returns `2`. At odd `n` the two agree bit for bit.
- At even `n` the output can therefore be a value the series never traded at, which is the deliberate opposite of `PERCENTILE`'s design property.
- `optInTimePeriod` is not restricted to odd values: TA-Lib has no odd-only range mechanism, and it would surprise any caller reaching for a 20-bar median.
- Every input value must be finite. A NaN makes every comparison against it false, which breaks the order the window is kept in, and the output can stay wrong long after the NaN has left the window.

**See also.** `PERCENTILE`, `SMA`, `MEDPRICE`

### PERCENTILE — Percentile (nearest rank)

`talib.PERCENTILE(real, timeperiod=100, percentile=50.0)` → ndarray

Rolling percentile by the nearest-rank method: sort the trailing window ascending and report the value whose 1-based ordinal rank is the P-th percentile of the window size. The result is always a value that actually occurred in the window, never an interpolation, so it stays on the price scale and never invents a level the series never traded at. At P = 50 with an odd window it is the rolling median; at the extremes it degenerates to the rolling minimum and maximum.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 100, 2–10000 — Number of bars in the trailing window |
| `optInPercentile` → `percentile` | real, default 50, 0–100 — Percentage position within the sorted window |
| Stability | Start-Independent |
| Version | TA-Lib 0.8.1 · flags: overlay |

**Formula.** W_t = sort(x_t-N+1, dots, x_t); k = lceil (P · N)/(100) rceil clamped to [1, N]; PERCENTILE_t = W_t[k] (N = optInTimePeriod, P = optInPercentile, W_t[1] the smallest)

**Watch out.**
- The nearest-rank method is one of several incompatible percentile conventions. The linear-interpolation family (Hyndman & Fan type 7, the default of most statistical packages, and TradingView's `ta.percentile_linear_interpolation`) reports a weighted blend of two neighbouring order statistics and can emit a value that never occurred. That is a different indicator, not a mode of this one: PERCENTILE's parameter list is fixed at a window and a percentage, and a method selector cannot be appended to it later without changing the function's arity.
- A tail percentile rests on the few values beyond it: at N = 30, P = 95 is the second-largest value in the window. For a stable estimate keep about ten values beyond the percentile, N ≥ 1000 / min(P, 100 − P): 100 bars at P = 10 or 90, 200 at P = 5 or 95.
- Every input value in the window must be finite. A NaN makes every comparison against it false, which breaks the ordering the rank index is read from.

**See also.** `MIN`, `MAX`, `MEDPRICE`, `STDDEV`

### PERCENTRANK — Percent Rank

`talib.PERCENTRANK(real, timeperiod=100)` → ndarray

Percent Rank: where the current value sits inside the distribution of the values that came before it, as a percentage. Each bar is compared against the `optInTimePeriod` values immediately preceding it — the current bar is not part of its own comparison set — and the output is the share of them it exceeds. 0 means the current value is at or below every one of them, 100 means it is above all of them, 50 means it is above half. It is a distribution-relative reading rather than a price-relative one: unlike an oscillator built from ranges or averages, it says nothing about how far the value moved, only how many of its recent predecessors it overtook. That makes it flat-scaled across instruments and directly comparable between them. It is best known as the third leg of Connors' ConnorsRSI, applied there to one-day returns rather than to price.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 100, 2–10000 — Number of preceding values the current value is ranked against |
| Stability | Start-Independent |
| Version | TA-Lib 0.8.1 |

**Formula.** For each bar t, over the previous optInTimePeriod values: count = number of j in [t-optInTimePeriod, t-1] with inReal[j] < inReal[t] PERCENTRANK[t] = ( count / optInTimePeriod ) * 100 The comparison is strictly less-than, so a value tied with a predecessor does not count that predecessor.

**Watch out.**
- Ties are strict: a predecessor equal to the current value is not counted. A constant series therefore reports 0 on every bar. TradingView's `ta.percentrank` counts ties as well (less-than-or-equal), which reports 100 on that same series; Pine parity is a different function, not a variant of this one, and the two agree only on windows with no repeated values.
- +0.0 and -0.0 compare equal, so a sign-only difference never contributes to the count.
- Finite input is a precondition. A NaN in the window fails every comparison, so it silently lowers the rank instead of propagating: the output stays finite and no error is reported.

**See also.** `RSI`, `WILLR`, `STDDEV`

### SHARPE — Rolling Sharpe Ratio

`talib.SHARPE(real, timeperiod=20, riskfreerate=0, annualization=252.0)` → ndarray

The rolling Sharpe ratio: the mean return in excess of a risk-free rate, divided by the standard deviation of that excess return, over a trailing window. A drift-over-volatility measure of the series itself, scaled to a year. Above 0 the window's returns beat the risk-free rate on average; the larger the value, the more return per unit of volatility.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 20, 2–100000 — Number of returns in the window; one price more is read |
| `optInRiskFreeRate` → `riskfreerate` | real, default 0, any real — Risk-free return per bar, subtracted from each return |
| `optInAnnualization` → `annualization` | real, default 252, ≥ 0 — Bars per year; the per-bar ratio is multiplied by its square root |
| Stability | Start-Independent |
| Version | TA-Lib 0.8.4 · flags: nan |

**Formula.** With simple returns r_i = (x_i - x_i-1) / x_i-1, per-bar risk-free rate R_f, excess returns d_i = r_i - R_f and annualization A, over the trailing n returns: SHARPE = A fracdsigma_d, d = (1)/(n)Σ d_i, sigma_d = sqrt(1)/(n-1)Σ (d_i - d)² The result is pminfty by the sign of d when every excess return in the window is equal, and NaN when they are also exactly 0.

**Watch out.**
- This is Sharpe's 1994 *ex post* ratio with a constant benchmark, over simple returns and the sample (`n−1`) standard deviation.
- A window whose returns are all equal has no spread: the result is +Inf or -Inf by the sign of the mean excess return, and NaN when that mean is exactly 0. With an annualization of 0 it is NaN there and 0 elsewhere.
- The risk-free rate is per bar, in the same unit as the returns. For an annual rate `R`, pass `(1+R)^(1/A) − 1`, where `A` is the annualization; it is not de-annualized for you.
- An annualization of 1 gives the raw per-bar ratio.
- **The input is assumed positive.** The previous price is each return's divisor. Where it is exactly 0 the return counts as 0; no error is returned. A series that reaches or crosses zero, such as an oscillator or a spread, has no meaningful result here.

**See also.** `STDDEV`, `VAR`, `BETA`, `ROCP`

### SKEW — Rolling Skewness

`talib.SKEW(real, timeperiod=30)` → ndarray

An estimate, from the trailing window, of the skewness of the distribution its values come from: the third standardised moment. An asymmetry measure: above 0 the distribution has a longer tail above its mean, below 0 a longer tail below it, and a symmetric window reads 0. The companion to `KURTOSIS`, `VAR` and `STDDEV` in the same group.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 30, 3–100000 — Number of trailing values in the window |
| Stability | Start-Independent |
| Version | TA-Lib 0.8.4 |

**Formula.** Adjusted Fisher-Pearson coefficient of skewness, the estimator usually written `G1`. With window size `n`, window mean `x̄` and population moments `mₖ = Σ(x−x̄)ᵏ / n`: ``` g1 = m₃ / m₂^(3/2) G1 = g1 · √(n(n−1)) / (n−2) ``` The result is 0 when `m₂ = 0`, that is when every value in the window is equal: a point mass is symmetric. `optInTimePeriod` must be at least 3: the `n−2` denominator is undefined below it. The bound is enforced by the parameter range, so a shorter period is refused rather than silently degraded.

**Watch out.**
- This is `G1`, the form Excel `SKEW`, `scipy.stats.skew(bias=False)` and R `e1071::skewness(type = 2)` compute. Two other estimators are in circulation, each a constant multiple of `g1` rather than a rounding convention: `g1` itself (`scipy.stats.skew(bias=True)`) and `b1 = g1 · ((n−1)/n)^(3/2)` (`type = 3`).
- One reading apart from `n−1` equal ones gives exactly `√n`, above the rest when the odd one is above and `−√n` when it is below. That is the largest magnitude a window can reach, so a window dominated by one outlier is legitimately far from 0.

**See also.** `KURTOSIS`, `VAR`, `STDDEV`

### SORTINO — Rolling Sortino Ratio

`talib.SORTINO(real, timeperiod=20, mar=0, annualization=252.0)` → ndarray

The rolling Sortino ratio: the mean return in excess of a minimum acceptable return (MAR), divided by the downside deviation, over a trailing window, scaled to a year. It is the Sharpe ratio with upside volatility taken out of the denominator: only returns below the MAR count as risk. Above 0 the window's returns beat the MAR on average; the larger the value, the more return per unit of downside.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 20, 2–100000 — Number of returns in the window; one price more is read |
| `optInMAR` → `mar` | real, default 0, any real — Minimum acceptable return per bar; returns below it are the downside |
| `optInAnnualization` → `annualization` | real, default 252, ≥ 0 — Bars per year; the per-bar ratio is multiplied by its square root |
| Stability | Start-Independent |
| Version | TA-Lib 0.8.4 · flags: nan |

**Formula.** With simple returns r_i = (x_i - x_i-1) / x_i-1, per-bar minimum acceptable return MAR, excess returns d_i = r_i - MAR and annualization A, over the trailing n returns: SORTINO = A fracdDD, d = (1)/(n)Σ d_i, DD = (1)/(n)Σ min(d_i, 0)² The result is +infty when no return in the window is below the MAR, and NaN when every return equals it.

**Watch out.**
- The downside deviation divides by the full window `n`: a return above the MAR counts in `n` and adds zero to the sum. This is the definition of Sortino and Price (1994) and the divisor of Bacon's worked example; dividing by `n−1`, or by the number of returns below the MAR, gives a different value.
- The mean is arithmetic, not compounded.
- A window with no return below the MAR has no downside: the result is +Inf, and NaN when every return equals the MAR. In a rising market this is common. With an annualization of 0 it is NaN there and 0 elsewhere.
- The MAR is per bar, in the same unit as the returns. For an annual rate `R`, pass `(1+R)^(1/A) − 1`, where `A` is the annualization; it is not de-annualized for you.
- An annualization of 1 gives the raw per-bar ratio.
- **The input is assumed positive.** The previous price is each return's divisor. Where it is exactly 0 the return counts as 0; no error is returned. A series that reaches or crosses zero, such as an oscillator or a spread, has no meaningful result here.

**See also.** `SHARPE`, `STDDEV`, `VAR`, `ROCP`

### STDDEV — Standard Deviation

`talib.STDDEV(real, timeperiod=5, nbdev=1)` → ndarray

Rolling standard deviation of a series over a window, scaled by a deviations multiplier. Delegates to VAR, then takes the square root.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 5, 2–100000 — Window length |
| `optInNbDev` → `nbdev` | real, default 1, any real — Multiplier applied to the standard deviation |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 |

**Formula.** sigma_i = VAR_i· nbDev, where VAR_i = (1)/(N)Σ x² - ((1)/(N)Σ x)² (population variance, N= timePeriod)

**Watch out.**
- Uses population variance (divides by the period, not period minus one), so results differ slightly from the sample standard deviation used by some tools.

**See also.** `VAR`, `BBANDS`, `SMA`

### TSF — Time Series Forecast

`talib.TSF(real, timeperiod=14)` → ndarray

Time Series Forecast: fits a least-squares linear regression line over the last N bars and projects it one x-step beyond LINEARREG. Same regression as LINEARREG but evaluated at x=period instead of x=period-1.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 14, 2–100000 — Number of bars in the regression window |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: overlay |

**Formula.** Fit y=b+m*x over window (x=0..N-1): m = (N*SumXY - SumX*SumY)/(SumX² - N*SumXSqr), b = (SumY - m*SumX)/N; output = b + m*N. With SumX=N(N-1)/2, SumXSqr=N(N-1)(2N-1)/6.

**See also.** `LINEARREG`, `LINEARREG_SLOPE`, `LINEARREG_INTERCEPT`, `LINEARREG_ANGLE`

### VAR — Variance

`talib.VAR(real, timeperiod=5, nbdev=1)` → ndarray

Rolling population variance of a real series over a given period. Measures dispersion of values around their mean. Higher values indicate greater dispersion; 0 means constant input.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 5, 1–100000 — Window length for the variance |
| `optInNbDev` → `nbdev` | real, default 1, any real — Deviation count accepted by the API but never used in the computation |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 |

**Formula.** VAR = (1)/(n)Σ x_i² - ((1)/(n)Σ x_i)², over the last n = optInTimePeriod values (population, divides by n).

**Watch out.**
- Computes population variance (divides by the period), not the sample variance (n-1) used by some definitions.
- The deviation-count parameter is accepted but has no effect on the result.

**See also.** `STDDEV`

### ZSCORE — Z-Score

> Not in ta-lib-python 0.8.4 — Not in ta-lib-python 0.8.4 (added in TA-Lib C 0.8.5, unreleased); needs a newer build.

How many standard deviations the value sits above or below the mean of its own trailing window: the rolling standard score. Above 0 the value is above its mean, below 0 under it. With the population deviation, +2, 0 and -2 fall on the upper 2-deviation Bollinger Band, its middle band and the lower band.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 20, 2–100000 — Number of trailing values in the window, the current one included |
| Stability | Start-Independent |
| Version | TA-Lib 0.8.5 |

**Formula** (typeset at <https://ta-lib.org/functions/zscore.html>):

```text
$$
\mathrm{ZSCORE}_t = \frac{x_t - \mu_t}{\sigma_t}, \qquad \mu_t = \frac{1}{n}\sum_{i=t-n+1}^{t} x_i, \qquad \sigma_t = \sqrt{\frac{1}{n}\sum_{i=t-n+1}^{t} (x_i - \mu_t)^2}
$$

with $n$ = optInTimePeriod.
```

**Watch out.**
- The deviation is the population one (divides by the period). The z-score built on the sample deviation is this value times sqrt((n-1)/n).
- Same z as `(x - SMA) / STDDEV`, computed from each value's deviation from the window mean rather than by subtracting a separately rounded moving average, so it agrees to rounding on ordinary prices and stays accurate when the spread is tiny relative to the price level.
- Applied to volume it is the volume z-score some scanners call relative volume. `RVOL` is a different statistic: a ratio to the trailing mean volume, with no deviation.

**See also.** `STDDEV`, `VAR`, `PERCENTB`, `BBANDS`, `RVOL`
