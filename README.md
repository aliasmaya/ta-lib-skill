# ta-lib-skill

[![verify](https://github.com/aliasmaya/ta-lib-skill/actions/workflows/verify.yml/badge.svg)](https://github.com/aliasmaya/ta-lib-skill/actions/workflows/verify.yml)

An **agent skill** that teaches an AI coding agent to use TA-Lib correctly: it documents all **252** technical
indicators and candlestick patterns that [TA-Lib](https://ta-lib.org/functions/) ships, classified exactly the way
TA-Lib classifies them, with the Python `talib` wrapper's real signatures, defaults and gotchas attached to every
function.

The point is not to list function names — an agent can find those. The point is to stop the five mistakes that
produce *wrong numbers*:

| Mistake | What this skill encodes |
| :-- | :-- |
| Treating the warm-up as data | NaN padding, and the only real way to ask for the lookback (`abstract.Function(...).lookback`) |
| Reading a candlestick `0` as a signal | `0` = no pattern; `±100` / `±80` / `±200` levels, with per-pattern value tables |
| Comparing path-dependent outputs across start dates | A numerical-stability class on every function (start-independent / unstable / MA-type / path-dependent) |
| Feeding lists or `float32` to `talib` | The Function API takes `np.ndarray` of dtype `float64` only — everything else raises |
| Assuming `matype` defaults to SMA | 17 MA types, per-function defaults (APO/PPO/KDJ are **not** SMA), and `MA_Type` is not an `Enum` |

## Coverage

| Category | n | Reference |
| :-- | --: | :-- |
| Momentum Indicators | 66 | [reference/momentum-indicators.md](reference/momentum-indicators.md) |
| Pattern Recognition | 61 | [reference/pattern-recognition.md](reference/pattern-recognition.md) |
| Overlap Studies | 39 | [reference/overlap-studies.md](reference/overlap-studies.md) |
| Statistic Functions | 17 | [reference/statistic-functions.md](reference/statistic-functions.md) |
| Math Transform | 15 | [reference/math-transform.md](reference/math-transform.md) |
| Volatility Indicators | 14 | [reference/volatility-indicators.md](reference/volatility-indicators.md) |
| Volume Indicators | 14 | [reference/volume-indicators.md](reference/volume-indicators.md) |
| Math Operators | 12 | [reference/math-operators.md](reference/math-operators.md) |
| Cycle Indicators | 8 | [reference/cycle-indicators.md](reference/cycle-indicators.md) |
| Price Transform | 6 | [reference/price-transform.md](reference/price-transform.md) |
| **Total** | **252** | `reference/catalog.json` |

**250 of the 252 run on `talib` 0.8.4.** `MAXDD` and `ZSCORE` are documented on TA-Lib's `main` branch but only
exist from the unreleased TA-Lib C 0.8.5 — the skill says so and tells the agent to guard with
`hasattr(talib, "MAXDD")` instead of assuming a `TypeError` is its own bug.

## What a function entry contains

Every one of the 252 functions has the same complete block — nothing is summarised away:

- the **Python signature**, taken from the compiled `talib/_func.pxi` (not the stub),
- what it computes, in TA-Lib's own words,
- **inputs** with their declared sign flags (`positive` / `negative` / `zero`),
- **every parameter**: C name → Python keyword, type, default, accepted range, meaning,
- **numerical stability** and what it implies,
- the TA-Lib version it appeared in, plus flags (candlestick, overlap, NaN-capable, transcendental, …),
- the **formula**, the official **caveats**, and for `CDL*` the exact **output values**,
- aliases and cross-references.

Example (`reference/overlap-studies.md`):

```markdown
### BBANDS — Bollinger Bands

`talib.BBANDS(real, timeperiod=20, nbdevup=2, nbdevdn=2, matype=MA_Type.SMA)` → tuple[3] of ndarray

| | |
| :-- | :-- |
| Inputs | `inReal` (positive, negative, zero) |
| Outputs | `outRealUpperBand` · `outRealMiddleBand` · `outRealLowerBand` |
| `optInTimePeriod` → `timeperiod` | integer, default 20, 2–10000 — Periods for the MA and standard deviation |
| `optInNbDevUp` → `nbdevup` | real, default 2, any real — Standard-deviation multiplier for the upper band |
| `optInNbDevDn` → `nbdevdn` | real, default 2, any real — Standard-deviation multiplier for the lower band |
| `optInMAType` → `matype` | MAType, default SMA (0), any MAType — Moving-average type for the middle band |
| Stability | Depends on MA Type (This function's default, SMA, is start-independent.) |
| Version | TA-Lib 0.4.0 · flags: Overlap Input |

**Watch out.**
- The defaults reproduce Bollinger's original definition: a 20-period SMA middle band with k_up = k_dn = 2. …
- matype sets where the envelope is centred; n and k set how wide it is. …
```

`reference/catalog.json` holds the same data as 252 machine-readable records, for code that would rather query
than read.

## Install

Skills are just directories. Drop it where your agent looks for skills:

```bash
git clone https://github.com/aliasmaya/ta-lib-skill.git
cp -R ta-lib-skill ~/.agents/skills/ta-lib        # DeepSeek Harness, Claude Code, Codex-style skill dirs
# or: ln -s "$PWD/ta-lib-skill" ~/.agents/skills/ta-lib
```

Then install the library it documents:

```bash
pip install TA-Lib                                # wheels bundle the TA-Lib C library
```

## Use

### As a skill

Once it is in the skills directory the agent sees `ta-lib` in its skill catalog and loads it when a task mentions
technical indicators, oscillators, overlays, candlestick patterns, backtest signals or `talib` code. `SKILL.md` is
the 137-line entry point; everything deeper is loaded on demand from `reference/`.

### Look things up offline

`scripts/catalog.py` needs no `talib` install — it reads `catalog.json`:

```bash
python3 scripts/catalog.py stats                    # category counts, unreleased functions
python3 scripts/catalog.py list -c momentum         # one category
python3 scripts/catalog.py list --input volume      # everything that reads volume
python3 scripts/catalog.py list --matype --python-only
python3 scripts/catalog.py list --stability path    # path-dependent functions
python3 scripts/catalog.py search engulfing
python3 scripts/catalog.py show MACD BBANDS CDLHAMMER [--json]
```

```
$ python3 scripts/catalog.py show BBANDS
### BBANDS — Bollinger Bands
category:   Overlap Studies
python:     talib.BBANDS(real, timeperiod=20, nbdevup=2, nbdevdn=2, matype=MA_Type.SMA)
            -> tuple[3] of ndarray
inputs:     inReal [positive,negative,zero] (Input data series)
outputs:    outRealUpperBand (… ) · outRealMiddleBand (The moving average) · outRealLowerBand (…)
parameters:
  optInTimePeriod / timeperiod — integer, default 20, 2–10000 — Periods for the MA and standard deviation
  ...
```

### Compute

```python
import numpy as np, talib
from talib import abstract

close = np.asarray(close, dtype=np.float64)    # float64 ndarray only: lists and float32 raise

out = talib.SMA(close, timeperiod=30)          # padded to len(close), NaN over the warm-up
up, mid, low = talib.BBANDS(close, 20, 2, 2)   # multi-output -> tuple, in output order
slowk, slowd = talib.STOCH(high, low, close, 5, 3, 0, 3, 0)

warmup = abstract.Function("RSI", timeperiod=14).lookback     # 14 -- there is no talib.RSI.lookback()
```

## Repository layout

```
ta-lib-skill/
├── SKILL.md                    entry point: quick start, category map, 5 rules, recipes
├── reference/
│   ├── overview.md             categories, MA_Type, stability classes, C-library limits, provenance
│   ├── python-api.md           Function / Abstract / Stream APIs, settings, threading, errors, C↔Python names
│   ├── catalog.json            252 records: signatures, params, defaults, ranges, notes, formulas
│   └── <10 category>.md        one block per function, plus an index table
└── scripts/
    ├── catalog.py              offline lookup (no talib needed)
    ├── verify_coverage.py      catalog vs. website counts; --live [--run] vs. the installed build
    └── selftest.py             17 behavioural assertions the skill makes about the wrapper
```

## Verification

The skill is checkable, not just readable:

```bash
python3 scripts/verify_coverage.py             # static: 252 records, category counts, arity, signatures
python3 scripts/verify_coverage.py --live      # + function list and groups from the installed talib
python3 scripts/verify_coverage.py --live --run  # + call all 250 functions on synthetic OHLCV
python3 scripts/selftest.py                    # the wrapper behaviours the skill teaches
```

Last run, against `talib 0.8.4` / TA-Lib C `0.8.4 (Dec 5 2026)`:

```
$ python3 scripts/verify_coverage.py --live --run
note:  talib 0.8.4 / C b'0.8.4 (Dec  5 2026 00:27:10)'
note:  documented, absent here (expected on 0.8.4): MAXDD, ZSCORE
note:  smoke run: 250 ok, 0 all-NaN, 0 failing
OK — no discrepancies

$ python3 scripts/selftest.py
17/17 documented behaviours hold
```

`verify_coverage.py --live` also compares `talib.get_function_groups()` against the catalog, so a future release
that adds or moves a function is reported instead of silently missed.

CI runs all four steps on Python 3.10 and 3.13 for every push, and weekly against whatever `pip` resolves — that
Monday run is what tells you TA-Lib shipped a release this catalog does not describe yet.

## Where this contradicts the upstream stub

`talib/_ta_lib.pyi` (shipped in ta-lib-python 0.8.4) disagrees with the compiled wrapper in four places. The
catalog follows the **compiled source and the C definitions**, and notes the disagreement on the affected
function:

| Function | `.pyi` says | Reality (measured) |
| :-- | :-- | :-- |
| `ACCBANDS` | 1 output | 3 outputs — upper, middle, lower band |
| `HT_TRENDMODE` | 2 outputs | 1 `int32` array |
| `OBV` | first parameter named `close` | `real` — `OBV(close=…)` raises, `OBV(real=…)` works |
| `MA_Type` | `class MA_Type(Enum)` | a namespace of plain ints; `MA_Type.SMA == 0`, `MA_Type(0)` and `MA_Type['SMA']` raise |

The stub also renders 23 real-valued defaults as `0` (they pass `TA_REAL_DEFAULT`, e.g. `-4e37`, to C). The
catalog restores the documented values, so `talib.SAR(high, low, acceleration=0.02, maximum=0.2)`,
`talib.MAMA(close, fastlimit=0.5, slowlimit=0.05)` and `talib.T3(close, vfactor=0.7)` are shown as they actually
behave — all asserted in `selftest.py`.

## Data sources and regeneration

- Function facts (descriptions, params, defaults, ranges, formulas, caveats, output values, stability classes):
  the `.md` twin of each page on <https://ta-lib.org/functions/>, built from TA-Lib's `main` branch, retrieved
  2026-12-12.
- Python signatures: `talib/_func.pxi`, `talib/_ta_lib.pyi`, `talib/__init__.py` (`__function_groups__`) and
  `CHANGELOG` from <https://github.com/TA-Lib/ta-lib-python> at 0.8.4.
- Behaviour claims: executed against the installed wheel and encoded as `scripts/selftest.py`.

To refresh after a TA-Lib release, see "Regenerating this catalog" in [reference/overview.md](reference/overview.md),
then run the three commands above.

## Limitations

- **Version-scoped.** Everything describes TA-Lib C / ta-lib-python **0.8.4**; TA-Lib's site documents `main` and can
  be ahead of any release. Pin the version when results must reproduce.
- **Structural and behavioural, not numeric.** The catalog is verified against the function list, arity, parameter
  handling and documented behaviour — not against reference output series value by value.
- **Python-first.** The C/Rust/Java/C#/TypeScript/Go APIs share the definitions, so inputs, parameters, outputs and
  stability apply, but their calling conventions (lookback objects, `Core`, streaming handles) are only described
  where they affect the Python wrapper.
- **Not investment advice**, and no claim that any indicator predicts returns.

## License and attribution

Original work in this repository (skills structure, `SKILL.md`, reference prose that was not copied, scripts) is
**BSD-3-Clause**, © 2026 LEO WONG.

The per-function facts are derived from TA-Lib's documentation, and TA-Lib itself is BSD-3-Clause
(© 1999–2026 Mario Fortier); ta-lib-python is BSD-2-Clause. See [NOTICE.md](NOTICE.md) for the full notices.
TA-Lib® is a trademark of its owner; this repository is an independent documentation project, not affiliated with
or endorsed by it.
