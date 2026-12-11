# Cycle Indicators — 8 functions

Hilbert-Transform and Swiss-Army-Knife signal-processing filters that expose the dominant cycle, its phase, and trend-vs-cycle mode.

Source: <https://ta-lib.org/functions/#cycle-indicators> · Python: `talib.<NAME>`

## Index

| Function | Summary | Inputs | Outputs | Stability | Version |
| :-- | :-- | :-- | :-- | :-- | :-- |
| [HT_DCPERIOD](#ht_dcperiod) | Hilbert Transform estimate of the dominant cycle period (in bars) of the price series. Outputs the smoot… | real | 1 | unstable | 0.4.0 |
| [HT_DCPHASE](#ht_dcphase) | Hilbert Transform Dominant Cycle Phase: the instantaneous phase (in degrees) of the dominant market cycl… | real | 1 | unstable | 0.4.0 |
| [HT_PHASOR](#ht_phasor) | Hilbert Transform indicator that decomposes the price series into its in-phase (I) and quadrature (Q) ph… | real | 2 | unstable | 0.4.0 |
| [HT_SINE](#ht_sine) | Hilbert Transform SineWave: derives the dominant-cycle phase from price and emits its sine plus a 45-deg… | real | 2 | unstable | 0.4.0 |
| [HT_TRENDMODE](#ht_trendmode) | Hilbert Transform classifier that labels each bar 1 (trending — favor trend-following) or 0 (cycling — f… | real | 1 | unstable | 0.4.0 |
| [SWAK_2PHP](#swak_2php) | The two-pole high-pass row of John Ehlers' Swiss Army Knife filter: the same double real pole the Gaussi… | real | 1 | unstable | 0.8.3 |
| [SWAK_BP](#swak_bp) | The band-pass row of John Ehlers' Swiss Army Knife filter: a cycle extractor that keeps a band of period… | real | 1 | unstable | 0.8.3 |
| [SWAK_HP](#swak_hp) | The high-pass row of John Ehlers' Swiss Army Knife filter: a one-pole detrender that removes what is slo… | real | 1 | unstable | 0.8.3 |

\* not yet in ta-lib-python 0.8.4.

## Details

### HT_DCPERIOD — Hilbert Transform - Dominant Cycle Period

`talib.HT_DCPERIOD(real)` → ndarray

Hilbert Transform estimate of the dominant cycle period (in bars) of the price series. Outputs the smoothed instantaneous cycle period. Output is the estimated dominant cycle length in bars (clamped to 6-50).

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outReal` |
| Parameters | none |
| Stability | Initial Unstable Period |
| Version | TA-Lib 0.4.0 · flags: transcendental |

**See also.** `HT_DCPHASE`, `HT_PHASOR`, `HT_SINE`, `HT_TRENDMODE`, `MAMA`, `WMA`

### HT_DCPHASE — Hilbert Transform - Dominant Cycle Phase

`talib.HT_DCPHASE(real)` → ndarray

Hilbert Transform Dominant Cycle Phase: the instantaneous phase (in degrees) of the dominant market cycle, derived from a homodyne discriminator on a Hilbert-transformed, smoothed price. One real output per bar. Output is degrees, in the range −45 to 315 (a full 360° span).

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outReal` |
| Parameters | none |
| Stability | Initial Unstable Period |
| Version | TA-Lib 0.4.0 · flags: transcendental |

**Interpretation.** DCPhase is a rotating angle: it locates the current bar within the dominant price cycle the Hilbert-transform model has locked onto. 90° is the modeled cycle's high, 270° its low, and 0°/180° are the midpoints where the cycle is moving fastest. `HT_SINE` plots this angle as a sine wave, crossing its 45°-lead companion near those highs and lows. `HT_TRENDMODE` separately flags bars where the market isn't cycling at all.

**See also.** `HT_DCPERIOD`, `HT_PHASOR`, `HT_SINE`, `HT_TRENDLINE`, `HT_TRENDMODE`, `MAMA`, `WMA`

### HT_PHASOR — Hilbert Transform - Phasor Components

`talib.HT_PHASOR(real)` → tuple[2] of ndarray

Hilbert Transform indicator that decomposes the price series into its in-phase (I) and quadrature (Q) phasor components. Shares the same detrend/Hilbert machinery as the other HT_* cycle functions. This function is meant for building your own cycle analysis on top of the raw phasor, not as a ready-made signal.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outInPhase` · `outQuadrature` |
| Parameters | none |
| Stability | Initial Unstable Period |
| Version | TA-Lib 0.4.0 · flags: transcendental |

**Formula.** Smooth price with a 4-bar WMA (weights 1,2,3,4 /10). Apply the Hilbert Transform (a=0.0962, b=0.5769, scaled per bar by adjustedPrevPeriod = 0.075*period + 0.54) to get detrender = HT(smoothed) and Q1 = HT(detrender). Output: outInPhase = detrender delayed 3 price bars; outQuadrature = Q1.

**Interpretation.** I and Q are the Cartesian coordinates of the rotating cycle vector — the same phasor `HT_DCPHASE` reports as an angle (`atan(Q/I)`), exposed here raw and unsmoothed, one step before that estimate. There's no standalone I/Q trading rule from Ehlers; the practical signals sit downstream, in `HT_DCPERIOD`, `HT_DCPHASE`, `HT_SINE`, and `HT_TRENDMODE`, which each smooth this same decomposition into a usable period, phase, or trend/cycle read.

**See also.** `HT_DCPERIOD`, `HT_DCPHASE`, `HT_SINE`, `HT_TRENDMODE`, `MAMA`, `WMA`

### HT_SINE — Hilbert Transform - SineWave

`talib.HT_SINE(real)` → tuple[2] of ndarray

Hilbert Transform SineWave: derives the dominant-cycle phase from price and emits its sine plus a 45-degree-lead sine. The two curves cross near cycle turning points. outSine and outLeadSine crossing marks cycle turning points.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outSine` · `outLeadSine` |
| Parameters | none |
| Stability | Initial Unstable Period |
| Version | TA-Lib 0.4.0 · flags: transcendental |

**See also.** `HT_DCPHASE`, `HT_DCPERIOD`, `HT_PHASOR`, `HT_TRENDMODE`, `MAMA`

### HT_TRENDMODE — Hilbert Transform - Trend vs Cycle Mode

`talib.HT_TRENDMODE(real)` → ndarray

> Stub caveat: talib/_ta_lib.pyi declares 2 output(s); the compiled C library declares 1 (one integer array). The C definition wins.

Hilbert Transform classifier that labels each bar 1 (trending — favor trend-following) or 0 (cycling — favor mean-reversion). Built from the same MAMA dominant-cycle/phase DSP plus a SineWave/trendline test used across the other HT_* functions.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outInteger` |
| Parameters | none |
| Stability | Initial Unstable Period |
| Version | TA-Lib 0.4.0 · flags: transcendental |

**Interpretation.** Mean-reversion is the trading assumption that price will swing back toward its recent average rather than keep moving in one direction — instead of chasing a breakout, it buys near the low end of the range and sells near the high end, betting on a reversal rather than continuation. A 0 reading is HT_TRENDMODE's signal that this bar fits that regime: price is oscillating rather than trending, so fading the extremes is expected to hold up better than following the move.

**See also.** `HT_TRENDLINE`, `HT_SINE`, `HT_DCPHASE`, `HT_DCPERIOD`, `MAMA`

### SWAK_2PHP — Swiss Army Knife - Two-Pole High-Pass Filter

`talib.SWAK_2PHP(real, timeperiod=20)` → ndarray

The two-pole high-pass row of John Ehlers' Swiss Army Knife filter: the same double real pole the Gaussian and Butterworth rows use, with a detrending numerator instead of a smoothing one. It removes what is slower than the cutoff period and rolls off twice as steeply as the one-pole row. Read it as an oscillator, not as price. Its DC gain is 0, so a flat market returns zero and a trend returns its departure from itself. Against `TA_SWAK_HP` the difference is the slope of the transition: the second pole buys a sharper separation between what is kept and what is removed.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 20, 2–10000 — Cutoff period; cycles longer than it are removed, cycles shorter pass |
| Stability | Initial Unstable Period |
| Version | TA-Lib 0.8.3 · flags: transcendental |

**Formula.** ``` w = 2 * pi / optInTimePeriod b2p = 2.415 * (1 - cos(w)) a2p = -b2p + sqrt(b2p² + 2 * b2p) c0 = (1 - a2p / 2)² a1 = 2 * (1 - a2p) a2 = -(1 - a2p)² y[i] = c0 * (x[i] - 2 * x[i-1] + x[i-2]) + a1 * y[i-1] + a2 * y[i-2] ``` The numerator is zero on a constant, which is what makes the DC gain 0. At Nyquist it weighs 4, and `c0` divides that back to exactly 1. The filter is seeded in the steady state of a constant input equal to its first bar: both input slots start at that bar and both output slots at zero.

**Watch out.**
- Every term of the recurrence exists at the first bar, so there is no structural lookback. What the first bars carry is the seed, which decays rather than ending: set `TA_FUNC_UNST_SWAK_2PHP` to discard bars until that transient is below whatever matters for the caller. The pole is a repeated real root, so the transient decays as `k * (1 - a2p)^k` rather than as a plain geometric.
- The output may alias the input. This row reads `x[i-1]` and `x[i-2]`, which an aliased write would already have overwritten, so both are carried in locals and never re-read from the input array.

**See also.** `SWAK_HP`, `SWAK_BP`, `MEDPRICE`

### SWAK_BP — Swiss Army Knife - Band-Pass Filter

`talib.SWAK_BP(real, timeperiod=20, delta=0.1)` → ndarray

The band-pass row of John Ehlers' Swiss Army Knife filter: a cycle extractor that keeps a band of periods around a chosen centre and removes everything on both sides of it. Read it as an oscillator, not as price. It answers zero on a constant, zero on a bar-to-bar alternation, and exactly the input, with the same amplitude and no phase shift, on a sine wave at the centre period. Between those it tapers, with the half-power points near `P(1 ± delta)`: at a centre of 20 bars and a delta of 0.1 the band is roughly 20 ± 2 bars. What separates it from the high-pass rows is that it rejects the fast end too. A detrender keeps everything above its cutoff, including the bar-to-bar noise; this keeps only the band asked for.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 20, 5–2000 — Centre period of the band; the filter passes this one untouched |
| `optInDelta` → `delta` | real, default 0.1, 0.05–0.5 — Half-bandwidth as a fraction of the centre period; smaller is a narrower band and a longer settling transient |
| Stability | Initial Unstable Period |
| Version | TA-Lib 0.8.3 · flags: transcendental |

**Formula.** ``` w = 2 * pi / optInTimePeriod beta = cos(w) t = 4 * pi * optInDelta / optInTimePeriod abp = (1 - sin(t)) / cos(t) c0 = (1 - abp) / 2 a1 = beta * (1 + abp) a2 = -abp y[i] = c0 * (x[i] - x[i-2]) + a1 * y[i-1] + a2 * y[i-2] ``` The filter is seeded in the steady state of a constant input equal to its first bar: both input slots start at that bar and both output slots at zero, since a band-pass of a constant is zero.

**Watch out.**
- `abp` is written as `(1 - sin t) / cos t` rather than the published `gamma - sqrt(gamma^2 - 1)` with `gamma = 1 / cos t`. The two are equal for `0 < t < pi/2`, which this function's ranges guarantee, but the published form loses precision as `t` approaches zero because `gamma^2 - 1` goes as `t^2`. Measured against a 60-digit reference, the published form is already 4.5e-13 off at the period cap, which is what would otherwise force a lower cap.
- The period range starts at 5 so that `delta <= 0.5` keeps `t` below `pi/2`, where both forms agree and `abp` stays in `(0, 1)`. Below that the published form can return a value that makes the recurrence unstable.
- Every term of the recurrence exists at the first bar, so there is no structural lookback. What the first bars carry is the seed, which decays rather than ending: set `TA_FUNC_UNST_SWAK_BP` to discard bars until that transient is below whatever matters for the caller. This row settles more slowly than the others at the same period: its poles sit near the unit circle, which is what makes the band narrow.
- The output may alias the input. This row reads `x[i-2]`, which an aliased write would already have overwritten, so the input slots are carried in locals and never re-read from the input array.

**See also.** `SWAK_HP`, `SWAK_2PHP`, `MEDPRICE`

### SWAK_HP — Swiss Army Knife - High-Pass Filter

`talib.SWAK_HP(real, timeperiod=20)` → ndarray

The high-pass row of John Ehlers' Swiss Army Knife filter: a one-pole detrender that removes what is slower than the cutoff period and keeps what is faster. Read it as an oscillator, not as price. Its DC gain is 0, so a flat market returns zero and a trending one returns the trend's departure from itself rather than its level. That is the point of a detrender: what remains is the cyclic part of the series, centred on zero, which can then be measured or compared across instruments whose price levels differ by orders of magnitude. The alpha is the cutoff-period one. Ehlers notes that it "is computed exactly the same as it is for the EMA", meaning the same construction, not `TA_EMA`'s `2/(n+1)`.

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outReal` |
| `optInTimePeriod` → `timeperiod` | integer, default 20, 5–100000 — Cutoff period; cycles longer than it are removed, cycles shorter pass |
| Stability | Initial Unstable Period |
| Version | TA-Lib 0.8.3 · flags: transcendental |

**Formula.** ``` w = 2 * pi / optInTimePeriod a1p = (cos(w) + sin(w) - 1) / cos(w) c0 = 1 - a1p / 2 a1 = 1 - a1p y[i] = c0 * (x[i] - x[i-1]) + a1 * y[i-1] ``` The filter is seeded in the steady state of a constant input equal to its first bar: the input slot starts at that bar and the output slot at zero, which is what a gain-0 row answers for a constant.

**Watch out.**
- The period range starts at 5 because of arithmetic rather than taste. At a period of 4, `cos(w)` is zero and so is the numerator, so `a1p` is 0/0 and no filter comes out of it. At a period of 2, `cos(w)` is -1 and `c0` is 0, a filter that answers nothing at all. No contiguous range below 5 avoids both.
- Every term of the recurrence exists at the first bar, so there is no structural lookback. What the first bars carry is the seed, which decays rather than ending: set `TA_FUNC_UNST_SWAK_HP` to discard bars until that transient is below whatever matters for the caller.
- The output may alias the input. This row reads `x[i-1]`, which an aliased write would already have overwritten, so it is carried in a local and never re-read from the input array.

**See also.** `SWAK_2PHP`, `SWAK_BP`, `MEDPRICE`
