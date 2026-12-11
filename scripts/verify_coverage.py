#!/usr/bin/env python3
"""Check that this skill's catalog still covers the real TA-Lib function set.

Two layers:

  static  (always)  reference/catalog.json is internally consistent and matches the
                    TA-Lib.org category counts it was generated from.
  live    (--live)  compare against the installed `talib` build: function names,
                    category names, and (--run) an end-to-end call of every
                    function with default parameters on synthetic OHLCV.

Usage
-----
    python3 verify_coverage.py                 # static checks
    python3 verify_coverage.py --live          # + compare with installed talib
    python3 verify_coverage.py --live --run    # + call every function once
    python3 verify_coverage.py --json          # machine-readable report

Exit code is 0 when every check passed, 1 otherwise.
"""
import argparse
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CATALOG = os.path.join(HERE, "..", "reference", "catalog.json")

EXPECTED_TOTAL = 252
EXPECTED_CATEGORIES = {
    "Cycle Indicators": 8,
    "Math Operators": 12,
    "Math Transform": 15,
    "Momentum Indicators": 66,
    "Overlap Studies": 39,
    "Pattern Recognition": 61,
    "Price Transform": 6,
    "Statistic Functions": 17,
    "Volatility Indicators": 14,
    "Volume Indicators": 14,
}
# documented on TA-Lib.org but only in the unreleased TA-Lib C 0.8.5
UNRELEASED = {"MAXDD", "ZSCORE"}

STABILITIES = {
    "Start-Independent",
    "Initial Unstable Period",
    "Depends on MA Type",
    "Path-Dependent",
}

INPUTS = {
    "inReal", "inOpen", "inHigh", "inLow", "inClose", "inVolume", "inPeriods",
    "inReal0", "inReal1",
}


def load():
    with open(CATALOG, encoding="utf-8") as fh:
        return json.load(fh)


def check_static(data):
    problems, notes = [], []
    fns = data["functions"]

    if len(fns) != EXPECTED_TOTAL:
        problems.append(f"catalog has {len(fns)} records, expected {EXPECTED_TOTAL}")

    names = [e["name"] for e in fns]
    dupes = {n for n in names if names.count(n) > 1}
    if dupes:
        problems.append(f"duplicate records: {sorted(dupes)}")

    counts = {}
    for e in fns:
        counts[e["category"]] = counts.get(e["category"], 0) + 1
    if counts != EXPECTED_CATEGORIES:
        for cat, want in EXPECTED_CATEGORIES.items():
            got = counts.get(cat, 0)
            if got != want:
                problems.append(f"category {cat!r}: {got} records, expected {want}")
        for cat in counts:
            if cat not in EXPECTED_CATEGORIES:
                problems.append(f"unexpected category {cat!r}")

    for e in fns:
        n = e["name"]
        if not e.get("summary"):
            problems.append(f"{n}: empty summary")
        if not e.get("inputs"):
            problems.append(f"{n}: no inputs")
        if not e.get("outputs"):
            problems.append(f"{n}: no outputs")
        if e.get("stability") not in STABILITIES:
            problems.append(f"{n}: unknown stability {e.get('stability')!r}")
        for i in e.get("inputs", []):
            if i["name"] not in INPUTS:
                problems.append(f"{n}: unexpected input name {i['name']!r}")
            if not e.get("input_signs", {}).get(i["name"]):
                problems.append(f"{n}: input {i['name']} has no sign flags")
        for p in e.get("params", []):
            if p["name"] not in e.get("python_params", {}):
                problems.append(f"{n}: parameter {p['name']} has no Python keyword")
            if p["name"].startswith("optIn") is False:
                problems.append(f"{n}: parameter {p['name']} is not an optIn* name")
        has_py = bool(e.get("python"))
        if not has_py and n not in UNRELEASED:
            problems.append(f"{n}: no Python signature and not a known unreleased function")
        if has_py and e["python"]["n_out"] != len(e["outputs"]):
            problems.append(
                f"{n}: Python returns {e['python']['n_out']} value(s), page lists {len(e['outputs'])}"
            )

    py = [e["name"] for e in fns if e.get("python")]
    notes.append(f"{len(fns)} records, {len(py)} with a Python signature")
    missing_py = sorted(set(names) - set(py))
    if missing_py:
        notes.append("no Python signature: " + ", ".join(missing_py))
    return problems, notes


def synthetic(n=300, seed=7):
    import numpy as np

    rng = np.random.default_rng(seed)
    close = 100 + np.cumsum(rng.normal(0, 1, n))
    close = np.maximum(close, 1.0)
    high = close + np.abs(rng.normal(0.5, 0.2, n))
    low = close - np.abs(rng.normal(0.5, 0.2, n))
    open_ = np.clip(close + rng.normal(0, 0.5, n), low, high)
    volume = np.abs(rng.normal(1e6, 2e5, n))
    return {"inReal": close, "inOpen": open_, "inHigh": high, "inLow": low,
            "inClose": close, "inVolume": volume,
            "inReal0": close, "inReal1": np.roll(close, 3),
            "inPeriods": np.full(n, 10.0)}


