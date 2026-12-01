#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""One-command recheck of every recomputable item in this repository.

Usage: python3 data/verify.py
Prints PASS / FAIL.

Recomputation boundary: this script checks aggregate-layer consistency --
cross-file sums, recomputed percentages, set constraints. The raw topic-level
crawl is not published, so the collector-side denominators (8,179 / 34,309 /
8,134) and the 48-family union (5,272 topics) cannot be reproduced here
(see "Recomputation boundary" in data/README.md).
"""
import csv
import difflib
import os
import statistics as st
from collections import Counter
from datetime import date

HERE = os.path.dirname(os.path.abspath(__file__))
R = []          # (status, message)


def ok(cond, msg, detail=""):
    R.append(("PASS" if cond else "FAIL", msg + (f"  [{detail}]" if detail and not cond else "")))


def rd(name):
    with open(os.path.join(HERE, name), encoding="utf-8") as f:
        return list(csv.DictReader(f))


def num(rows, key):
    return sum(int(r[key]) for r in rows)


ov = rd("01_overview.csv")
o = {r["metric"]: r for r in ov}
topics_raw, posts_raw = int(o["topics_crawled"]["value"]), int(o["posts_crawled"]["value"])
excluded, denom = int(o["topics_excluded"]["value"]), int(o["analysis_denominator"]["value"])

# ---- 01 internal arithmetic ----
ok(posts_raw - topics_raw == int(o["of_which_replies"]["value"]),
   "01: posts - topics = replies (34,309 - 8,179 = 26,130)")
ok(abs((posts_raw - topics_raw) / posts_raw * 100 - float(o["of_which_replies"]["value_pct"])) < 0.05,
   "01: reply share 76.2% is recomputable")
ok(topics_raw - excluded == denom, "01: topics - excluded = denominator (8,179 - 45 = 8,134)")

# ---- 05 monthly totals against 01 ----
m = rd("05_monthly_baseline.csv")
ok(len(m) == 13, "05: 13 monthly rows")
ok(num(m, "topics") == denom, "05: monthly topics sum = 8,134")
ok(num(m, "zero_reply") == int(o["zero_reply_topics"]["value"]), "05: monthly zero_reply sum = 2,534")
ok(num(m, "google_touched") == int(o["staff_touched_topics"]["value"]), "05: monthly google_touched sum = 1,216")
ok(num(m, "mod_touched") == int(o["mod_touched_topics"]["value"]), "05: monthly mod_touched sum = 485")
ok(num(m, "fix_official_solved") == int(o["officially_solved_topics"]["value"]),
   "05: monthly fix_official_solved sum = 46")
bad = [r["month"] for r in m
       if abs(round(int(r["zero_reply"]) / int(r["topics"]) * 100, 1) - float(r["zero_reply_pct"])) > 0.05
       or abs(round(int(r["google_touched"]) / int(r["topics"]) * 100, 1) - float(r["google_pct"])) > 0.05
       or abs(round(int(r["mod_touched"]) / int(r["topics"]) * 100, 1) - float(r["mod_pct"])) > 0.05]
ok(not bad, "05: monthly percentages are recomputable", f"mismatch {bad}")

# ---- 05 internal constraint: no-reply topics cannot carry a staff reply ----
overlap = [(r["month"], int(r["zero_reply"]) + int(r["google_touched"]) - int(r["topics"]))
           for r in m if int(r["zero_reply"]) + int(r["google_touched"]) > int(r["topics"])]
ok(not overlap, "05: zero_reply and google_touched are disjoint by construction", f"{overlap}")
ok(num(m, "google_touched") + num(m, "mod_touched")
   >= int(o["staff_or_mod_touched_topics"]["value"]),
   "01<->05: staff_or_mod_touched <= google_touched + mod_touched (overlap allowed)")

# ---- 01 percentages ----
ok(abs(int(o["zero_reply_topics"]["value"]) / denom * 100 - 31.2) < 0.05, "01: 31.2% = 2,534 / 8,134")
ok(abs(int(o["staff_touched_topics"]["value"]) / denom * 100 - 14.9) < 0.05, "01: 14.9% = 1,216 / 8,134")
ok(abs(int(o["mod_touched_topics"]["value"]) / denom * 100 - 6.0) < 0.05, "01: 6.0% = 485 / 8,134")
ok(abs(int(o["staff_or_mod_touched_topics"]["value"]) / denom * 100 - 20.8) < 0.05,
   "01: 20.8% = 1,693 / 8,134")
ok(abs(int(o["officially_solved_topics"]["value"]) / denom * 100 - 0.57) < 0.01, "01: 0.57% = 46 / 8,134")
ok(abs(int(o["unresolved_or_closed_topics"]["value"]) / denom * 100 - 92.4) < 0.05,
   "01: 92.4% = 7,513 / 8,134")

# ---- 01 final-state distribution (REPORT table T5) ----
fin = {k.split(":", 1)[1]: int(v["value"]) for k, v in o.items() if k.startswith("final_state:")}
fin["official_solved"] = int(o["officially_solved_topics"]["value"])
ok(sum(fin.values()) == denom, "01: the five final states sum to 8,134", f"{fin}")
ok(fin["unresolved"] + fin["closed_unresolved"] == int(o["unresolved_or_closed_topics"]["value"]),
   "01: unresolved + closed_unresolved = 7,513 (92.4%)")
ok(fin["workaround_only"] == sum(int(r["fix_workaround_only"]) for r in rd("05_monthly_baseline.csv")),
   "01<->05: workaround_only = 257")
ok(fin["community_solved"] + fin["workaround_only"] == 575,
   "01: community_solved + workaround_only = 575")
ok(abs((fin["community_solved"] + fin["workaround_only"]) / denom * 100 - 7.07) < 0.01,
   "01: 575 / 8,134 = 7.07%")

# ---- 02 family table ----
fam = rd("02_issue_families.csv")
ok(len(fam) == 48, "02: 48 families")
ok(sum(int(r["topic_count"]) for r in fam) == 9252, "02: family topic sum = 9,252 (overlapping, not a union)")
ok(all(int(r["unique_authors"]) <= int(r["topic_count"]) for r in fam), "02: authors <= topics (within family)")
ok(sum(1 for r in fam if r["arg_eligible"] == "N") == 5,
   "02: excluded low-precision families = 5 (uniform threshold: point estimate < 0.65)")
low = [r for r in fam if r["audit_precision"] and float(r["audit_precision"]) < 0.65]
ok({r["issue_key"] for r in low} == {r["issue_key"] for r in fam if r["arg_eligible"] == "N"},
   "02: the arg_eligible=N set is exactly the families with precision < 0.65")
ok(sum(1 for r in fam if int(r["span_days"]) >= 300) == 33, "02: families with span >= 300 days = 33")
elig = [r for r in fam if int(r["span_days"]) >= 300 and r["arg_eligible"] == "Y"]
ok(len(elig) == 29, "02: span >= 300 days and not excluded = 29")
sp = sorted(int(r["span_days"]) for r in elig)
ok((sp[0], sp[-1], st.median(sp)) == (301, 375, 335),
   "02: 29 families span 301-375 days, median 335", f"{sp[0]}/{sp[-1]}/{st.median(sp)}")

# ---- 03 longest-lived families ----
t3 = rd("03_longest_unsolved.csv")
f2 = {r["issue_key"]: r for r in fam}
ok(len(t3) == 22, "03: 22 families (span >= 300 days, not excluded, evidence topic assigned)")
mism = []
for r in t3:
    a = f2[r["issue"]]
    for k, k2 in [("topics", "topic_count"), ("authors", "unique_authors"), ("span", "span_days"),
                  ("no_reply_pct", "no_reply_pct"), ("g_pct", "google_reply_pct"),
                  ("mapped_topics", "mapped_topics")]:
        if r[k] != a[k2]:
            mism.append(f"{r['issue']}.{k}")
ok(not mism, "03<->02: topics/authors/span/no-reply%/staff%/mapped agree value by value", f"{mism}")
ok(all(int(r["span"]) >= 300 for r in t3), "03: all rows satisfy span >= 300")
ok(all(f2[r["issue"]]["arg_eligible"] == "Y" for r in t3), "03: no excluded family present")
ok(all(int(r["evidence_g_posts"]) == 0 for r in t3), "03: every evidence topic has zero google-tier replies (22/22)")
ok(len({r["evidence_tid"] for r in t3}) == len(t3), "03: evidence topics are not reused")

# ---- 04 failure-recurrence spans ----
ap = rd("04_attack_points.csv")
ok(all(abs(int(r["zero_official"]) / int(r["topics"]) * 100 - float(r["zero_official_pct"])) < 0.15 for r in ap),
   "04: zero_official_pct is recomputable from counts")
ok([int(r["span_days"]) for r in ap[:3]] == [367, 359, 349],
   "04: top three spans 367 / 359 / 349 days (first-mention basis)")
_first_failure = {"Remote development (Remote SSH / Tunnel)": "2025-12-02", "Dev Container": "2025-12-01"}
_fail_spans = [(date.fromisoformat(r["last"]) - date.fromisoformat(_first_failure[r["point"]])).days
               for r in ap if r["point"] in _first_failure]
ok(_fail_spans == [362, 355],
   "04: spans measured from the first failure report = 362 / 355 days", f"{_fail_spans}")

# ---- 07 ban appeals ----
ba = rd("07_ban_appeals_2026-11.csv")
ok(num(ba, "appeal_topics") == 792 and len(ba) == 30, "07: 30 days, 792 topics in total")
peak = max(ba, key=lambda r: int(r["appeal_topics"]))
ok((peak["date"], int(peak["appeal_topics"])) == ("2026-11-17", 71), "07: peak 71 topics (2026-11-17)")

# ---- 08 first response ----
fr = rd("08_first_response.csv")
d = sorted(float(r["delay_hours"]) for r in fr)
a = sorted(float(r["first_reply_hours"]) for r in fr if r["first_reply_hours"])
med = st.median(d)


def pctl(xs, p):
    i = (len(xs) - 1) * p
    lo = int(i)
    hi = min(lo + 1, len(xs) - 1)
    return xs[lo] + (xs[hi] - xs[lo]) * (i - lo)


ok(len(fr) == 1216 == len({r["topic_id"] for r in fr}), "08: 1,216 rows and topic_id is unique")
ok(abs(med - 41.6) < 0.05, "08: median google-tier response 41.6 hours", f"{med:.3f}")
ok(abs(st.mean(d) - 139.1) < 0.05, "08: mean 139.1 hours", f"{st.mean(d):.2f}")
ok(abs(pctl(d, 0.9) - 374.4) < 0.1, "08: p90 = 374.4 hours (linear interpolation)", f"{pctl(d, 0.9):.2f}")
ok(abs(sum(1 for x in d if x > 168) / len(d) * 100 - 20.8) < 0.05, "08: >7 days = 20.8%")
ok(abs(sum(1 for x in d if x > 720) / len(d) * 100 - 4.8) < 0.05, "08: >30 days = 4.8%")
ok(abs(st.median(a) - 15.0) < 0.05, "08: median first reply of any author 15.0 hours", f"{st.median(a):.2f}")
ok(abs(sum(1 for x in a if x > 168) / len(a) * 100 - 9.8) < 0.05, "08: any-author >7 days = 9.8%")
mm = Counter(r["created"][:7] for r in fr)
ok(all(mm.get(r["month"], 0) == int(r["google_touched"]) for r in m),
   "08<->05: rows per month = google_touched")
sus = [r for r in fr if r["staff_topic_suspect"] == "1"]
ok(len(sus) == 1, "08: topics opened by the replying account (<1.2 min) = 1")
clean = sorted(float(r["delay_hours"]) for r in fr if r["staff_topic_suspect"] == "0")
ok(abs(st.median(clean) - 41.7) < 0.05, "08: median after removing that row = 41.7 hours", f"{st.median(clean):.2f}")
ok(abs(len(clean) / denom * 100 - 14.9) < 0.05, "08: coverage after removal = 14.9%")

# ---- 09 manual audit ----
au = rd("09_method_audit.csv")
c = Counter(r["counted_as"] for r in au)
ok(len(au) == 84 and (c["correct"], c["wrong"], c["borderline"]) == (51, 24, 9),
   "09: 84 rows, correct 51 / wrong 24 / borderline 9")
ok(abs(51 / 84 * 100 - 60.7) < 0.05, "09: 60.7% = 51 / 84 (borderline counted as failure)")
ok(abs(51 / 75 * 100 - 68.0) < 0.05, "09: 68.0% = 51 / 75 (borderline excluded)")
noise = [r for r in au if r["group"].startswith("B:")]
ok(len(noise) == 12 and sum(1 for r in noise if r["verdict"] == "F") == 11,
   "09: 11 of the 12 residual samples do belong to a family (recall gap, not noise)")
ok(sum(1 for r in au if r["group"].startswith("family:")) == 50, "09: family-level audit 10 families x 5 = 50 rows")
dg = [r for r in au if r["group"].startswith("D:")]
ok(len(dg) == 10 and all(r["verdict"] == "T" for r in dg),
   "09: group D (resolution) 10/10 hits (supports the strict official_solved rule)")

# ---- 10 August-October 2026 ----
sq = rd("10_aug_oct_2026.csv")
ok(num(sq, "new_topics") == 1342, "10: 1,342 new topics, Aug-Oct")
ok(num(sq, "google_posts") == 0, "10: Google-title posts, Aug-Oct = 0")
ok(num(sq, "mod_posts") == 245, "10: moderator-flagged posts, Aug-Oct = 245")
ok(num(sq, "zero_reply") == 280, "10: zero-reply sum, Aug-Oct = 280")
ok(all(abs(round(int(r["zero_reply"]) / int(r["new_topics"]) * 100, 1)
           - float(r["zero_reply_pct"])) < 0.05 for r in sq),
   "10: zero-reply percentages are recomputable")

stf = rd("06_staff_timeline.csv")
ok(len(stf) == 13, "06: 13 monthly rows")
ok(sum(int(r["google_posts"]) for r in stf) == 1408, "06: Google-title posts sum = 1,408")
aug = {r["month"]: r for r in stf if r["month"] in ("2026-08", "2026-09", "2026-10")}
ok(len(aug) == 3 and all(int(r["google_posts"]) == 0 and int(r["mod_posts"]) > 0
                         for r in aug.values()),
   "06: Aug-Oct rows present, Google-title posts 0, moderator posts > 0")
ok(all(int(aug[r["month"]]["google_posts"]) == int(r["google_posts"])
       and int(aug[r["month"]]["mod_posts"]) == int(r["mod_posts"]) for r in sq),
   "06<->10: google_posts and mod_posts agree by month")
ok([r["month"] for r in stf] == [r["month"] for r in m], "06<->05: same 13 months in the same order")

# ---- 11 self-reported appeal waits ----
aw = rd("11_appeal_wait.csv")
row11 = {(r["scope"], r["bucket"]): r for r in aw}
sr = row11[("self_report", ">=72h")]
ok((int(sr["posts"]), int(sr["users"])) == (100, 96), "11: 100 self-reporting topics / 96 users")
bk = [r for r in aw if r["scope"] == "bucket"]
ok(sum(int(r["posts"]) for r in bk) == 100 and sum(int(r["users"]) for r in bk) == 96,
   "11: bucket sums = 100 topics / 96 users")
bad11 = [r["bucket"] for r in aw if int(sr["posts"]) and r["scope"] == "bucket"
         and abs(round(int(r["posts"]) / int(sr["posts"]) * 100, 1) - float(r["share_posts_pct"])) > 0.05]
ok(not bad11, "11: bucket percentages are recomputable from counts", f"{bad11}")
ok((int(row11[("summary", ">=7d")]["posts"]), int(row11[("summary", ">=7d")]["users"]),
     int(row11[("summary", ">=14d")]["posts"]), int(row11[("summary", ">=14d")]["users"]),
     int(row11[("summary", ">=30d")]["posts"]), int(row11[("summary", ">=30d")]["users"]))
   == (42, 39, 19, 17, 5, 5), "11: threshold summaries 42/39, 19/17, 5/5")
ok(sum(int(row11[("bucket", b)]["posts"]) for b in ("7-13", "14-29", "30-89", "90+")) == 42
   and sum(int(row11[("bucket", b)]["users"]) for b in ("7-13", "14-29", "30-89", "90+")) == 39,
   "11: >=7 days row = sum of the four buckets")

# ---- 12 appeal evidence ----
ev12 = rd("12_appeal_evidence.csv")
ok(len(ev12) == int(sr["posts"]) and len({r["author_hash"] for r in ev12}) == 96,
   "12: 100 rows and 96 distinct author hashes")
ok(all(int(r["wait_days"]) >= 3 and "username" not in r for r in ev12),
   "12: wait_days >= 3 and no username field")
ok(len({(r["topic_id"], r["post_no"]) for r in ev12}) == len(ev12)
   and all("2025-11-20" <= r["post_date"] <= "2026-11-30" for r in ev12),
   "12: (topic_id, post_no) unique and dates inside the crawl window")
wd = sorted(int(r["wait_days"]) for r in ev12)
ok(float(row11[("stat", "median_days")]["posts"]) == st.median(wd)
   and int(row11[("stat", "max_days")]["posts"]) == max(wd) == 244,
   "12<->11: median 5 days, longest 244 days")

# ---- ToS diff: a single changed block ----
p = os.path.join(HERE, "tos")
def lines(n):
    with open(os.path.join(p, n), encoding="utf-8") as f:
        return [l.rstrip("\n") for l in f]
old, new = lines("2026-11-30_old.txt"), lines("2026-12-01_new.txt")
blocks = [b for b in difflib.SequenceMatcher(None, old, new, autojunk=False).get_opcodes() if b[0] != "equal"]
ok(len(blocks) == 1 and blocks[0][0] == "replace",
   "tos: line-by-line comparison shows exactly 1 changed block", f"{blocks}")
if len(blocks) == 1:
    o0, o1, n0, n1 = blocks[0][1], blocks[0][2], blocks[0][3], blocks[0][4]
    oldp, newp = " ".join(old[o0:o1]), " ".join(new[n0:n1])
    ok("using OpenClaw with Antigravity OAuth" in oldp and "is a breach" in oldp,
       "tos: old section 6 classifies OpenClaw + OAuth as a breach")
    ok("is permitted" in newp and "appeal path for re-enablement" in newp
       and "no impact on your broader Google account" in newp,
       "tos: new section 6 permits it, adds an appeal path and a no-collateral clause")
    ok("Even when your Telemetry is toggled off" in " ".join(old)
       and "Even when your Telemetry is toggled off" in " ".join(new),
       "tos: section 5 (staff may view data; telemetry-off still uses data) is verbatim identical")
ok(old[-3].strip().endswith("antigravity/64") or "discuss.ai.google.dev/c/antigravity/64" in " ".join(old),
   "tos: the terms name the forum as the feedback channel")

# ---- No client version strings anywhere (not published) ----
import re

ver = re.compile(r"(?<![\d.])(?:v)?\d+\.\d+\.\d+", re.I)
hits = []
targets = [os.path.join(HERE, "..", "README.md"), os.path.join(HERE, "..", "REPORT.md"),
           os.path.join(HERE, "README.md")]
targets += [os.path.join(HERE, f) for f in os.listdir(HERE) if f.endswith(".csv")]
for p in targets:
    txt = open(p, encoding="utf-8").read()
    for m in ver.finditer(txt):
        hits.append(f"{os.path.basename(p)}:{m.group(0)}")
ok(not hits, "repository contains no client version strings (README / REPORT / data docs and CSVs)",
   f"{hits[:6]}")

# ---- output ----
for k, msg in R:
    print(f"{k:<5} {msg}")
fails = [r for r in R if r[0] == "FAIL"]
print(f"\n{len(R)} checks: PASS {sum(1 for r in R if r[0] == 'PASS')} / FAIL {len(fails)}")
raise SystemExit(1 if fails else 0)
