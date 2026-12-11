# Math Operators — 12 functions

Vector arithmetic over one or two series, and rolling window aggregates (max/min/sum).

Source: <https://ta-lib.org/functions/#math-operators> · Python: `talib.<NAME>`

## Index

| Function | Summary | Inputs | Outputs | Stability | Version |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [ADD](#add) | Element-wise addition of two input series. | real0, real1 | 1 | start-indep. | 0.4.0 |
| [CUMSUM](#cumsum) | Cumulative Sum: the running total of a series from the anchor bar forward. A math primitive rather than… | real | 1 | path-dep. | 0.8.1 |
| [DIV](#div) | Element-wise division of two input series. | real0, real1 | 1 | start-indep. | 0.4.0 |
| [MAX](#max) | Highest input value over a rolling window of the last optInTimePeriod bars. A moving-window maximum. | real | 1 | start-indep. | 0.4.0 |
| [MAXINDEX](#maxindex) | Returns the index of the highest input value within a rolling window of optInTimePeriod bars. Same as MA… | real | 1 | start-indep. | 0.4.0 |
| [MIN](#min) | Rolling minimum: the lowest input value over the trailing period. | real | 1 | start-indep. | 0.4.0 |
| [MININDEX](#minindex) | Returns the absolute index of the lowest value within a rolling window of the given period. Same scan as… | real | 1 | start-indep. | 0.4.0 |
| [MINMAX](#minmax) | Returns both the lowest and highest values of the input over a rolling window of the last optInTimePerio… | real | 2 | start-indep. | 0.4.0 |
| [MINMAXINDEX](#minmaxindex) | Returns the absolute input indices of the lowest and highest values within each rolling window of optInT… | real | 2 | start-indep. | 0.4.0 |
| [MULT](#mult) | Element-wise multiplication of two input series. | real0, real1 | 1 | start-indep. | 0.4.0 |
| [SUB](#sub) | Element-wise subtraction of two input series. | real0, real1 | 1 | start-indep. | 0.4.0 |
| [SUM](#sum) | Rolling sum of the input over a fixed period. Each output is the sum of the most recent optInTimePeriod… | real | 1 | start-indep. | 0.4.0 |

\* not yet in ta-lib-python 0.8.4.

## Details

### ADD — Vector Arithmetic Add

`talib.ADD(real0, real1)` → ndarray

Element-wise addition of two input series.

| | |
| :-- | :-- |
| Inputs | `inReal0` (positive, negative, zero) · `inReal1` (positive, negative, zero) |
| Outputs | `outReal` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 |

**Formula.** outReal[i] = inReal0[i] + inReal1[i]

**See also.** `SUB`, `MULT`, `DIV`

### CUMSUM — Cumulative Sum

`talib.CUMSUM(real)` → ndarray

Cumulative Sum: the running total of a series from the anchor bar forward. A math primitive rather than an indicator — it is the one operation between the shipped corpus and three named classical breadth indicators: the A/D Line is `CUMSUM(SUB(advances, declines))`, the A/D Volume Line is `CUMSUM(SUB(advancingVolume, decliningVolume))`, and the McClellan Summation Index is `CUMSUM` of the McClellan Oscillator. `SUM` is a *rolling window* over `optInTimePeriod` bars; `CUMSUM` has no window — every bar since the anchor contributes.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outReal` |
| Parameters | none |
| Stability | Path-Dependent |
| Version | TA-Lib 0.8.1 |

**Formula.** `out[j] = inReal[startIdx] + inReal[startIdx+1] + … + inReal[startIdx+j]` Left-to-right in one double, no compensation — the same plain `+=` convention the shipped accumulators (`AD`, `OBV`) use. **The accumulator re-seeds at the anchor.** `CUMSUM(3, 7, x)` starts its total at `x[3]`; it does not warm up from `x[0]`. This is the published contract of the indicators built on it (StockCharts: only the A/D Line's *shape* carries meaning, the first value is "simply Net Advances for one period") and the convention of every shipped path-dependent function. The `path_dependent` flag declares exactly this class.

**Watch out.**
- Lookback 0: `outBegIdx = startIdx`, one output per input bar. Streaming state is a single accumulator, so a peek commits nothing by construction.
- The sum is uncompensated. A Kahan or Neumaier variant would diverge from `AD`'s own convention, which this follows.

**See also.** `SUM`, `AD`, `OBV`

### DIV — Vector Arithmetic Div

`talib.DIV(real0, real1)` → ndarray

Element-wise division of two input series.

| | |
| :-- | :-- |
| Inputs | `inReal0` (positive, negative, zero) · `inReal1` (positive, negative) |
| Outputs | `outReal` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: nan |

**Formula.** outReal[i] = inReal0[i] / inReal1[i]

**Watch out.**
- Zero divided by zero gives NaN; anything else divided by zero gives positive or negative infinity. Neither is reported as an error.

**See also.** `MULT`, `ADD`, `SUB`

### MAX — Highest value over a specified period

`talib.MAX(real, timeperiod=30)` → ndarray

Highest input value over a rolling window of the last optInTimePeriod bars. A moving-window maximum.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 30, 2–100000 — Window length in bars |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: overlay |

**Formula.** outReal[i] = max(inReal[i-optInTimePeriod+1 .. i])

**See also.** `MIN`, `MAXINDEX`, `MINMAX`

### MAXINDEX — Index of highest value over a specified period

`talib.MAXINDEX(real, timeperiod=30)` → ndarray

Returns the index of the highest input value within a rolling window of optInTimePeriod bars. Same as MAX but outputs the location instead of the value.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outInteger` |
| `optInTimePeriod` → `timeperiod` | integer, default 30, 2–100000 — Window length over which the max is located |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 |

**Formula.** outInteger[i] = index of max(inReal[i-optInTimePeriod+1 .. i])

**Watch out.**
- When several bars in a window share the highest value, the index of the most recent of them is returned.

**See also.** `MAX`, `MININDEX`, `MIN`, `MINMAXINDEX`

### MIN — Lowest value over a specified period

`talib.MIN(real, timeperiod=30)` → ndarray

Rolling minimum: the lowest input value over the trailing period.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 30, 2–100000 — Number of bars in the trailing window |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: overlay |

**Formula.** outReal[i] = min(inReal[i-optInTimePeriod+1 .. i])

**See also.** `MAX`, `MININDEX`, `MINMAX`

### MININDEX — Index of lowest value over a specified period

`talib.MININDEX(real, timeperiod=30)` → ndarray

Returns the absolute index of the lowest value within a rolling window of the given period. Same scan as MIN but outputs the position of the minimum rather than its value.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outInteger` |
| `optInTimePeriod` → `timeperiod` | integer, default 30, 2–100000 — Window length over which the minimum is located |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 |

**Formula.** outInteger[i] = index of min(inReal[i-optInTimePeriod+1 .. i])

**Watch out.**
- When several bars in a window share the lowest value, the index of the most recent of them is returned.

**See also.** `MIN`, `MAXINDEX`, `MINMAXINDEX`, `MINMAX`

### MINMAX — Lowest and highest values over a specified period

`talib.MINMAX(real, timeperiod=30)` → tuple[2] of ndarray

Returns both the lowest and highest values of the input over a rolling window of the last optInTimePeriod bars. An overlap-study companion to MIN and MAX that computes both extrema in one pass.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outMin` · `outMax` |
| `optInTimePeriod` → `timeperiod` | integer, default 30, 2–100000 — Rolling window length |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 · flags: overlay |

**Formula.** outMin[i] = min(inReal[i-optInTimePeriod+1 .. i]) ; outMax[i] = max(inReal[i-optInTimePeriod+1 .. i])

**See also.** `MIN`, `MAX`, `MINMAXINDEX`, `MININDEX`, `MAXINDEX`

### MINMAXINDEX — Indexes of lowest and highest values over a specified period

`talib.MINMAXINDEX(real, timeperiod=30)` → tuple[2] of ndarray

Returns the absolute input indices of the lowest and highest values within each rolling window of optInTimePeriod bars. Index variant of MINMAX.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outMinIdx` · `outMaxIdx` |
| `optInTimePeriod` → `timeperiod` | integer, default 30, 2–100000 — Window length in bars |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 |

**Formula.** outMinIdx[i] = index of min(inReal[i-optInTimePeriod+1 .. i]) ; outMaxIdx[i] = index of max(inReal[i-optInTimePeriod+1 .. i])

**Watch out.**
- When several bars in a window share the extreme value, the index of the most recent of them is returned.

**See also.** `MINMAX`, `MIN`, `MAX`, `MININDEX`, `MAXINDEX`

### MULT — Vector Arithmetic Mult

`talib.MULT(real0, real1)` → ndarray

Element-wise multiplication of two input series.

| | |
| :-- | :-- |
| Inputs | `inReal0` (positive, negative, zero) · `inReal1` (positive, negative, zero) |
| Outputs | `outReal` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 |

**Formula.** outReal[i] = inReal0[i] * inReal1[i]

**See also.** `ADD`, `SUB`, `DIV`

### SUB — Vector Arithmetic Subtraction

`talib.SUB(real0, real1)` → ndarray

Element-wise subtraction of two input series.

| | |
| :-- | :-- |
| Inputs | `inReal0` (positive, negative, zero) · `inReal1` (positive, negative, zero) |
| Outputs | `outReal` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 |

**Formula.** outReal[i] = inReal0[i] - inReal1[i]

**See also.** `ADD`, `MULT`, `DIV`

### SUM — Summation

`talib.SUM(real, timeperiod=30)` → ndarray

Rolling sum of the input over a fixed period. Each output is the sum of the most recent optInTimePeriod input values.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 30, 2–100000 — Window length summed |
| Stability | Start-Independent |
| Version | TA-Lib 0.4.0 |

**Formula.** out_i = Σ_j=i-(N-1)^i inReal_j, N = optInTimePeriod

**See also.** `SMA`