def check_live(data, run=False):
    problems, notes = [], []
    try:
        import numpy as np
        import talib
    except Exception as exc:  # noqa: BLE001
        return [f"live checks requested but talib is not importable ({exc}); run: pip install TA-Lib"], []

    notes.append(f"talib {getattr(talib, '__version__', '?')} / C {getattr(talib, '__ta_version__', '?')}")

    installed = set(talib.get_functions())
    documented = {e["name"] for e in data["functions"]}
    missing = documented - installed
    extra = installed - documented
    unexpected_missing = missing - UNRELEASED
    if unexpected_missing:
        problems.append(
            "documented but missing from this talib build: " + ", ".join(sorted(unexpected_missing))
            + " (needs a newer TA-Lib C library)"
        )
    if missing:
        notes.append("documented, absent here (expected on 0.8.4): " + ", ".join(sorted(missing)))
    if extra:
        notes.append("installed but undocumented here (newer build?): " + ", ".join(sorted(extra)))

    groups = talib.get_function_groups()
    for cat, members in groups.items():
        ours = {e["name"] for e in data["functions"] if e["category"] == cat}
        if not ours:
            problems.append(f"talib reports category {cat!r}, which the catalog lacks")
            continue
        drift = set(members) - ours
        if drift:
            notes.append(f"{cat}: talib has members the catalog lists elsewhere: {sorted(drift)}")

    if not run:
        return problems, notes

    arrays = synthetic()
    # math transforms such as ACOS/ASIN need inputs inside [-1, 1]; price-scale
    # data is out of domain and the documented result is NaN, not a failure.
    small = dict(arrays)
    import numpy as np
    base = np.linspace(-0.9, 0.9, len(arrays["inReal"]))
    small.update({"inReal": base, "inClose": base,
                  "inOpen": base * 0.9, "inHigh": np.minimum(base * 1.05, 1.0),
                  "inLow": np.maximum(base * 0.95, -1.0),
                  "inReal0": base, "inReal1": np.roll(base, 3)})
    ok = allnan = 0
    failures = []
    for e in data["functions"]:
        name = e["name"]
        if name not in installed:
            continue
        try:
            fn = getattr(talib, name)
            args = [arrays[i["name"]] for i in e["inputs"]]
            res = fn(*args)
            outs = res if isinstance(res, tuple) else (res,)
            if len(outs) != len(e["outputs"]):
                failures.append(f"{name}: returned {len(outs)} outputs, page lists {len(e['outputs'])}")
                continue
            for arr in outs:
                if len(arr) != len(arrays["inReal"]):
                    failures.append(f"{name}: output length {len(arr)} != input length")
                    break
            else:
                floats = [o for o in outs if o.dtype.kind == "f"]
                if not floats:
                    ok += 1            # integer-only outputs (CDL*, index, trend flags)
                elif all(np.all(np.isnan(o)) for o in floats) and e["flags"].get("Can Output NaN or ±Inf"):
                    # in-domain retry: documented NaN outside the input domain is not a defect
                    retry = fn(*[small[i["name"]] for i in e["inputs"]])
                    retry = retry if isinstance(retry, tuple) else (retry,)
                    rfloats = [o for o in retry if o.dtype.kind == "f"]
                    if rfloats and not all(np.all(np.isnan(o)) for o in rfloats):
                        ok += 1
                        continue
                    allnan += 1
                    failures.append(f"{name}: all-NaN on {len(arrays['inReal'])} synthetic bars "
                                    f"(also on in-domain [-1,1] input)")
                elif all(np.all(np.isnan(o)) for o in floats):
                    allnan += 1
                    failures.append(f"{name}: all-NaN on {len(arrays['inReal'])} synthetic bars")
                else:
                    ok += 1
        except Exception as exc:  # noqa: BLE001
            failures.append(f"{name}: {type(exc).__name__}: {exc}")
    notes.append(f"smoke run: {ok} ok, {allnan} all-NaN, {len(failures)} failing")
    problems.extend(failures)
    return problems, notes


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--live", action="store_true", help="also compare with the installed talib")
    ap.add_argument("--run", action="store_true", help="with --live: call every function once")
    ap.add_argument("--json", action="store_true")
    args = ap.parse_args(argv)

    data = load()
    problems, notes = check_static(data)
    if args.live or args.run:
        p2, n2 = check_live(data, run=args.run)
        problems += p2
        notes += n2

    if args.json:
        print(json.dumps({"ok": not problems, "problems": problems, "notes": notes}, indent=1))
    else:
        for n in notes:
            print("note: ", n)
        for p in problems:
            print("FAIL: ", p)
        print("\nOK — no discrepancies" if not problems else f"\n{len(problems)} problem(s)")
    return 0 if not problems else 1


if __name__ == "__main__":
    sys.exit(main())
