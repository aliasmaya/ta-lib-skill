#!/usr/bin/env python3
"""Check that the behaviour this skill documents still holds in the installed talib.

`verify_coverage.py` checks the *catalog* against the C library's function list.
This script checks the *wrapper behaviours* the skill teaches: lookback access,
NaN warm-up, dtype strictness, the corrected parameter defaults, output arity,
`MA_Type`, the stream API, the unstable-period guard and the settings errors.

Every assertion was measured on TA-Lib 0.8.4 / ta-lib-python 0.8.4. A failure
means the installed build differs from what the skill says — fix the skill or pin
the version, do not assume the library is broken.

    python3 selftest.py            # needs `pip install TA-Lib`
    python3 selftest.py --json
"""
import argparse
import json
import sys

import numpy as np

try:
    import talib
    from talib import abstract, stream, MA_Type
except Exception as exc:  # noqa: BLE001
    print(f"cannot import talib ({exc}); run: pip install TA-Lib")
    raise SystemExit(2)

RESULTS = []


def check(title, fn):
    try:
        detail = fn()
        RESULTS.append({"check": title, "ok": True, "detail": detail})
    except AssertionError as exc:
        RESULTS.append({"check": title, "ok": False, "detail": str(exc)})
    except Exception as exc:  # noqa: BLE001
        RESULTS.append({"check": title, "ok": False, "detail": f"{type(exc).__name__}: {exc}"})


rng = np.random.default_rng(0)
N = 400
close = np.maximum(100 + np.cumsum(rng.normal(0, 1, N)), 1.0)
high = close + np.abs(rng.normal(0.5, 0.2, N))
low = close - np.abs(rng.normal(0.5, 0.2, N))
open_ = np.clip(close + rng.normal(0, 0.5, N), low, high)
volume = np.abs(rng.normal(1e6, 2e5, N))


# ---------------------------------------------------------------- functions
def t_lookback_is_abstract_only():
    assert not hasattr(talib.SMA, "lookback"), "talib.SMA.lookback() unexpectedly exists"
    lb = abstract.Function("SMA").lookback
    assert lb == 29, f"abstract SMA lookback {lb} != 29"
    assert abstract.Function("RSI", timeperiod=14).lookback == 14
    return "no talib.X.lookback; abstract.Function(...).lookback == 29 / 14"


def t_nan_warmup():
    out = talib.SMA(close, 30)
    assert len(out) == len(close), "output not padded to input length"
    assert np.isnan(out[:29]).all() and not np.isnan(out[29]), "NaN warm-up not at [0, lookback)"
    return "NaN for 29 bars, values from bar 29"


def t_dtype_strictness():
    for bad in (close.astype(np.float32), np.arange(N), list(close)):
        try:
            talib.SMA(bad, 5)
        except Exception:
            continue
        raise AssertionError(f"{type(bad).__name__}/{getattr(bad, 'dtype', '')} was accepted")
    return "float32 / int64 / list all rejected"


def t_corrected_defaults():
    # the .pyi stub renders these as 0; the compiled wrapper has the documented values
    same = []
    for name, args, kw in [
        ("SAR", (high, low), dict(acceleration=0.02, maximum=0.2)),
        ("MAMA", (close,), dict(fastlimit=0.5, slowlimit=0.05)),
        ("T3", (close,), dict(vfactor=0.7)),
        ("APO", (close,), dict(matype=MA_Type.EMA)),
        ("KDJ", (high, low, close), dict(slowk_matype=MA_Type.RMA, slowd_matype=MA_Type.RMA)),
    ]:
        a = getattr(talib, name)(*args)
        b = getattr(talib, name)(*args, **kw)
        a = a[0] if isinstance(a, tuple) else a
        b = b[0] if isinstance(b, tuple) else b
        assert np.array_equal(a, b, equal_nan=True), f"{name}: keyword form changes the result"
        same.append(name)
    return "kwargs equal defaults: " + ", ".join(same)


