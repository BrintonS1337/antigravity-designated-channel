# The Designated Channel: 375 Days in the Antigravity Category

**Response coverage and closure in one category of the Build with Google AI Forum, 2025-11 to 2026-12.**

**8,134 question topics, 375 days, 0.57%.**

---

## What this is

A **complete** crawl of the Antigravity category of the Build with Google AI Forum (`discuss.ai.google.dev/c/antigravity/64`, one of the site's product categories) from 2025-11-20 to 2026-11-30, comprising 8,179 topics and 34,309 posts, giving a cleaned denominator of 8,134 topics, tested along five measurable dimensions of the Antigravity team's operational performance.

The address of that category is named in the last sentence of the Google Antigravity Additional Terms of Service as the designated feedback entry point. Throughout this report, the category is referred to as the forum.

Full argument in **[REPORT.md](REPORT.md)**. Aggregate figures are recomputed from `data/` (`python3 data/verify.py`, 85 checks), and the tables can be rebuilt from the per-topic records in `data/replication/` (`python3 data/recompute.py`). Post text is not published; boundaries in [data/README.md](data/README.md#recomputation-boundary).

## Key figures

| Indicator | Value |
|---|---|
| Denominator | 8,134 topics |
| No-reply rate | **31.2%** (2,534 topics) |
| Any reply | 68.8% (5,600 topics) |
| Google-title participation | **14.9%** (1,216 topics) |
| Participation, union with moderator-flagged accounts | **20.8%** (1,693 topics) |
| Officially "solved" | **46 topics = 0.57%** |
| Ended with no conclusion | **92.4%** (7,513 topics) |
| Longest-lived unsolved family | **375 days**, 744 topics, 689 authors |
| Longest non-account failures (remote development / Dev Container / language server crash) | **367 / 359 / 349 days** (first-mention basis; 362 / 355 / 349 from the first failure report), no google-tier reply 83.3% / 65.4% / 91.7% |
| Median first Google-title reply | **41.6 hours** (p90 374.4; 20.8% over 7 days) |
| Median first reply, any author | 15.0 hours, same 1,216 topics |
| Google-title posts, 2026-08/09/10 | **0** (moderator-flagged posts 9 / 119 / 117; 1,342 new topics, 46 issue families in the same period) |
| Ban-appeal topics, 2026-11 | **792** (single-day peak 71) |
| Self-reported appeal wait ≥7 days | **42 / 100 self-reports** (19 ≥14 days, 5 ≥30 days; longest 244 days) |

> **Conventions**
> ① The 34,309 figure is the collector-side sum of per-topic post counts; it is not directly comparable with the forum's live `post_count` (2026-12-01 12:40 UTC: 33,709 posts / 8,314 topics; a difference of about 600 posts, mostly posts deleted or hidden after collection).
> ② A topic counts as answered when it holds a visible post with `post_number > 1`; every reply-based figure is a count of that condition over the post table.

## Five-dimension model

Stated as a bare judgement, "operational neglect" can be disputed. It is therefore decomposed into five measurable dimensions:

| Dimension | Question | Result |
|---|---|---|
| **D1 Persistence** | has the issue persisted | 29 families spanning 301–375 days (median 335); 3 non-account failures at 367 / 359 / 349 days |
| **D2 Responsiveness** | does anyone respond | no reply 31.2%, Google-title coverage 14.9% (20.8% with moderator-flagged accounts); self-reported appeal wait ≥7 days 42% |
| **D3 Closure** | is a conclusion reached | confirmed fixes 0.57%, 92.4% with no conclusion |
| **D4 Accessibility** | do Google-title accounts post continuously | 2026-08 to 10: 0 Google-title posts, but 9 / 119 / 117 moderator-flagged posts |
| **D5 Fairness** | is the response evenly allocated | 792 appeal topics on the forum (no outcome data, so demand volume only); one post by a user with ~13K followers accompanied by a terms change within 46 hours |

The first three dimensions describe response quality, D4 the continuity of posting by identity tier, and **D5 the selectivity of response scope**.

## Key contrast: response latency and response coverage

**Median first Google-title reply 41.6 hours; no-reply rate 31.2%.**

Among the 1,216 topics that received a Google-title reply, that reply arrives at a median of 41.6 hours (p90 374.4; 20.8% take over seven days), while the first reply of any author in the same topics arrives at a median of 15.0 hours. Coverage by that channel is not continuous: 3 topics in 2026-05 (0.4%) and none from 2026-07 to 10; in those four months moderator-flagged accounts replied in 21, 10, 95 and 103 topics.

The no-reply rate does not track that channel: **17.6%–24.2% in 2026-01 to 03**, the busiest months for Google-title posts; **38.8%–48.8% in 2026-04 to 06**; **16.9%–39.6% in 2026-07 to 10**, when no Google-title account posted at all; and **31.5% in 2026-11**. Latency and coverage are independent indicators, and the identity tiers are a lower bound on official activity, because an account that answers without a Google title or a staff flag is counted as an ordinary user.

Two item types, same organisation, same period:

| Item | Object | Duration |
|---|---|---|
| A | §6 of the Terms of Service rewritten in full (Google's own risk) | **≤46 hours** |
| B | quota lockout (689 users affected) | **375 days** |

Ratio ≈196× (375×24 ÷ 46 = 195.7). The 2026-11-30 07:40 UTC capture still shows the old terms; the 2026-12-01 05:05 UTC capture shows the new ones. Usages the old text named as a breach are listed as permitted in the new text. Line-by-line comparison: the document has 9 clauses and only §6 changes; §5 (staff may access and view code; telemetry-off still uses data) is verbatim unchanged.

## Data

| Path | Content |
|---|---|
| `data/01_overview.csv` | conventions and all denominators |
| `data/02_issue_families.csv` | all 48 families |
| `data/03_longest_unsolved.csv` | 22 longest-lived families (≥300 days) + evidence topic per family |
| `data/04_attack_points.csv` | recurrence span of the same technical failures (exact strings, independent of family rules) |
| `data/05_monthly_baseline.csv` | 13-month baseline |
| `data/06_staff_timeline.csv` | monthly posting by Google-title and moderator-flagged accounts |
| `data/07_ban_appeals_2026-11.csv` | daily ban-appeal counts, November |
| `data/08_first_response.csv` | delays to the first Google-title reply and the first reply of any author, 1,216 topics |
| `data/09_method_audit.csv` | 84 manually audited rows (two conventions side by side) |
| `data/10_aug_oct_2026.csv` | monthly data for 2026-08 to 10 (Google-title and moderator-flagged posting) |
| `data/11_appeal_wait.csv` | self-reported wait distribution (all ≥72 h + buckets + thresholds) |
| `data/12_appeal_evidence.csv` | 100 verbatim evidence sentences |
| `data/tos/` | both versions of the terms + clause-by-clause diff |
| `data/evidence/` | X-event screenshot (account-disabled notice with the addressed account pixelated, user post, staff reply) |
| `data/replication/` | per-topic and per-post records with author pseudonyms, no post text (8.2 MB) |
| `data/verify.py` | recheck script (85 checks: 85 PASS / 0 FAIL) |
| `data/recompute.py` | rebuilds the tables from `data/replication/` and diffs them against the published CSVs |

Field dictionary and qualifiers: **[data/README.md](data/README.md)**

## Boundaries of the conclusions

Six prerequisites for citation (REPORT.md §1.5):

1. **No population proportions:** the forum is a negative sample; no figure can be extrapolated to "X% of users are affected".
2. **No legal judgement:** only the text, timing and content of the terms are recorded; legality is not assessed.
3. **No internal motives:** the causal link between the terms change and public reaction is graded as **inference** (grade C); the main conclusion does not depend on it.
4. Five families with a family-level audit point estimate below 0.65 are excluded under a **uniform threshold** (`app_crash`, `code_quality_regression`, `gemini4_locked_family`, `quota_drains_fast`, `non_gemini_unusable`) and are **not used in any argument**. n=5 cannot show that their precision is genuinely low; the treatment is a conservative exclusion, not a precision finding.
5. **No population distribution of appeal waits:** the 100 self-reports in `11` / `12` are a **self-selected sample** (users who write English and choose to post) and establish only that waits of this length exist; they cannot be read as "X% of appellants wait N days". Zero staff replies on the forum are not themselves a charge (staff state that appeals are handled only via the form).
6. **One collection, one verification path:** the per-topic records are published in `data/replication/` and recompute value by value, but no second crawl was taken, so a systematic error in collection would survive both scripts. The text-matching family counts and the family union are declared values (Appendix C of REPORT.md).

Even assuming 50% of the 2,534 no-reply topics are low-quality questions, about 1,267 would still need a response, against 46 Google-title confirmed fixes (a lower bound, see Appendix C). That assumption changes the proportion, not the direction.

## Citation

Reuse is welcome. Cite figures with the denominator (8,134); make no population inference and no legal judgement; keep the "statement 3 is an inference" qualifier when citing the causal chain; do not use the five families flagged `arg_eligible=N` (see `data/02_issue_families.csv`). Full qualifiers in [data/README.md](data/README.md#qualifiers-read-before-citing).

License: [CC BY 4.0](LICENSE). Forum quotations and the screenshot are third-party content, reproduced for review and criticism; rights in them remain with their authors.
