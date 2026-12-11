#!/usr/bin/env python3
"""Query the TA-Lib function catalog offline (no `talib` install needed).

The catalog is ../reference/catalog.json: one record per TA-Lib function, copied
from https://ta-lib.org/functions/ and merged with the ta-lib-python signatures.

Examples
--------
    python3 catalog.py stats
    python3 catalog.py list --category momentum
    python3 catalog.py list --input volume
    python3 catalog.py list --matype --python-only
    python3 catalog.py list --stability path
    python3 catalog.py search engulf
    python3 catalog.py show RSI BBANDS CDLHAMMER
    python3 catalog.py show RSI --json
"""
import argparse
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
CATALOG = os.path.join(HERE, "..", "reference", "catalog.json")

STAB_SHORT = {
    "Start-Independent": "start-indep.",
    "Initial Unstable Period": "unstable",
    "Depends on MA Type": "MA-type",
    "Path-Dependent": "path-dep.",
}
STAB_MATCH = {
    "start": "Start-Independent",
    "unstable": "Initial Unstable Period",
    "ma": "Depends on MA Type",
    "path": "Path-Dependent",
}


def load():
    with open(CATALOG, encoding="utf-8") as fh:
        return json.load(fh)


def cat_match(entry_cat, wanted):
    want = wanted.lower().replace("_", " ").replace("-", " ")
    have = entry_cat.lower().replace("-", " ")
    return want in have or have.startswith(want) or want.split()[0] == have.split()[0]


def stab_match(entry_stab, wanted):
    w = wanted.lower()
    for key, full in STAB_MATCH.items():
        if w.startswith(key) and entry_stab == full:
            return True
    return w in entry_stab.lower()


def inputs_of(entry):
    return {i["name"].replace("in", "", 1).lower() for i in entry["inputs"]}


def has_matype(entry):
    return any(p["type"].lower() == "matype" for p in entry["params"])


def filter_entries(entries, args):
    out = []
    for e in entries:
        if args.category and not cat_match(e["category"], args.category):
            continue
        if args.input and args.input.lower().rstrip("s") not in {
            i.rstrip("s") for i in inputs_of(e)
        }:
            continue
        if args.stability and not stab_match(e["stability"], args.stability):
            continue
        if args.matype and not has_matype(e):
            continue
        if args.python_only and not e["python"]:
            continue
        if args.not_in_python and e["python"]:
            continue
        if args.param and not any(
            args.param.lower() in p["name"].lower() or args.param.lower() in e["python_params"].get(p["name"], "")
            for p in e["params"]
        ):
            continue
        if args.output and not any(args.output.lower() in o["name"].lower() for o in e["outputs"]):
            continue
        out.append(e)
    if args.sort == "name":
        out.sort(key=lambda e: e["name"])
    elif args.sort == "version":
        out.sort(key=lambda e: (e["added"] or "", e["name"]))
    return out


def fmt_list(entries, show_cat=False):
    if not entries:
        return "no function matches those filters"
    name_w = max(len(e["name"]) for e in entries)
    lines = []
    for e in entries:
        ins = ",".join(i["name"].replace("in", "", 1).lower() for i in e["inputs"])
        outs = len(e["outputs"])
        ver = e["added"] + ("" if e["python"] else "*")
        head = f"{e['name']:<{name_w}}  {STAB_SHORT[e['stability']]:<12} v{ver:<6} {ins:<22} ->{outs}"
        if show_cat:
            head = f"{e['category']} | " + head
        lines.append(head + "  " + e["summary"][:96].rstrip())
    return "\n".join(lines)


def fmt_detail(e):
    L = []
    L.append(f"### {e['name']} — {e['title']}")
    L.append(f"category:   {e['category']}")
    L.append(f"summary:    {e['summary']}")
    if e["python"]:
        L.append(f"python:     {e['python']['signature']}")
        L.append(f"            -> {e['python']['returns']}")
        if e["python"].get("stub_note"):
            L.append(f"            note: {e['python']['stub_note']}")
    else:
        L.append(f"python:     NOT AVAILABLE — {e.get('python_note', '')}")
    def _in(i):
        s = e.get("input_signs", {}).get(i["name"])
        return f"{i['name']} [{','.join(s)}] ({i['desc']})" if s else f"{i['name']} ({i['desc']})"

    L.append("inputs:     " + " · ".join(_in(i) for i in e["inputs"]))
    L.append("outputs:    " + " · ".join(f"{o['name']} ({o['desc']})" for o in e["outputs"]))
    if e["params"]:
        L.append("parameters:")
        for p in e["params"]:
            py = e["python_params"][p["name"]]
            L.append(
                f"  {p['name']} / {py} — {p['type']}, default {p['default']}, {p['accepted']}"
                f" — {p['desc']}"
            )
    else:
        L.append("parameters: none")
    L.append(f"stability:  {e['stability']}" + (f" ({e['stability_note']})" if e["stability_note"] else ""))
    flags = [k for k, v in e["flags"].items() if v]
    L.append(f"since:      TA-Lib {e['added']}" + (f" · flags: {', '.join(flags)}" if flags else ""))
    if e["output_values"]:
        L.append("output values: " + "; ".join(f"{ov['value']} = {ov['meaning']}" for ov in e["output_values"]))
    if e["formula_latex"]:
        L.append("formula:    (typeset — https://ta-lib.org/functions/%s.html)" % e["name"].lower())
    elif e.get("formula_text"):
        L.append("formula:    " + e["formula_text"])
    for n in e["notes"]:
        L.append(f"note:       {n}")
    if e["aliases"]:
        L.append("aliases:    " + "; ".join(e["aliases"]))
    if e["see_also"]:
        L.append("see also:   " + ", ".join(e["see_also"]))
    return "\n".join(L)


