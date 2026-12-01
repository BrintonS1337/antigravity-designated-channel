#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Recompute the published tables from data/replication/ and diff them.

The replication pack holds one row per topic, one row per post (with author
pseudonyms), the per-post tier/flag columns and the per-topic label tables.
This script rebuilds every aggregate that those layers define and reports a
value-by-value difference against the CSVs in data/. Anything not covered here
is listed in data/README.md under "Recomputation boundary".

Usage: python3 data/recompute.py [-v]
Exit code 0 = every compared value matches.
"""
import csv, os, statistics as st, sys
from collections import Counter, defaultdict
from datetime import datetime

HERE = os.path.dirname(os.path.abspath(__file__))
PACK = os.path.join(HERE, "replication")
VERBOSE = "-v" in sys.argv

checks = []


def cmp(name, published, computed, tol=0.0):
    if isinstance(published, (int, float)) and isinstance(computed, (int, float)):
        good = abs(float(published) - float(computed)) <= tol
    else:
        good = str(published) == str(computed)
    checks.append((name, good, published, computed))


def rd(p, base=HERE):
    with open(os.path.join(base, p), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def main():
    topics = rd("topics.csv", PACK)
    posts = rd("posts.csv", PACK)
    flags = rd("post_flags.csv", PACK)
    scope = rd("topic_scope.csv", PACK)
    fix = rd("topic_fixstatus.csv", PACK)
    issues = rd("topic_issues.csv", PACK)
    raw = rd("topic_issue_regex.csv", PACK)

    T = {r["topic_id"]: r for r in topics}
    in_scope = {r["topic_id"] for r in scope if r["in_scope"] == "1"}
    denom = len(in_scope)
    tier = {r["post_id"]: r["tier"] for r in flags}
    stats = {r["post_id"]: r for r in flags}
    fixd = {r["topic_id"]: r["fix_status"] for r in fix}
    month = lambda tid: T[tid]["created_at"][:7]
    stamp = lambda s: datetime.fromisoformat(s.replace("Z", "+00:00"))
    visible = [p for p in posts if p["hidden"] == "0"]

    # ---- layer counts ----
    cmp("topics = 8,179", 8179, len(topics))
    cmp("posts = 34,309", 34309, len(posts))
    cmp("analysis denominator = 8,134", 8134, denom)
    cmp("excluded topics = 45", 45, len(topics) - denom)
    cmp("replies = 26,130", 26130, sum(1 for p in posts if p["post_number"] != "1"))

    # ---- reply and identity coverage ----
    replied = {p["topic_id"] for p in visible if p["post_number"] != "1"}
    zero = in_scope - replied
    g = {p["topic_id"] for p in visible if tier.get(p["post_id"]) == "google"} & in_scope
    md = {p["topic_id"] for p in visible if tier.get(p["post_id"]) == "mod"} & in_scope
    cmp("no-reply topics = 2,534", 2534, len(zero))
    cmp("no-reply share = 31.2%", 31.2, round(len(zero) / denom * 100, 1))
    cmp("google-tier topics = 1,216", 1216, len(g))
    cmp("google-tier share = 14.9%", 14.9, round(len(g) / denom * 100, 1))
    cmp("moderator-flagged topics = 485", 485, len(md))
    cmp("moderator-flagged share = 6.0%", 6.0, round(len(md) / denom * 100, 1))
    cmp("google or moderator union = 1,693", 1693, len(g | md))
    cmp("union share = 20.8%", 20.8, round(len(g | md) / denom * 100, 1))

    # ---- closure ----
    fc = Counter(fixd.get(t, "") for t in in_scope)
    cmp("official_solved = 46", 46, fc["official_solved"])
    cmp("official_solved share = 0.57%", 0.57, round(fc["official_solved"] / denom * 100, 2))
    cmp("community_solved = 318", 318, fc["community_solved"])
    cmp("workaround_only = 257", 257, fc["workaround_only"])
    cmp("closed_unresolved = 49", 49, fc["closed_unresolved"])
    cmp("unresolved = 7,464", 7464, fc["unresolved"])
    cmp("unresolved_or_closed = 7,513", 7513, fc["unresolved"] + fc["closed_unresolved"])
    cmp("92.4% of topics", 92.4,
        round((fc["unresolved"] + fc["closed_unresolved"]) / denom * 100, 1))

    # ---- monthly baseline (05) ----
    m5 = rd("05_monthly_baseline.csv")
    by_m = defaultdict(lambda: dict(topics=0, zero=0, g=0, md=0, solved=0, wa=0))
    for t in in_scope:
        b = by_m[month(t)]
        b["topics"] += 1
        b["zero"] += t in zero
        b["g"] += t in g
        b["md"] += t in md
        b["solved"] += fixd.get(t) == "official_solved"
        b["wa"] += fixd.get(t) == "workaround_only"
    cmp("05: 13 months", 13, len(m5))
    cmp("05<->pack: month set", ",".join(r["month"] for r in m5), ",".join(sorted(by_m)))
    for r in m5:
        b = by_m[r["month"]]
        k = r["month"]
        cmp(f"05 {k}: topics", num(r["topics"]), b["topics"])
        cmp(f"05 {k}: zero_reply", num(r["zero_reply"]), b["zero"])
        cmp(f"05 {k}: google_touched", num(r["google_touched"]), b["g"])
        cmp(f"05 {k}: mod_touched", num(r["mod_touched"]), b["md"])
        cmp(f"05 {k}: fix_official_solved", num(r["fix_official_solved"]), b["solved"])
        cmp(f"05 {k}: fix_workaround_only", num(r["fix_workaround_only"]), b["wa"])
        cmp(f"05 {k}: zero_reply_pct", float(r["zero_reply_pct"]),
            round(b["zero"] / b["topics"] * 100, 1), 0.001)

    # ---- staff timeline (06) ----
    m6 = rd("06_staff_timeline.csv")
    b6 = defaultdict(lambda: dict(gp=0, au=set(), res=0, md=0, mau=set()))
    for p in visible:
        b = b6[p["created_at"][:7]]
        t = tier.get(p["post_id"])
        if t == "google":
            b["gp"] += 1
            b["au"].add(p["author_hash"])
            b["res"] += stats[p["post_id"]]["is_resolution"] == "1"
        elif t == "mod":
            b["md"] += 1
            b["mau"].add(p["author_hash"])
    for r in m6:
        b = b6[r["month"]]
        k = r["month"]
        cmp(f"06 {k}: google_posts", num(r["google_posts"]), b["gp"])
        cmp(f"06 {k}: distinct_staff", num(r["distinct_staff"]), len(b["au"]))
        cmp(f"06 {k}: resolution_posts", num(r["resolution_posts"]), b["res"])
        cmp(f"06 {k}: mod_posts", num(r["mod_posts"]), b["md"])
        cmp(f"06 {k}: distinct_mod", num(r["distinct_mod"]), len(b["mau"]))

    # ---- ban appeals (07) ----
    appeals = {r["topic_id"] for r in raw if r["issue_key"] == "tos_ban_appeal"}
    month7 = Counter(T[t]["created_at"][:7] for t in appeals if t in T)
    d7 = Counter(T[t]["created_at"][:10] for t in appeals if t in T)
    m7 = rd("07_ban_appeals_2026-11.csv")
    cmp("07: appeal topics in 2026-11 = 792", 792, month7["2026-11"])
    cmp("07: 30 daily rows", 30, len(m7))
    cmp("07: daily sum = 792", num_rows(m7, "appeal_topics"), 792)
    bad = [r["date"] for r in m7 if num(r["appeal_topics"]) != d7.get(r["date"], 0)]
    cmp("07: every day matches the pack", "", ",".join(bad))

    # ---- first response (08) ----
    m8 = rd("08_first_response.csv")
    first_g, first_a = {}, {}
    for p in visible:
        if p["post_number"] == "1":
            continue
        tid = p["topic_id"]
        ts = stamp(p["created_at"])
        if tid not in first_a or ts < first_a[tid]:
            first_a[tid] = ts
        if tier.get(p["post_id"]) == "google" and (tid not in first_g or ts < first_g[tid]):
            first_g[tid] = ts
    rows8 = {}
    for tid in first_g:
        if tid not in in_scope:
            continue
        c = stamp(T[tid]["created_at"])
        rows8[tid] = ((first_g[tid] - c).total_seconds() / 3600,
                      (first_a[tid] - c).total_seconds() / 3600 if tid in first_a else None)
    cmp("08: 1,216 rows", 1216, len(m8))
    cmp("08<->pack: topic set", len(m8), len(rows8))
    d = []
    worst = (0.0, "")
    for r in m8:
        if r["topic_id"] not in rows8:
            continue
        dg, da = rows8[r["topic_id"]]
        d.append(dg)
        dd = abs(dg - float(r["delay_hours"]))
        if dd > worst[0]:
            worst = (dd, r["topic_id"])
        if r["first_reply_hours"]:
            dd = abs(da - float(r["first_reply_hours"]))
            if dd > worst[0]:
                worst = (dd, r["topic_id"])
    cmp("08: max per-row delay difference < 0.01 h", worst[0] < 0.01, True)
    d.sort()
    a = sorted(float(r["first_reply_hours"]) for r in m8 if r["first_reply_hours"])
    cmp("08: median google-tier reply = 41.6 h", 41.6, round(st.median(d), 1))
    cmp("08: mean = 139.1 h", 139.1, round(st.mean(d), 1))
    cmp("08: p90 = 374.4 h", 374.4, round(pctl(d, 0.9), 1))
    cmp("08: >7 days = 20.8%", 20.8, round(sum(1 for x in d if x > 168) / len(d) * 100, 1))
    cmp("08: median any-author reply = 15.0 h", 15.0, round(st.median(a), 1))

    # ---- 2026-08 to 10 (10) ----
    m10 = rd("10_aug_oct_2026.csv")
    for r in m10:
        k = r["month"]
        rows = [t for t in in_scope if month(t) == k]
        gp = sum(1 for p in visible if p["created_at"][:7] == k and tier.get(p["post_id"]) == "google")
        mp = sum(1 for p in visible if p["created_at"][:7] == k and tier.get(p["post_id"]) == "mod")
        zr = sum(1 for t in rows if t in zero)
        fams = {i["issue_key"] for i in issues if i["topic_id"] in set(rows)}
        cmp(f"10 {k}: new_topics", num(r["new_topics"]), len(rows))
        cmp(f"10 {k}: google_posts", num(r["google_posts"]), gp)
        cmp(f"10 {k}: mod_posts", num(r["mod_posts"]), mp)
        cmp(f"10 {k}: zero_reply", num(r["zero_reply"]), zr)
        cmp(f"10 {k}: zero_reply_pct", float(r["zero_reply_pct"]),
            round(zr / len(rows) * 100, 1), 0.001)
        cmp(f"10 {k}: issue_families", num(r["issue_families"]), len(fams))

    # ---- family tables (02, 03) ----
    per = defaultdict(set)
    for r in issues:
        per[r["issue_key"]].add(r["topic_id"])
    for r in rd("02_issue_families.csv"):
        k = r["issue_key"]
        got = per.get(k, set())
        cmp(f"02 {k}: mapped_topics", num(r["mapped_topics"]), len(got))
        nz = sum(1 for t in got if t not in replied)
        cmp(f"02 {k}: no_reply_topics", num(r["no_reply_topics"]), nz)
        cmp(f"02 {k}: no_reply_pct", float(r["no_reply_pct"]),
            round(nz / len(got) * 100, 1) if got else 0.0, 0.001)
    for r in rd("03_longest_unsolved.csv"):
        k = r["issue"]
        got = per.get(k, set())
        cmp(f"03 {k}: mapped_topics", num(r["mapped_topics"]), len(got))
        nz = sum(1 for t in got if t not in replied)
        cmp(f"03 {k}: no_reply_topics", num(r["no_reply_topics"]), nz)
        cmp(f"03 {k}: no_reply_pct", float(r["no_reply_pct"]),
            round(nz / len(got) * 100, 1) if got else 0.0, 0.001)

    # ---- report ----
    bad = [c for c in checks if not c[1]]
    print(f"recomputed {len(checks)} values from data/replication/ "
          f"({len(topics)} topics, {len(posts)} posts)")
    if bad:
        print(f"MISMATCH {len(bad)}")
        for name, _, pub, got in bad:
            print(f"  {name}: published={pub} recomputed={got}")
    else:
        print(f"PASS {len(checks)} / FAIL 0")
    if VERBOSE:
        for name, good, pub, got in checks:
            print(f"  {'ok ' if good else 'BAD'} {name}: {pub} vs {got}")
    return 1 if bad else 0


def num(v):
    return int(float(v))


def num_rows(rows, key):
    return sum(num(r[key]) for r in rows)


def pctl(xs, p):
    i = (len(xs) - 1) * p
    lo = int(i)
    hi = min(lo + 1, len(xs) - 1)
    return xs[lo] + (xs[hi] - xs[lo]) * (i - lo)


if __name__ == "__main__":
    sys.exit(main())
