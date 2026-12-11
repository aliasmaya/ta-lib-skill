# ta-lib-python — the `talib` wrapper

Everything on this page is specific to `import talib` (PyPI `TA-Lib`, version **0.8.4**), which calls the
TA-Lib **C** library 0.8.4. The native APIs (C/Rust/Java/C#/TypeScript/Go) behave differently in two ways
that matter: they do **not** pad outputs, and they expose settings per-`Core` object instead of process-wide.

Source of truth: <https://github.com/TA-Lib/ta-lib-python> and the per-function pages of
<https://ta-lib.org/functions/>. The signatures in the category references come from `talib/_ta_lib.pyi`.

## Install

```bash
pip install TA-Lib          # binary wheels bundle the C library; no compiler needed
```

- Python ≥ 3.9. `numpy` is required (pandas and polars are optional).
- Source builds download and statically link the pinned C release; set `TA_INCLUDE_PATH` /
  `TA_LIBRARY_PATH` to link an existing C install.
- The wrapper and the C library are versioned together: `talib.__version__` and `talib.__ta_version__`.
  A release adds functions, so pin both when results must reproduce.

```python
import talib, numpy as np
print(talib.__version__, talib.__ta_version__)
print(len(talib.get_functions()))          # 250 in 0.8.4, 252 once 0.8.5 ships
print(talib.get_function_groups()['Momentum Indicators'])
```

## 1. Function API — one Python function per indicator

```python
import numpy as np, talib
close = np.random.random(100) * 100 + 100

sma      = talib.SMA(close, timeperiod=30)        # single output -> ndarray
upper, middle, lower = talib.BBANDS(close, 20, 2, 2)   # 3 outputs -> tuple
slowk, slowd        = talib.STOCH(high, low, close, 5, 3, 0, 3, 0)
```

- Positional order: the function's **inputs** (in the order listed on its page), then its
  **parameters** (in table order). `talib.STOCH(high, low, close, 5, 3, 0, 3, 0)` == the kwargs form.
- Keyword names drop the C `optIn` prefix and lower-case the rest:
  `optInTimePeriod` → `timeperiod`, `optInSlowK_MAType` → `slowk_matype`, `optInNbDevUp` → `nbdevup`.
  Every parameter with its keyword is listed in the category references.
- Multi-output functions return a `tuple`, never a dict, in the page's output order.
- Returns `np.float64` arrays, except integer outputs (`CDL*` patterns, `*INDEX`, `HT_TRENDMODE`,
  trend flags) which are `np.int32`.
- There is **no** `talib.SMA.lookback()` in 0.8.4. The warm-up length comes from the Abstract API:
  `abstract.Function("SMA").lookback` → `29`, `abstract.Function("RSI", timeperiod=14).lookback` → `14`.
  Ask it; do not derive it from the period.

### Alignment (the #1 source of wrong signals)

The C library writes only defined values and reports where they start. `talib` instead returns an array
**as long as the input**:

```python
out = talib.RSI(close, timeperiod=14)
# out[:15] is NaN (lookback 14 + the first computable bar), out[15:] are values
```

For an **integer** output the warm-up is `0`, and on a `CDL*` pattern `0` means "no pattern" — the same
value as a real "nothing here". Never treat NaN-padding as a signal, and never assume `0` implies a
computed bar. Use the abstract `lookback` (or `np.isnan()`) to locate the first valid index.

The lookback can be larger than `timeperiod` (`RSI(14)` needs 15 observations), grows with
`set_unstable_period()`, and depends on `matype` for the functions that take one.

## 2. Input handling

Nothing is coerced for you — the Cython signatures are typed `np.ndarray`:

| Input | Behaviour |
| :-- | :-- |
| `np.ndarray`, dtype `float64` | The only form the Function API takes directly |
| `np.ndarray` of any other dtype (`float32`, `int64`, …) | `Exception: input array type is not double` — cast first |
| `list`, `tuple` | `TypeError: Argument 'real' has incorrect type (expected numpy.ndarray, got list)` |
| `pandas.Series` (any numeric dtype) | Cast to `float64`; result returned as a `Series` on the **same index** |
| `pandas.DataFrame` | Abstract API only (`abstract.SMA(df)`, `Function("ATR").run(df)`) |
| `polars.Series` | Converted like pandas; result comes back as a `polars.Series` |
| pandas **and** polars in one call | Raises — mixing is refused |
| empty array | Returns empty outputs without calling the C library |
| `NaN` / `±Inf` inside the series | **Not detected.** Output from that point on is undefined (a windowed function returns NaN onward); a stream's `update()`/`peek()` rejects it |

```python
close = np.asarray(close, dtype=np.float64)   # list / float32 / int input: do this first
```


`pandas`/`polars` support is present only if the package is importable when `talib` is imported.
All input arrays in one call must be the same length. pandas is only special-cased when it is importable at
`import talib` time; otherwise a `Series` is just an `np.ndarray`-incompatible object.

## 3. Abstract API — call by name, introspect parameters

```python
from talib import abstract

fn = abstract.Function('STOCH')          # or abstract.STOCH
fn.parameters        # OrderedDict: fastk_period=5, slowk_period=3, slowk_matype=0, ...
fn.output_names      # ['slowk', 'slowd']
fn.input_names       # {'prices': ['high', 'low', 'close']}
fn.info              # name, display_name, group, inputs, parameters, outputs
fn.set_parameters({'fastk_period': 9})
fn.run({'open': o, 'high': h, 'low': l, 'close': c, 'volume': v})
abstract.SMA(inputs, timeperiod=25)      # price series defaults to 'close'
abstract.SMA(inputs, timeperiod=25, price='open')
abstract.STOCH(inputs, 5, 3, 0, 3, 0, prices=['high', 'low', 'open'])
```

- Inputs are a plain dict of arrays; the abstract layer picks the price fields the function needs
  (`close` by default, overridable with `price=` / `prices=`).
- Every function accepts its kwargs directly (`abstract.RSI(inputs, timeperiod=14)`).
- `abstract.Function(name)` also accepts lowercase names (`'sma'`), and `.lookback` is a property.
- After `set_parameters()`, `fn.run()` re-runs without rebuilding the object — the cheap way to sweep a
  period inside a backtest.

## 4. Stream API — one handle, O(1) per closed bar

```python
from talib import stream

s = stream.SMA(close, timeperiod=30)   # costs one pass over the history
s.value                               # value at the last history bar
s.update(101.0)                       # feed one closed bar -> this bar's value
s.peek(104.0)                         # what update() would return, without committing
s.copy()                              # independent handle at the same position
s.advance()                           # count a bar without feeding it (keeps feed aligned)
s.out_range                           # OutRange(begidx, nbelement), grows with each committed bar
```

- Single-output function → `float` (or `int`); multi-output → `tuple` in output order.
- `stream.X.open_and_fill(history, ...)` → `(handle, values)` in one pass, so a backtest and a live
  feed share one code path.
- Opening needs at least `lookback + 1` bars; too little history raises `talib.InsufficientHistory`
  (the one recoverable error — catch it and collect more bars).
- Leading bars with `NaN` in any input are skipped and do not count toward warm-up.
- Handles cannot be pickled or moved between processes; reopen from history instead.
- **Changed in 0.8.1:** `stream.SMA(close)` now returns a *handle*, not a value. Old code
  `if stream.CDLDOJI(o, h, l, c):` silently became always-true. Use `.value`.

## 5. Settings (process-wide)

```python
talib.set_unstable_period('ALL', talib.UNSTABLE_AUTO_PREC_4)  # auto, 4 significant digits
talib.set_unstable_period('RSI', talib.UNSTABLE_AUTO_PREC_8)  # tighter for one id
talib.set_unstable_period('EMA', 30)                          # fixed bar count
talib.get_unstable_period('RSI')                              # reads back what was set
```

- Ids: an indicator name string from the owner list (see [overview.md](overview.md)), or `'ALL'`.
- Values: a bar count (default `0` = discard nothing) or an Auto level constant.
- Dropping warm-up **lengthens the lookback** (`RSI(14)`: 14 → 154 at `PREC_4`).
- `talib.set_compatibility(mode)` / `get_compatibility()` select legacy MetaStock-compatible behaviour;
  rarely needed, and it changes values.
- Changing any of these while a call is running or a stream handle (even a copy) is alive raises
  `RuntimeError`. Set them once, before computing.
- Do **not** change settings mid-backtest unless you also recompute the history: a handle opened under
  one setting keeps its state.

## 6. Threads

Indicator calls and stream operations release the GIL on regular CPython, so independent calls run in
parallel. One stream handle is protected by a per-handle mutex: never run two writes on one handle.
Do not modify or resize an input array while a call is using it.

## 7. Errors

| Situation | What you get |
| :-- | :-- |
| Parameter outside its accepted range | `Exception` (message from TA-Lib: e.g. `Invalid TA_BAD_PARAM`) |
| Too little data (batch) | **No error** — an all-NaN / empty result. Test the values, not the call |
| Too little data (stream open) | `talib.InsufficientHistory` |
| Empty input array | Empty output, no call into the C library |
| Two of `pandas`/`polars` in one call | `Exception` |
| Settings changed while busy | `RuntimeError` |
| Unknown function name | `talib.abstract.Function` raises `Exception` |

Parameter validation happens per function: a value inside the documented range can still be rejected for
that function (`FRAMA` requires an even period, `MAVP` requires `minperiod <= maxperiod`).

## 8. C names → Python names

| C | Python |
| :-- | :-- |
| `TA_RSI(...)`, `TA_RSI_Lookback(14)` | `talib.RSI(real, timeperiod=14)`, `abstract.Function("RSI", timeperiod=14).lookback` |
| `optInTimePeriod` | `timeperiod` |
| `optInSlowK_MAType` | `slowk_matype` |
| `TA_MAType_SMA` (int 0) | `talib.MA_Type.SMA` (int 0) |
| `inReal`, `inHigh`, `inLow`, `inClose`, `inVolume` | `real`, `high`, `low`, `close`, `volume` |
| `outReal`, `outSlowK`, `outInteger` | positional element of the returned array/tuple |
| `TA_SetUnstablePeriod` | `talib.set_unstable_period` |

`talib.MA_Type` is a namespace, **not** an `enum.Enum` (the `.pyi` stub, which declares `class MA_Type(Enum)`,
is wrong): `MA_Type.SMA` … `MA_Type.SSF` are the plain integers 0–16, `MA_Type[n]` returns the readable name
of value `n`, plain integers are accepted wherever a `matype` is expected, and `MA_Type(0)` /
`MA_Type['SMA']` raise `TypeError` / `KeyError`.
