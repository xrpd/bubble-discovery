"""Local comparison of explicitly supplied research profiles. Python 3.9+."""
import argparse
import datetime as dt
import json
import re
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def unique(pairs):
    obj = dict(pairs)
    require(len(obj) == len(pairs), "duplicate field")
    return obj


def date(value):
    require(isinstance(value, str) and re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", value),
            "expected YYYY-MM-DD")
    return dt.date.fromisoformat(value)


def token(s):
    require(isinstance(s, str) and re.fullmatch("[a-z][a-z0-9-]{0,39}", s),
            "expected a short lower-case identifier")


def line(s):
    require(isinstance(s, str) and s.strip() and len(s) <= 240 and s.isprintable(),
            "expected 1 to 240 printable characters")


def read(path):
    with Path(path).open("rb") as f:
        raw = f.read(8193)
    require(len(raw) <= 8192, "profile exceeds 8 KiB")
    p = json.loads(raw.decode("utf-8"), object_pairs_hook=unique)
    fields = {"version", "id", "name", "contact", "listing", "expires", "asks", "offers"}
    require(type(p) is dict and set(p) == fields, "unexpected or missing fields")
    require(type(p["version"]) is int and p["version"] == 1, "unknown version")
    token(p["id"])
    line(p["name"])
    line(p["contact"])
    require(p["listing"] in ("off", "direct", "public"), "unknown listing mode")
    date(p["expires"])
    for key in ("asks", "offers"):
        require(type(p[key]) is list and len(p[key]) <= 3, "expected up to three items")
        for item in p[key]:
            require(type(item) is dict and set(item) == {"text", "tag"}, "bad item")
            token(item["tag"])
            line(item["text"])
    require(p["asks"] or p["offers"], "empty profile")
    return p


def compare(cards, today, public_only=True):
    modes = ("public",) if public_only else ("direct", "public")
    live = [p for p in cards if p["listing"] in modes and date(p["expires"]) > today]
    require(len({p["id"] for p in live}) == len(live), "active id collision")
    return sorted({(a["id"], b["id"], ask["tag"], ask["text"], offer["text"])
                   for a in live for b in live if a["id"] != b["id"]
                   for ask in a["asks"] for offer in b["offers"]
                   if ask["tag"] == offer["tag"]})


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("as_of", type=date)
    parser.add_argument("files", nargs="+")
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--public-only", action="store_true", help="only public profiles (default)")
    mode.add_argument("--include-direct", action="store_true",
                      help="also compare direct profiles you have permission to read")
    args = parser.parse_args()
    try:
        results = compare([read(f) for f in args.files], args.as_of, not args.include_direct)
    except (ValueError, OSError, RecursionError) as err:
        parser.error(str(err))
    for asker, helper, tag, question, offer in results:
        print(f"{asker} could ask {helper} [{tag}]\n  Request: {question}\n  Offer:   {offer}")
    if not results:
        print("No matching tags among eligible profiles.")
