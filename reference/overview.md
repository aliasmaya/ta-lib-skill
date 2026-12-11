# TA-Lib reference — overview

Generated from <https://ta-lib.org/functions/> (252 functions, docs built from TA-Lib `main`) and the
ta-lib-python `talib` wrapper (PyPI `TA-Lib`, 0.8.4). Category names, descriptions, defaults, ranges and
stability classes are copied from the official pages; nothing here is invented.

## Categories

| Category | Count | What it is | Reference |
| :-- | --: | :-- | :-- |
| Cycle Indicators | 8 | Hilbert-Transform and Swiss-Army-Knife signal-processing filters that expose the dominant cycle, its phase, a… | [cycle-indicators.md](cycle-indicators.md) |
| Math Operators | 12 | Vector arithmetic over one or two series, and rolling window aggregates (max/min/sum). | [math-operators.md](math-operators.md) |
| Math Transform | 15 | Element-wise math over a vector: trig, log, exp, rounding. One input, one output, no parameters, no warm-up. | [math-transform.md](math-transform.md) |
| Momentum Indicators | 66 | Oscillators and momentum measures: direction, strength, overbought/oversold. Most return a bounded or zero-ce… | [momentum-indicators.md](momentum-indicators.md) |
| Overlap Studies | 39 | Indicators drawn **on the price axis**: moving averages, bands, channels, stops. Inputs are price fields; out… | [overlap-studies.md](overlap-studies.md) |
| Pattern Recognition | 61 | Candlestick pattern detectors. Output is an `int` level: 0 = no pattern, otherwise ±100 (pattern), ±80 (weake… | [pattern-recognition.md](pattern-recognition.md) |
| Price Transform | 6 | Inputs are price fields, outputs are a single transformed price per bar — building blocks for other indicator… | [price-transform.md](price-transform.md) |
| Statistic Functions | 17 | Rolling statistics over a window or over two series: regression, correlation, dispersion, and risk ratios. | [statistic-functions.md](statistic-functions.md) |
| Volatility Indicators | 14 | Range- and dispersion-based measures: how much price moves, not which way. | [volatility-indicators.md](volatility-indicators.md) |
| Volume Indicators | 14 | Functions that read `volume` (and usually price) to infer accumulation/distribution or volume pressure. | [volume-indicators.md](volume-indicators.md) |
| **Total** | **252** | | |

## Python surface

`talib` 0.8.4 ships **250 of 252**. `MAXDD` and `ZSCORE` exist only in
TA-Lib C 0.8.5, which is not released: the site documents `main`, the wheel does not have them yet.
Call them only after `hasattr(talib, "MAXDD")` is true.

Three equivalent APIs:

| API | Call | Returns |
| :-- | :-- | :-- |
| Function | `talib.RSI(close, timeperiod=14)` | array as long as the input, NaN over the warm-up |
| Abstract | `talib.abstract.Function("RSI")` | parameterised object: `fn.set_parameters()`, `fn.run(close)` |
| Stream | `talib.stream.RSI(close)` | a handle: `.value`, `.update(bar)`, `.peek(bar)`, `.copy()` |

- Keyword names are the C `optIn*` names minus the prefix, lower-cased: `optInTimePeriod` → `timeperiod`,
  `optInSlowK_MAType` → `slowk_matype`, `optInNbDevUp` → `nbdevup`.
- `talib.MA_Type` is a namespace, not an `enum.Enum`: `MA_Type.SMA` … `MA_Type.SSF` **are** the integers
  0–16, `MA_Type[n]` returns the readable name of value `n` (`MA_Type[0]` → `'Simple Moving Average'`), and
  plain integers are accepted wherever a `matype` is expected. `MA_Type(0)` and `MA_Type['SMA']` raise.
- Multi-output functions return a `tuple` in output order (`talib.BBANDS` → upper, middle, lower).

## `MA_Type` values

| 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 | 12 | 13 | 14 | 15 | 16 |
| -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- | -- |
| SMA | EMA | WMA | DEMA | TEMA | TRIMA | KAMA | MAMA | T3 | HMA | DISABLED | DEFAULT | ZLEMA | RMA | VIDYA | ALMA | SSF |

`DEFAULT` (11) means "leave this parameter at the function's documented default" — and that default is
not always SMA (check the function page). `DISABLED` (10) copies the input through unchanged.
A period smoothed by an MA type accepts at most 10000 bars.

## Numerical stability — the four classes

| Class | Count | Meaning | What to do |
| :-- | --: | :-- | :-- |
| Start-Independent | 164 | Reads a bounded window; the value does not depend on where the data starts. | Slice freely. |
| Initial Unstable Period | 61 | Recursive; early bars depend on the start and converge. | Drop the warm-up or set an unstable period. |
| Depends on MA Type | 14 | Stability follows `matype`: windowed MA → start-independent, recursive MA → unstable. | Pick the MA type deliberately. |
| Path-Dependent | 13 | Running accumulation or a state machine from bar 0; may never converge. | Never compare across different start dates. |

### Unstable period (Python)

```python
import talib
talib.set_unstable_period('ALL', talib.UNSTABLE_AUTO_PREC_4)  # drop warm-up for 4 significant digits
talib.set_unstable_period('RSI', talib.UNSTABLE_AUTO_PREC_8)   # stricter for one id
talib.set_unstable_period('EMA', 30)                            # or a fixed bar count
talib.get_unstable_period('RSI')                                # reads back the setting
```

Process-wide. Changing it while any call runs or any stream handle is alive raises `RuntimeError`.
It lengthens the warm-up (`talib.RSI(close, 14)` lookback goes 14 → 154 at `PREC_4`), so it changes what
"not enough data" means. Owners of an unstable-period id:

`ADX` `ATR` `CMO` `DX` `EMA` `HT_DCPERIOD` `HT_DCPHASE` `HT_PHASOR` `HT_SINE` `HT_TRENDLINE` `HT_TRENDMODE`
`KAMA` `MAMA` `MINUS_DI` `MINUS_DM` `NATR` `PLUS_DI` `PLUS_DM` `RSI` `T3` `RMA` `HA` `RVI` `FRAMA` `MCGD`
`VIDYA` `STC` `SWAK_GAUSS` `SWAK_BUTTER` `SWAK_HP` `SWAK_2PHP` `SWAK_BP` `FISHER` `SSF`

## Alignment: the Python wrapper pads, the C library does not

A C call writes `count` values starting at `outBegIdx = max(startIdx, lookback)` — nothing before that.
`talib` returns a full-length array with **NaN** over the warm-up (and `0` on integer outputs, which for a
`CDL*` pattern looks exactly like "no pattern"). So:

```python
out = talib.RSI(close, timeperiod=14)      # len(out) == len(close)
n = talib.RSI.lookback(14)                  # 14 -> out[:n] is NaN
```

- Never treat `0` from a `CDL*` function as a signal; test `!= 0`.
- Never mix lengths: align on the warm-up before comparing two indicators.
- `talib.X.lookback(*params)` is authoritative. Do not derive warm-ups from formulas — unstable periods,
  candle averaging and MA type all change it.

## C-library limits that silently corrupt results

| Limit | Rule |
| :-- | :-- |
| NaN / ±Inf input | Not detected in batch calls. Clean or split the series first, or every later value is undefined. |
| Range | Tested over ±3e37 (`TA_REAL_MIN`..`TA_REAL_MAX`); overflow is not detected. |
| Input signs | Each input declares `positive`/`negative`/`zero`; nothing enforces it — an oscillator passed to a positive-only input "succeeds" meaninglessly. |
| Too little data | Not an error: a successful call with 0 values. Test the count, not the begin index. |
| Buffer overlap | In C, never overlap in/out except exactly. In Python, arrays are copied — not an issue. |

## Candlestick outputs

`CDL*` functions return `int32`: 0 = no pattern, else `±100` (pattern), `±80` (weaker form), `±200`
(confirmation of the same live pattern, never a new one). Sign = direction, except for colour-based
patterns where the sign is the candle colour. Each pattern page in
[pattern-recognition.md](pattern-recognition.md) lists the exact values it can return.

The body/shadow/near thresholds and their averaging period are process-wide in C (set before any call,
no call running, no stream open). ta-lib-python 0.8.4 documents no candle-setter; the defaults apply.

## Process-wide settings exposed by `talib`

| Python | Meaning |
| :-- | :-- |
| `talib.set_unstable_period(id, value)` / `get_unstable_period(id)` | Warm-up bars dropped; id `'ALL'` or a name like `'RSI'`. |
| `talib.UNSTABLE_AUTO_PREC_4` / `_8` | Auto levels computed from each call's parameters. |
| `talib.set_compatibility(v)` / `get_compatibility()` | Kept for legacy API compatibility. In 0.8.4 the setter accepts any int but `get_compatibility()` always reads back `0` and no output changes — MetaStock mode was superseded. |

The EMA-family *first-bar seed* variant, documented for C/Rust/Java/C#/TypeScript/Go, has no Python setter in
0.8.4: `talib` gets the default SMA-seeded EMA. Any of these settings may change computed values, so pin the
version when results must reproduce.

## Per-function layout

Each category file has a one-line index table, then a block per function: Python signature, description,
inputs/outputs, every parameter with its C name, Python keyword, type, default and accepted range,
stability, the TA-Lib version it appeared in, flags, formula, and the official caveats.

Machine-readable: [`catalog.json`](catalog.json) holds all 252 records (`scripts/catalog.py` queries it).

## Provenance and license

Descriptions, parameters, defaults, ranges, formulas, caveats, output values and stability classes are copied
from TA-Lib's own documentation at <https://ta-lib.org/functions/> (built from the `main` branch, retrieved
2026-12-12). Python signatures and wrapper behaviour come from `ta-lib-python` 0.8.4 — `talib/_func.pxi`
(compiled, authoritative), `talib/_ta_lib.pyi` (stub, wrong for ACCBANDS, HT_TRENDMODE, OBV and `MA_Type`),
`talib/__init__.py` and `CHANGELOG` — and from executing the installed wheel. Where the stub disagrees with the
compiled source, the compiled source wins and the disagreement is noted on the function.

This skill is BSD-3-Clause (© 2026 LEO WONG); TA-Lib is BSD-3-Clause (© 1999–2026 Mario Fortier) and
ta-lib-python is BSD-2-Clause. See `NOTICE.md` in the repository root for the full notices.

## Regenerating this catalog

When TA-Lib ships a release that adds or changes functions:

1. `curl https://ta-lib.org/functions/index.md` for the current category list and counts, then fetch each
   `https://ta-lib.org/functions/<name>.md` (lowercase name) — the `.md` twins of the HTML pages.
2. Pull the wrapper side from <https://github.com/TA-Lib/ta-lib-python>: `talib/_func.pxi` (compiled
   signatures, authoritative), `talib/_ta_lib.pyi` (stub — known to disagree on ACCBANDS, HT_TRENDMODE,
   OBV and the `MA_Type` class), `talib/__init__.py` (`__function_groups__`) and `CHANGELOG` (what each
   release added).
3. Re-emit `catalog.json` with the same field names, then re-render the category files.
4. `python3 scripts/verify_coverage.py` must still print `OK`; `--live` after `pip install -U TA-Lib`
   catches drift against the installed build.