def t_output_arity():
    acc = talib.ACCBANDS(high, low, close)
    assert isinstance(acc, tuple) and len(acc) == 3, f"ACCBANDS arity {type(acc)}"
    htm = talib.HT_TRENDMODE(close)
    assert not isinstance(htm, tuple) and htm.dtype.kind == "i", "HT_TRENDMODE not a single int array"
    return "ACCBANDS -> 3 bands, HT_TRENDMODE -> 1 int array (the .pyi says otherwise)"


def t_obv_keyword():
    assert np.array_equal(talib.OBV(close, volume), talib.OBV(real=close, volume=volume), equal_nan=True)
    try:
        talib.OBV(close=close, volume=volume)
    except TypeError:
        return "OBV(real=) works, OBV(close=) rejected"
    raise AssertionError("OBV accepted close= as a keyword")


def t_pattern_values():
    pat = talib.CDLENGULFING(open_, high, low, close)
    assert pat.dtype == np.int32, f"CDL dtype {pat.dtype}"
    seen = set(np.unique(pat).tolist())
    assert seen <= {-200, -100, -80, 0, 80, 100, 200}, f"undocumented pattern values {seen}"
    return f"int32, values seen {sorted(seen)}"


def t_ma_type_namespace():
    assert MA_Type.SMA == 0 and isinstance(MA_Type.SMA, int), "MA_Type.SMA is not the int 0"
    assert MA_Type[0] == "Simple Moving Average", f"MA_Type[0] == {MA_Type[0]!r}"
    for bad in (lambda: MA_Type(0), lambda: MA_Type["SMA"]):
        try:
            bad()
        except (TypeError, KeyError):
            continue
        raise AssertionError("MA_Type is callable / subscriptable by name; is it an Enum now?")
    return "namespace of ints; MA_Type(0) and MA_Type['SMA'] raise"


def t_positional_equals_keyword():
    a = talib.STOCH(high, low, close, 5, 3, 0, 3, 0)
    b = talib.STOCH(high, low, close, fastk_period=5, slowk_period=3, slowk_matype=0,
                    slowd_period=3, slowd_matype=0)
    assert np.array_equal(a[0], b[0], equal_nan=True) and np.array_equal(a[1], b[1], equal_nan=True)
    return "STOCH positional == kwargs"


def t_abstract_api():
    fn = abstract.Function("rsi")
    assert fn.info["name"] == "RSI", "lowercase name rejected"
    fn.set_parameters({"timeperiod": 7})
    assert np.array_equal(fn.run({"close": close}), talib.RSI(close, 7), equal_nan=True)
    assert abstract.Function("MACD").output_names == ["macd", "macdsignal", "macdhist"]
    assert np.array_equal(
        abstract.SMA({"open": close, "close": close[::-1]}, timeperiod=10, price="open")[:50],
        talib.SMA(close, 10)[:50], equal_nan=True)
    return "set_parameters/run, price=, output_names"


def t_pandas_roundtrip():
    try:
        import pandas as pd
    except ImportError:
        return "pandas not installed, skipped"
    s = pd.Series(close, index=pd.date_range("2020-01-01", periods=N, freq="D"))
    out = talib.RSI(s, 14)
    assert isinstance(out, pd.Series) and out.index.equals(s.index), "Series/index not preserved"
    df = pd.DataFrame({"open": open_, "high": high, "low": low, "close": close, "volume": volume})
    assert len(abstract.Function("ATR").run(df)) == N, "DataFrame not accepted by the Abstract API"
    return "Series in -> Series out on the same index; DataFrame works via abstract"


def t_stream_api():
    h = stream.SMA(close, 30)
    assert h.value == talib.SMA(close, 30)[-1], "handle.value != batch last value"
    at_open = tuple(h.out_range)
    assert at_open == (29, N - 29), f"out_range at open {h.out_range}"
    ext = np.append(close, close[-1] + 1.0)
    preview = h.peek(ext[-1])
    assert h.value != preview, "peek committed the bar"
    assert tuple(h.out_range) == at_open, "peek moved the range"
    assert preview == talib.SMA(ext, 30)[-1], "peek != batch value for that bar"
    assert h.update(ext[-1]) == preview, "update != peek"
    assert tuple(h.out_range) == (29, N - 29 + 1), f"update did not extend out_range: {h.out_range}"
    fork = h.copy()
    assert fork.value == h.value
    handle, values = stream.RSI.open_and_fill(close, 14)
    assert np.array_equal(values, talib.RSI(close, 14), equal_nan=True), "open_and_fill values differ"
    del h, fork, handle
    try:
        stream.RSI(close[:5], 14)
    except talib.InsufficientHistory:
        return "value/peek/update/copy/out_range/open_and_fill/InsufficientHistory as documented"
    raise AssertionError("short history did not raise InsufficientHistory")