def cmd_stats(data):
    m = data["meta"]
    L = [f"{m['total_functions']} functions from {m['source']}",
         f"{m['python_available']} available in ta-lib-python 0.8.4", ""]
    width = max(len(c) for c in m["categories"])
    for c, n in m["categories"].items():
        L.append(f"  {c:<{width}}  {n:>3}")
    not_py = [e["name"] for e in data["functions"] if not e["python"]]
    L.append("")
    L.append("not in ta-lib-python 0.8.4: " + ", ".join(not_py))
    return "\n".join(L)


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = p.add_subparsers(dest="cmd")

    common = dict(
        category=["--category", "-c"],
        input=["--input", "-i"],
        stability=["--stability", "-s"],
    )

    def add_filters(sp):
        sp.add_argument("--category", "-c", help="category substring, e.g. momentum, overlap, pattern, volume")
        sp.add_argument("--input", "-i", help="declared input series, e.g. close, high, volume, real")
        sp.add_argument("--stability", "-s", help="start | unstable | ma | path")
        sp.add_argument("--matype", action="store_true", help="only functions taking an MA-type parameter")
        sp.add_argument("--python-only", action="store_true", help="only functions in ta-lib-python 0.8.4")
        sp.add_argument("--not-in-python", action="store_true", help="only functions missing from 0.8.4")
        sp.add_argument("--param", help="parameter name substring, e.g. matype, accel")
        sp.add_argument("--output", help="output name substring, e.g. signal, hist, upper")
        sp.add_argument("--sort", choices=["catalog", "name", "version"], default="catalog")
        sp.add_argument("--json", action="store_true")

    lst = sub.add_parser("list", help="list functions (default)")
    add_filters(lst)
    lst.add_argument("--limit", type=int)
    lst.add_argument("--show-category", action="store_true")

    sh = sub.add_parser("show", help="full record for one or more functions")
    sh.add_argument("names", nargs="+")
    sh.add_argument("--json", action="store_true")

    se = sub.add_parser("search", help="literal search in name, title, summary, aliases")
    se.add_argument("text")
    se.add_argument("--limit", type=int, default=40)
    se.add_argument("--json", action="store_true")

    sub.add_parser("stats", help="category counts")

    args = p.parse_args(argv)
    data = load()
    entries = data["functions"]

    if args.cmd == "stats":
        print(cmd_stats(data))
        return 0

    if args.cmd == "show":
        wanted = [n.upper() for n in args.names]
        found = [e for e in entries if e["name"] in wanted]
        missing = [n for n in wanted if n not in {e["name"] for e in found}]
        if args.json:
            print(json.dumps(found, indent=1, ensure_ascii=False))
        else:
            print("\n\n".join(fmt_detail(e) for e in found))
        if missing:
            print(f"\nunknown function(s): {', '.join(missing)}", file=sys.stderr)
            return 1
        return 0

    if args.cmd == "search":
        t = args.text.lower()
        hits = [
            e
            for e in entries
            if t in e["name"].lower()
            or t in e["title"].lower()
            or t in e["summary"].lower()
            or any(t in a.lower() for a in e["aliases"])
        ]
        if args.json:
            print(json.dumps(hits[: args.limit], indent=1, ensure_ascii=False))
        else:
            print(fmt_list(hits[: args.limit], show_cat=True))
            if len(hits) > args.limit:
                print(f"... {len(hits) - args.limit} more (raise --limit)")
        return 0

    # default: list
    if args.cmd is None:
        class A:
            pass
        args = p.parse_args(["list"])
    sel = filter_entries(entries, args)
    if getattr(args, "limit", None):
        sel = sel[: args.limit]
    if args.json:
        print(json.dumps(sel, indent=1, ensure_ascii=False))
    else:
        print(fmt_list(sel, show_cat=bool(getattr(args, "show_category", False))))
        print(f"\n{len(sel)} function(s)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
