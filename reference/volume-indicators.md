# Volume Indicators — 14 functions

Functions that read `volume` (and usually price) to infer accumulation/distribution or volume pressure.

Source: <https://ta-lib.org/functions/#volume-indicators> · Python: `talib.<NAME>`

## Index

| Function | Summary | Inputs | Outputs | Stability | Version |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [AD](#ad) | Chaikin Accumulation/Distribution Line, a cumulative volume-flow indicator. Sums a volume-weighted money… | high, low, close, volume | 1 | path-dep. | 0.4.0 |
| [ADOSC](#adosc) | Chaikin A/D Oscillator: the difference between a fast and a slow EMA of the Accumulation/Distribution li… | high, low, close, volume | 1 | unstable | 0.4.0 |
| [CMF](#cmf) | Chaikin Money Flow: over a trailing window of `optInTimePeriod` bars, the sum of each bar's money flow v… | high, low, close, volume | 1 | start-indep. | 0.8.1 |
| [EFI](#efi) | Alexander Elder's Force Index (*Trading for a Living*, 1993): volume-weighted momentum. Each bar's close… | close, volume | 1 | unstable | 0.8.1 |
| [EMV](#emv) | Ease of Movement: the bar-to-bar move of the high-low midpoint divided by a box ratio of volume to range… | high, low, volume | 1 | start-indep. | 0.8.3 |
| [KVO](#kvo) | Klinger Volume Oscillator: each bar's volume is signed by the direction of its high-low-close sum and we… | high, low, close, volume | 2 | unstable | 0.8.3 |
| [MARKETFI](#marketfi) | Bill Williams' Market Facilitation Index (*Trading Chaos*, 1995): the price range a bar travelled per un… | high, low, volume | 1 | start-indep. | 0.8.1 |
| [NVI](#nvi) | Negative Volume Index: a running cumulative index that changes only on days when volume falls versus the… | close, volume | 1 | path-dep. | 0.8.1 |
| [OBV](#obv) | On Balance Volume: a running cumulative total of volume, added on up-price bars and subtracted on down-p… | real, volume | 1 | path-dep. | 0.4.0 |
| [PVI](#pvi) | Positive Volume Index: a running cumulative index that changes only on days when volume rises versus the… | close, volume | 1 | path-dep. | 0.8.1 |
| [PVO](#pvo) | Percentage Volume Oscillator: a variation of the Percentage Price Oscillator (PPO, created by Gerald App… | volume | 1 | MA-type | 0.8.1 |
| [PVT](#pvt) | Price Volume Trend: a running cumulative total of each bar's volume weighted by that bar's fractional pr… | close, volume | 1 | path-dep. | 0.8.1 |
| [RVOL](#rvol) | Relative Volume: today's volume as a ratio to the average volume of the bars that came before it. A valu… | volume | 1 | start-indep. | 0.8.1 |
| [VWAP](#vwap) | Volume Weighted Average Price: the average price paid per unit of volume traded, accumulated from the fi… | high, low, close, volume | 1 | path-dep. | 0.8.1 |

\* not yet in ta-lib-python 0.8.4.

## Details

### AD — Chaikin A/D Line

`talib.AD(high, low, close, volume)` → ndarray

Chaikin Accumulation/Distribution Line, a cumulative volume-flow indicator. Sums a volume-weighted money-flow multiplier per bar to gauge buying vs. selling pressure. Rising line = accumulation (buying pressure); falling = distribution.

| | |
| :-- | :-- |
| Inputs | `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) · `inVolume` (positive, zero) |
| Outputs | `outReal` |
| Parameters | none |
| Stability | Path-Dependent |
| Version | TA-Lib 0.4.0 |

**Formula.** MFM = ((close-low) - (high-close)) / (high-low); AD_t = AD_t-1 + MFM_t * volume_t (running sum, seeded at 0)

**See also.** `ADOSC`, `OBV`

### ADOSC — Chaikin A/D Oscillator

`talib.ADOSC(high, low, close, volume, fastperiod=3, slowperiod=10)` → ndarray

Chaikin A/D Oscillator: the difference between a fast and a slow EMA of the Accumulation/Distribution line. Highlights momentum in accumulation/distribution volume flow. Positive/rising suggests accumulation; negative/falling suggests distribution.

| | |
| :-- | :-- |
| Inputs | `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) · `inVolume` (positive, zero) |
| Outputs | `outReal` |
| `optInFastPeriod` → `fastperiod` | integer, default 3, 2–100000 — Period of the fast A/D EMA |
| `optInSlowPeriod` → `slowperiod` | integer, default 10, 2–100000 — Period of the slow A/D EMA |
| Stability | Initial Unstable Period (Inherited from EMA, which ADOSC computes internally; tunable via EMA's unstable period.) |
| Version | TA-Lib 0.4.0 |

**Formula.** ad += ((close-low)-(high-close))/(high-low) * volume (only when high>low) fastEMA = fastk*ad + (1-fastk)*fastEMA, fastk = 2/(optInFastPeriod+1) slowEMA = slowk*ad + (1-slowk)*slowEMA, slowk = 2/(optInSlowPeriod+1) ADOSC = fastEMA - slowEMA

**See also.** `AD`, `EMA`

### CMF — Chaikin Money Flow

`talib.CMF(high, low, close, volume, timeperiod=20)` → ndarray

Chaikin Money Flow: over a trailing window of `optInTimePeriod` bars, the sum of each bar's money flow volume divided by the sum of its volume. The result is a ratio in `[-1, +1]`. A bar's money flow volume is its volume scaled by where the close sat inside the bar's range: a close at the high contributes the full volume, a close at the low contributes minus the full volume, and a close at the midpoint contributes nothing. Summing that over a window and dividing by the window's volume answers "over these N bars, what share of the traded volume closed near the top of its range?" Above zero is accumulation, below zero is distribution, and the distance from zero measures conviction. Because the divisor is the window's own volume, the output is comparable across instruments and across time in a way a raw accumulation total is not. Created by Marc Chaikin, who also authored the `AD` line this shares its per-bar multiplier with. CMF is that same multiplier summed over a fixed window and normalised, where AD accumulates it from the start of the series without bound.

| | |
| :-- | :-- |
| Inputs | `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) · `inVolume` (positive, zero) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 20, 2–100000 — Number of bars in the window |
| Stability | Start-Independent |
| Version | TA-Lib 0.8.1 |

**Formula.** t = high[i] - low[i] mfv[i] = ((close[i] - low[i]) - (high[i] - close[i])) / t * volume[i], or 0 when t is not positive CMF[i] = ( sum_k=i-N+1..i mfv[k] ) / ( sum_k=i-N+1..i volume[k] ), N = optInTimePeriod There is no seeding and no recursion, hence no unstable period. Each output depends only on the N bars in its own window.

**Watch out.**
- The output is the raw ratio in `[-1, +1]`, matching every published definition. Some retail platforms display it multiplied by 100; that is a presentation choice, not a different indicator.
- Each bar's close is expected to lie within its own `[low, high]`, and its volume to be finite and non-negative. A close outside its bar makes the multiplier exceed ±1 and is passed through unclamped, exactly as `AD` does.
- A bar whose high equals its low has no range for the close to sit inside, so it contributes exactly zero money flow volume rather than dividing by zero. Its volume still counts toward the divisor.
- A window whose volume is entirely zero has no money flow to distribute and reports 0.0. Published references are silent here and other implementations divide by zero; TA-Lib does not return NaN from a successful call.
- Bars where the low exceeds the high are malformed rather than degenerate, and also contribute zero.
- The default period of 20 follows the original write-up, which describes 20 or 21 bars.

**See also.** `AD`, `ADOSC`, `MFI`, `OBV`

### EFI — Elder's Force Index

`talib.EFI(close, volume, timeperiod=13)` → ndarray

Alexander Elder's Force Index (*Trading for a Living*, 1993): volume-weighted momentum. Each bar's close-to-close move is weighted by that bar's volume, and the result is smoothed with an exponential moving average. The sign is the direction of the move; the size combines how far price travelled with how much volume stood behind it. Elder reads two settings — 2 for the short term, which he pairs with a 22-period EMA of price to mark corrections against an established trend, and 13 for the intermediate term, the default here. A divergence against price can be confirmed by a zero-line cross. Beyond Elder, much longer settings are also in use, 100 or so, for the longer-term balance between buyers and sellers. Nothing normalises the result, so it scales with the instrument's own volume: read its sign and its shape over time, not its level against another instrument.

| | |
| :-- | :-- |
| Inputs | `inClose` (positive, negative, zero) · `inVolume` (positive, zero) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 13, 1–100000 — EMA period applied to the force series |
| Stability | Initial Unstable Period (Inherited from EMA, which EFI computes internally; tunable via EMA's unstable period.) |
| Version | TA-Lib 0.8.1 |

**Formula.** force_t = ( close_t - close_t-1 ) * volume_t; EFI = EMA( force, optInTimePeriod ) The EMA is TA-Lib's, seeded with a simple average of the first `optInTimePeriod` force values, or under the EMA variation `FIRST_BAR_SEED` with the first force value. A period of 1 leaves the raw one-bar Force Index.

**See also.** `AD`, `EMA`, `MFI`, `OBV`, `PVO`

### EMV — Arms Ease of Movement

`talib.EMV(high, low, volume, timeperiod=14, volumedivisor=10000)` → ndarray

Ease of Movement: the bar-to-bar move of the high-low midpoint divided by a box ratio of volume to range, averaged over a trailing window. It is the numeric form of Richard W. Arms, Jr.'s Equivolume box. The box ratio is positive whenever the bar traded and has a range, so the sign follows the midpoint move. A large positive value means price rose easily, on light volume relative to its range; a large negative value means it fell easily. Values near zero mean volume was heavy for the distance travelled, or price hardly moved. The output scales with the instrument's volume and with the volume divisor, so its level is comparable only within one instrument at one divisor. Traders mostly watch its sign and its zero crossings.

| | |
| :-- | :-- |
| Inputs | `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inVolume` (positive, zero) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 14, 1–100000 — Number of one-bar values in the simple moving average |
| `optInVolumeDivisor` → `volumedivisor` | real, default 10000, ≥ 1 — Volume is divided by this before it forms the box ratio |
| Stability | Start-Independent |
| Version | TA-Lib 0.8.3 |

**Formula.** mid[i] = (high[i] + low[i]) / 2 box[i] = (volume[i] / D) / (high[i] - low[i]) raw[i] = (mid[i] - mid[i-1]) / box[i] EMV[i] = ( sum_k=i-N+1..i raw[k] ) / N, N = optInTimePeriod, D = optInVolumeDivisor A bar with no range or no volume has no box ratio and contributes 0. The next bar still measures its midpoint move from that bar.

**Watch out.**
- The range is in price points. Achelis's text gives it in eighths of a point, the pre-decimal US quote unit; that reading is reached by multiplying the divisor by 8.
- The divisor is a pure output scale: doubling it doubles every value. Pick one that suits the instrument's volume.
- A period of 1 returns the unsmoothed one-bar values. Smoothing is a simple moving average; for an exponential one, apply `EMA` to this function's output at a period of 1.

**See also.** `MEDPRICE`, `MARKETFI`, `EFI`, `SMA`, `EMA`

### KVO — Klinger Volume Oscillator

`talib.KVO(high, low, close, volume, fastperiod=34, slowperiod=55, signalperiod=13)` → tuple[2] of ndarray

Klinger Volume Oscillator: each bar's volume is signed by the direction of its high-low-close sum and weighted by where the bar's own range sits inside the cumulative range of the current trend run, then the resulting volume force is smoothed twice and differenced. Klinger's reading is that volume alone says how much trading happened but not what it accomplished, so he scales it by the share of the trend's accumulated range that this bar actually covered. The oscillator crosses zero as the balance of that force changes hands, and crosses its own trigger line earlier.

| | |
| :-- | :-- |
| Inputs | `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) · `inVolume` (positive, zero) |
| Outputs | `outKVO` · `outKVOSignal` |
| `optInFastPeriod` → `fastperiod` | integer, default 34, 2–100000 — Period of the faster smoothing of the volume force |
| `optInSlowPeriod` → `slowperiod` | integer, default 55, 2–100000 — Period of the slower smoothing of the volume force |
| `optInSignalPeriod` → `signalperiod` | integer, default 13, 2–100000 — Smoothing period of the trigger line |
| Stability | Initial Unstable Period (Inherited from EMA, which KVO computes internally; tunable via EMA's unstable period.) |
| Version | TA-Lib 0.8.3 |

**Formula.** hlc = high + low + close; dm = high - low trend = +1 if hlc rose, -1 if hlc fell, unchanged if hlc repeated cm = previous dm + current dm on a trend change, otherwise previous cm + current dm vf = volume * |2 * (dm / cm) - 1| * 100 * trend KVO = EMA(vf, fastPeriod) - EMA(vf, slowPeriod) Signal = EMA(KVO, signalPeriod)

**Watch out.**
- The trend is **held** when the high-low-close sum repeats, which is the article's own tenet: the existing trend is maintained on equality. A reading that breaks the tie in either direction changes every later bar, because the cumulative range is reset by a trend change.
- The cumulative range is reset by every trend change, so two calls starting at different bars carry different range state only until the first trend change after both; what remains between them is the seed error of the three averages, which fades at the rate of the longest period. KVO converges, but as a small difference of two large averages it needs more bars than one of them would.
- All three exponential averages are seeded from the volume force of the same anchor bar rather than from a simple average of their own first inputs, so one warm-up covers all three. KVO is exactly zero on that seed bar, which falls inside the warm-up and is never output. `TA_SetUnstablePeriod(TA_FUNC_UNST_EMA, ...)` discards more of that warm-up.
- The weight is the 1997 form, `|2*(dm/cm) - 1|`, which is what the December 1997 Traders' Tips print. Some later implementations use `|2*(dm/cm - 1)|`, which is a different series.
- A cumulative range of exactly zero leaves the volume force at zero rather than dividing.

**See also.** `ADOSC`, `OBV`, `MFI`, `AD`

### MARKETFI — Market Facilitation Index

`talib.MARKETFI(high, low, volume)` → ndarray

Bill Williams' Market Facilitation Index (*Trading Chaos*, 1995): the price range a bar travelled per unit of volume traded — how much movement the market "facilitated" per tick. A rising index on rising volume is read as a move the market is absorbing; a rising index on falling volume as one it is not. Retail material commonly abbreviates this "MFI" or "BW MFI". TA-Lib already ships `TA_MFI` for the Money Flow Index, so this carries the `MARKETFI` name used by Tulip and pandas-ta-classic. Charting packages often overlay a four-state colour code (green / fade / fake / squat) derived from the signs of the bar-to-bar change in this index and in volume. That is an interpretive layer on top of the series, not part of it; `outReal` is the scalar only.

| | |
| :-- | :-- |
| Inputs | `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inVolume` (positive, zero) |
| Outputs | `outReal` |
| Parameters | none |
| Stability | Start-Independent |
| Version | TA-Lib 0.8.1 |

**Formula.** MARKETFI_t = (high_t - low_t) / volume_t A bar with zero volume reports 0 rather than dividing: it facilitated no movement.

**See also.** `AD`, `ADOSC`, `NVI`, `OBV`, `PVI`

### NVI — Negative Volume Index

`talib.NVI(close, volume)` → ndarray

Negative Volume Index: a running cumulative index that changes only on days when volume falls versus the prior day, compounding that day's percentage price change. The premise is that quiet, low-volume days reflect the actions of well-informed "smart money", so NVI is read as a proxy for that cohort's positioning.

| | |
| :-- | :-- |
| Inputs | `inClose` (positive) · `inVolume` (positive, zero) |
| Outputs | `outReal` |
| Parameters | none |
| Stability | Path-Dependent |
| Version | TA-Lib 0.8.1 |

**Formula.** NVI[startIdx] = 1000 For each subsequent bar i: ``` NVI[i] = NVI[i-1] + ( inVolume[i] < inVolume[i-1] ? ((inClose[i] - inClose[i-1]) / inClose[i-1]) * NVI[i-1] : 0 ) ``` The index carries forward unchanged on bars whose volume did not fall (and on the degenerate case of a zero previous close, which would otherwise divide by zero).

**Watch out.**
- **The input is assumed positive.** The previous close is the divisor. Near zero the divisor is small and the output very large; no error is returned. A series that reaches or crosses zero, such as an oscillator or a spread, has no meaningful result here.
- The index compounds, so it has no upper bound. If a run of large rises ever pushes it past the largest representable number, the last representable value is carried forward instead of returning infinity. Real price series stay far away from that.

**See also.** `PVI`, `OBV`, `AD`

### OBV — On Balance Volume

`talib.OBV(real, volume)` → ndarray

> Stub caveat: talib/_ta_lib.pyi names the arguments close, volume; the compiled signature is real, volume.

On Balance Volume: a running cumulative total of volume, added on up-price bars and subtracted on down-price bars. Relates volume flow to price direction.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) · `inVolume` (positive, zero) |
| Outputs | `outReal` |
| Parameters | none |
| Stability | Path-Dependent |
| Version | TA-Lib 0.4.0 |

**Formula.** OBV[i] = OBV[i-1] + (inReal[i] > inReal[i-1] ? V[i] : inReal[i] < inReal[i-1] ? -V[i] : 0); seed OBV[startIdx] = V[startIdx]

**See also.** `AD`, `ADOSC`, `NVI`, `PVI`

### PVI — Positive Volume Index

`talib.PVI(close, volume)` → ndarray

Positive Volume Index: a running cumulative index that changes only on days when volume rises versus the prior day, compounding that day's percentage price change. The premise is that active, high-volume days reflect the actions of the less-informed "crowd", so PVI is read as a proxy for that cohort's positioning.

| | |
| :-- | :-- |
| Inputs | `inClose` (positive) · `inVolume` (positive, zero) |
| Outputs | `outReal` |
| Parameters | none |
| Stability | Path-Dependent |
| Version | TA-Lib 0.8.1 |

**Formula.** PVI[startIdx] = 1000 For each subsequent bar i: ``` PVI[i] = PVI[i-1] + ( inVolume[i] > inVolume[i-1] ? ((inClose[i] - inClose[i-1]) / inClose[i-1]) * PVI[i-1] : 0 ) ``` The index carries forward unchanged on bars whose volume did not rise (and on the degenerate case of a zero previous close, which would otherwise divide by zero).

**Watch out.**
- **The input is assumed positive.** The previous close is the divisor. Near zero the divisor is small and the output very large; no error is returned. A series that reaches or crosses zero, such as an oscillator or a spread, has no meaningful result here.
- The index compounds, so it has no upper bound. If a run of large rises ever pushes it past the largest representable number, the last representable value is carried forward instead of returning infinity. Real price series stay far away from that.

**See also.** `NVI`, `OBV`, `AD`

### PVO — Percentage Volume Oscillator

`talib.PVO(volume, fastperiod=12, slowperiod=26, matype=MA_Type.EMA)` → ndarray

Percentage Volume Oscillator: a variation of the Percentage Price Oscillator (PPO, created by Gerald Appel) applied to the **volume** series instead of price. It is the difference between a fast and slow moving average of volume, expressed as a percentage of the slow MA. Positive when short-term volume is above its longer-term average (rising participation), negative when below. The default periods (12, 26) match MACD and PPO.

| | |
| :-- | :-- |
| Inputs | `inVolume` (positive, zero) |
| Outputs | `outReal` |
| `optInFastPeriod` → `fastperiod` | integer, default 12, 2–10000 — Period of the fast MA |
| `optInSlowPeriod` → `slowperiod` | integer, default 26, 2–10000 — Period of the slow MA |
| `optInMAType` → `matype` | MAType, default EMA (1), any MAType — Moving average type used for both MAs |
| Stability | Depends on MA Type (This function's default, EMA, has an initial unstable period.) |
| Version | TA-Lib 0.8.1 |

**Formula.** PVO = ((fastMA(inVolume) - slowMA(inVolume)) / slowMA(inVolume)) * 100, both MAs of type optInMAType; output = 0 when slowMA == 0 The standard form is exponential with periods 12 and 26 — ((12-day EMA of Volume - 26-day EMA of Volume) / 26-day EMA of Volume) * 100, i.e. the PPO/MACD oscillator computed on volume. `optInMAType` therefore **defaults to EMA** — the moving average Gerald Appel used for the original PPO/MACD; pass another type (e.g. `TA_MAType_SMA`) to override.

**Watch out.**
- `optInMAType` applies to both the fast and slow moving average. `TA_MAType_MAMA` ignores its period argument, so with `optInMAType = TA_MAType_MAMA` the fast and slow MAs are identical, making the numerator — and therefore the output — zero at every bar.
- If the slow period is set smaller than the fast period, the two are swapped, as in `MACD`.

**See also.** `PPO`, `OBV`, `MACD`

### PVT — Price Volume Trend

`talib.PVT(close, volume)` → ndarray

Price Volume Trend: a running cumulative total of each bar's volume weighted by that bar's fractional price change. It is the On Balance Volume idea with partial credit — where OBV adds or subtracts a bar's whole volume on the sign of the move, PVT adds only the fraction of that volume proportional to the size of the move. Read the slope and the divergences, not the level: the total's zero point is arbitrary, so only the shape of the curve carries information. A rising PVT while price is flat says volume is accumulating on the up moves; a falling PVT while price rises is the classic bearish divergence.

| | |
| :-- | :-- |
| Inputs | `inClose` (positive) · `inVolume` (positive, zero) |
| Outputs | `outReal` |
| Parameters | none |
| Stability | Path-Dependent |
| Version | TA-Lib 0.8.1 |

**Formula.** ``` PVT[i] = PVT[i-1] + inVolume[i] * (inClose[i] - inClose[i-1]) / inClose[i-1] ``` The series starts at zero on the first bar of the requested range.

**Watch out.**
- **The input is assumed positive.** The previous close is the divisor. Near zero the divisor is small and the output very large; no error is returned. A series that reaches or crosses zero, such as an oscillator or a spread, has no meaningful result here.
- The absolute level is arbitrary and depends on where the accumulation started, so two ranges over the same data give curves of the same shape at different offsets.
- Some libraries scale the per-bar term by 100. This implementation follows the fractional definition, which every primary reference below states.
- A bar whose previous close is exactly zero contributes nothing and the running total is carried forward unchanged, rather than dividing by zero. A flat stretch of the output can therefore mean either genuine zero net accumulation or a run of zero previous closes.

**See also.** `OBV`, `NVI`, `PVI`, `PVO`, `AD`

### RVOL — Relative Volume

`talib.RVOL(volume, timeperiod=20)` → ndarray

Relative Volume: today's volume as a ratio to the average volume of the bars that came before it. A value of 1 means the bar traded exactly its recent average, above 1 means unusual participation, below 1 means the move is thin. Because the current bar is excluded from its own baseline, a volume spike shows up at full size instead of being diluted by the average it is compared against. Read it as a confirmation filter rather than a direction signal: it says how much conviction is behind a price move, not which way. Breakouts on a high ratio are the ones that tend to follow through; the same breakout near 1 is the one to distrust.

| | |
| :-- | :-- |
| Inputs | `inVolume` (positive, zero) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 20, 1–100000 — Number of preceding bars averaged to form the baseline |
| Stability | Start-Independent |
| Version | TA-Lib 0.8.1 · flags: nan |

**Formula.** RVOL_t = Volume_t / ( (1/N) * sum_i=t-N^t-1 Volume_i ), N = optInTimePeriod

**Watch out.**
- The baseline is the mean of the N bars *preceding* the current one, so RVOL needs one bar more than a moving average of the same period before it emits a value.
- A window in which every bar traded nothing has a baseline of zero and no defined ratio: that element is ±Inf, or NaN when the current bar is also zero. Real volume is non-negative, so this only happens on a dead window — an instrument that did not trade at all, or a series carrying no volume, such as a cash-index feed.

**See also.** `OBV`, `PVO`, `VWMA`, `SMA`

### VWAP — Volume Weighted Average Price

`talib.VWAP(high, low, close, volume)` → ndarray

Volume Weighted Average Price: the average price paid per unit of volume traded, accumulated from the first bar of the range onward. Because every bar is weighted by the volume that traded on it, VWAP tracks where the bulk of the money actually changed hands rather than where the last trade printed. Price above VWAP is read as buyers paying up relative to the session's average cost, price below it as the reverse, which is why execution desks quote fills against it. VWAP is a running mean, not a moving average: it has no window and no decay, so each new bar carries a smaller share of the total and the line grows steadily more sluggish the further it runs from its anchor. It stays within the range of the typical prices it averages, but over a long trending range it can sit far from the current price.

| | |
| :-- | :-- |
| Inputs | `inHigh` (positive, negative, zero) · `inLow` (positive, negative, zero) · `inClose` (positive, negative, zero) · `inVolume` (positive, zero) |
| Outputs | `outReal` |
| Parameters | none |
| Stability | Path-Dependent |
| Version | TA-Lib 0.8.1 · flags: overlay |

**Formula.** TP_t = ( High_t + Low_t + Close_t ) / 3; VWAP_t = ( Σ TP · Volume ) / ( Σ Volume ), both sums running from the first bar of the range

**Watch out.**
- The sums run from the first bar of the range and are never reset. Charting packages anchor VWAP to a trading session and restart it at each session boundary; no TA-Lib function takes a timestamp or a session boundary, so the anchor is the range the caller asks for — pass one session's bars to get that session's VWAP. This is how AD and OBV, the other cumulative volume functions, are already used across sessions.
- Volume is expected to be non-negative. A zero-volume bar carries no weight, so one occurring after volume has traded leaves the average exactly where it was. Before *any* volume has traded there are no weights at all and the weighted mean is undefined; those bars carry the previous value forward, which is 0 until the first bar with volume. A successful call never emits NaN or ±Inf. Other implementations differ here: pandas-ta-classic divides through and emits NaN, and trading-signals emits no value for the bar at all.
- A bar whose price or volume is not a finite number cannot be weighted, so it is left out of the average entirely and repeats the previous value. It is skipped, not absorbed: the running average stays usable and resumes on the next bar that can be weighted, rather than being held at one stale value for the remainder of the range.

**See also.** `AD`, `OBV`, `TYPPRICE`, `VWMA`