def t_unstable_period():
    before = abstract.Function("RSI", timeperiod=14).lookback
    talib.set_unstable_period("ALL", talib.UNSTABLE_AUTO_PREC_4)
    after = abstract.Function("RSI", timeperiod=14).lookback
    level = talib.get_unstable_period("RSI")
    talib.set_unstable_period("ALL", 0)
    assert (before, after) == (14, 154), f"PREC_4 lookback {before} -> {after}, expected 14 -> 154"
    assert level == talib.UNSTABLE_AUTO_PREC_4, f"get_unstable_period returned {level!r}"
    return "PREC_4: RSI lookback 14 -> 154; get_unstable_period reads the level back"


def t_settings_guard():
    h = stream.SMA(close, 30)
    try:
        talib.set_unstable_period("ALL", 0)
    except RuntimeError:
        del h
        return "RuntimeError while a stream handle is alive"
    del h
    raise AssertionError("settings change allowed while a handle was alive")


def t_flat_rsi():
    flat = np.full(60, 100.0)
    assert np.allclose(talib.RSI(flat, 14)[20:], 50.0, atol=1e-9), "flat input does not give 50"
    return "unchanged input -> RSI 50 (0 up to TA-Lib 0.8.1)"


def t_compatibility_is_inert():
    """set_compatibility is a legacy no-op in 0.8.4: it never changes a value."""
    x = np.linspace(100, 120, 60)
    base = talib.EMA(x, 10)
    for v in (1, 2, 99):
        talib.set_compatibility(v)
        assert talib.get_compatibility() == 0, f"get_compatibility() returned {talib.get_compatibility()} after set({v})"
        assert np.array_equal(talib.EMA(x, 10), base, equal_nan=True), f"set_compatibility({v}) changed EMA"
    talib.set_compatibility(0)
    return "set_compatibility accepted but inert; get_compatibility() stays 0"


def t_domain_nan():
    assert np.isnan(talib.ACOS(np.full(10, 100.0))).all(), "ACOS outside [-1,1] did not give NaN"
    return "ACOS outside [-1,1] -> NaN, as the documentation says"


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)

    for title, fn in [
        ("lookback lives on the Abstract API", t_lookback_is_abstract_only),
        ("NaN warm-up padding", t_nan_warmup),
        ("float64-only inputs", t_dtype_strictness),
        ("documented parameter defaults", t_corrected_defaults),
        ("output arity (stub bugs)", t_output_arity),
        ("OBV parameter name", t_obv_keyword),
        ("candlestick output values", t_pattern_values),
        ("MA_Type is not an Enum", t_ma_type_namespace),
        ("positional == keyword", t_positional_equals_keyword),
        ("Abstract API", t_abstract_api),
        ("pandas round-trip", t_pandas_roundtrip),
        ("stream API", t_stream_api),
        ("unstable period", t_unstable_period),
        ("settings guard", t_settings_guard),
        ("RSI on flat input", t_flat_rsi),
        ("compatibility setting", t_compatibility_is_inert),
        ("out-of-domain NaN", t_domain_nan),
    ]:
        check(title, fn)

    failed = [r for r in RESULTS if not r["ok"]]
    if args.json:
        print(json.dumps({"ok": not failed, "results": RESULTS}, indent=1))
    else:
        for r in RESULTS:
            print(("PASS  " if r["ok"] else "FAIL  ") + r["check"] + (" — " + str(r["detail"]) if r["detail"] else ""))
        print(f"\n{len(RESULTS) - len(failed)}/{len(RESULTS)} documented behaviours hold"
              + ("" if not failed else " — the skill text needs updating"))
    return 0 if not failed else 1


if __name__ == "__main__":
    sys.exit(main())
