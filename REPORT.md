# The Designated Channel: 375 Days in the Antigravity Category

**Response coverage and closure in one category of the Build with Google AI Forum**

**2025-11 to 2026-12 | 8,134 topics, 34,309 posts**

| | |
|---|---|
| Period | 2025-11-20 → 2026-11-30 (UTC) |
| Data snapshot | 2026-11-30 |
| Report date | 2026-12-01 |
| Source | `discuss.ai.google.dev/c/antigravity/64`, the Antigravity category of the Build with Google AI Forum (the feedback channel named in the ToS) |
| License | CC BY 4.0 |

> Every table in this report can be rebuilt from the per-topic records in `data/replication/` (8,179 topics, 34,309 posts, author pseudonyms, no post text): `python3 data/recompute.py` recomputes 419 values and diffs them against the published tables, and `python3 data/verify.py` checks another 85 items across the files in `data/`. The text-matching family counts and the sentence-level extractions are the only declared values, listed in Appendix C. Claims that cannot be recomputed carry an evidence grade (A / B / C, see §9).

---

## Abstract

This report crawls every topic (8,179) and post (34,309) created in the Antigravity category of the Build with Google AI Forum during the 375 days since public launch, giving a cleaned denominator of 8,134 topics. Operational neglect is defined along five measurable dimensions (issue persistence, response coverage, resolution closure, channel accessibility, response fairness), and each dimension is reported with an indicator.

Results: **(1)** 29 issue families persist for **301–375 days** (**median 335**), with the largest family unsolved in 99.3% of its topics; three non-account failures run from the first two weeks of the dataset to the last week, the longest being **367 days** (first-mention basis; 362 days measured from the first failure report); **(2)** 31.2% of topics received no reply (2,534), replies from accounts carrying a Google title reach 14.9% of topics and 20.8% when moderator-flagged accounts are included, 46 topics are officially marked solved (0.57%), and 92.4% of topics end with no conclusion; **(3)** among topics that received a Google-title reply the median wait for that reply is 41.6 hours (p90 374.4; 20.8% over seven days), against 15.0 hours for the first reply of any author in the same topics; **(4)** Google-title posts are 0 in August–October 2026, while moderator-flagged accounts posted 9, 119 and 117 times in those months and reached 10, 95 and 103 new topics, so the category was not without responders; 1,342 topics covering 46 issue families were added in the same period.

The most discriminative evidence is a channel comparison: in November 2026 the forum produced 792 ban-appeal topics and no rule change followed; in the same period a user with roughly 13,000 followers reported the same class of event on X, a Google employee replied publicly "will talk to team and fix", and §6 of the Terms of Service was rewritten in full within **24.5–46 hours**. The new text lists as explicitly permitted the very usages the old text had classified as a breach, and adds an appeal path plus a no-collateral clause; a line-by-line comparison shows **§6 is the only changed clause in the document**.

The conclusion is therefore: **speed is not the bottleneck; coverage is. It was first allocated selectively, later zeroed out for a whole period, and the allocation tracked audience size rather than issue severity.**

---

## 1 Data and method

### 1.1 Source and period

Single source: the Antigravity category of the Build with Google AI Forum (`discuss.ai.google.dev/c/antigravity/64`, one of several product categories on the site), an address named in the last sentence of the Google Antigravity Additional Terms of Service as the feedback entry point, and the only one the terms designate. The category is referred to below as the forum. Collection covered full pagination of the category listing plus per-topic retrieval of the opening post and all replies: 273 listing pages, 8,179 topics, 34,309 posts, covering 2025-11-20 (first topic) to 2026-11-30. All times are UTC.

### 1.2 Denominator and cleaning

45 topics are removed from the 8,179 raw topics, giving a denominator of **8,134**:

| Exclusion | Count | Reason |
|---|---|---|
| Announcement / category-description topics | 2 | not user issues |
| MCP promotional posts | 43 | advertising, concentrated in one third-party ecosystem |

The exclusion list is kept row by row in `data/01_overview.csv`. Every percentage uses 8,134 as its denominator unless stated otherwise.

### 1.3 Identifying issue families

An "issue family" is the set of topics reporting the same reproducible failure or request, identified by a regex rule set (for example quota lockout, black screen, CLI session not persisted). The 48 families cover 5,272 topics (64.8%, a descriptive indicator). Five families have a family-level audit point estimate below 0.65 and are excluded from all argument (§1.4), so the coverage usable for argument does not exceed 64.8%.

Three constraints on the method:

- **Rules are human-reviewable.** All rules are text regexes; each hit keeps the source snippet (`post_issues.evidence`) for row-by-row checking.
- **Assignment does not use vector clustering.** The bge-m3 nearest-neighbour classifier had a false-positive rate of 0.25–0.48 (`data/README.md`), so vectors are used only to surface candidates, never to assign a family.
- **Topics and families are many-to-many.** A topic may belong to several families; the sum of family topic counts (9,252) therefore exceeds the union (5,272) by design.

The 35.2% not assigned to any family is a recall gap, not noise: a KMeans sample of residual topics found 11 of 12 hits in some family and 1 genuinely unrelated topic (the `B:NOISE` group in `09`).

### 1.4 Precision self-audit

84 topics were drawn by stratified sampling across families and judged blind (T = hit / F = miss / B = borderline): **T=51, F=24, B=9**. Two conventions are reported side by side (an earlier version mislabelled the second as "borderline counted as failure"; corrected here):

| Convention | Calculation | Result |
|---|---|---|
| Borderline counted as **failure** (strict) | 51 / 84 | **60.7%** |
| Borderline **excluded** | 51 / 75 | 68.0% |

By group: family group A 35/50 = 70.0%, group C 5/12 = 41.7%, group D 10/10 = 100%, and 1 of the 12 NOISE samples was genuinely noise. Row-level judgements are in `data/09_method_audit.csv` (the `counted_as` column gives each row's correct / wrong / borderline assignment).

Family samples contain 5 rows each and a 95% confidence interval of 5%–85%, which cannot support any per-family precision claim. The exclusion rule is therefore applied uniformly: any family with a family-level audit point estimate below 0.65 is excluded. Five families qualify: `app_crash` (313 topics), `code_quality_regression` (46), `gemini4_locked_family` (759), `quota_drains_fast` (141), `non_gemini_unusable` (62). The flag is written to the `arg_eligible` column of `data/02_issue_families.csv` and can be checked family by family; the dataset cited in this report contains none of these five.

This rule is a conservative choice, not a precision finding: n=5 likewise cannot show that these five families really are low-precision; it only means that, on equal evidence, they cannot be treated as confirmed families.

### 1.5 What this report does not claim

Four negative statements define the boundary of the conclusions:

1. **No population proportions.** Forum users are a negative sample; no figure here can be extrapolated to "X% of Antigravity users are affected". The report states only what happened inside the forum.
2. **No legal judgement.** The legality of the Terms of Service is not assessed; only the text, its timing and its content are recorded.
3. **No internal motives.** Google's internal decision process is not observable. Every causal statement is limited to two observable layers: **temporal adjacency** and **content correspondence**.
4. **One collection, one verification path.** 8,179 / 34,309 / 8,134 and the per-topic records behind them are published in `data/replication/` and recompute value by value (`recompute.py`), and `verify.py` re-derives the aggregate constraints (85 checks). This checks internal consistency only: no second crawl was taken, so a systematic error in collection would survive both scripts. The 48-family union of 5,272 and the text-matching family counts are declared at their pre-merge key set (Appendix C).

---

## 2 Core indicators

### 2.1 Indicator definitions and denominators

The report uses the following indicators, with names and conventions fixed throughout:

| Indicator | Definition | Denominator |
|---|---|---|
| Zero-reply topic | no reply of any kind inside the topic (community replies included) | 8,134 |
| Any reply | at least one reply inside the topic | 8,134 |
| Staff-touched topic | at least one post by a Google employee account | 8,134 |
| Officially solved (`official_solved`) | a staff account states the issue is fixed, or the OP confirms resolution under that staff involvement | 8,134 |
| No conclusion | final state `unresolved` or `closed_unresolved` | 8,134 |
| Span | `last_seen` − `first_seen` for a family, in days | issue family |
| Recurrence span | interval between the earliest and latest mention of an exact technical string, in days | technical string |

"Staff" is determined from the Google-employee title field of the posting account; the estimated misclassification level is below 5% (Appendix C).

### 2.2 Aggregate indicators

**Table T1 | Aggregate indicators (denominator 8,134)**

| Indicator | Value | Share |
|---|---|---|
| Topics / posts crawled | 8,179 / 34,309 | replies are 76.2% |
| Denominator (after cleaning) | 8,134 | 100% |
| Issue families | 48 (43 used in argument) | cover 5,272 topics = 64.8% (descriptive; the union used in argument is ≤ that value) |
| **No-reply topics** | **2,534** | **31.2%** |
| Any reply | 5,600 | 68.8% |
| Google-title reach | 1,216 | 14.9% |
| Moderator-flagged reach | 485 | 6.0% |
| Google-title or moderator-flagged (union) | 1,693 | 20.8% |
| **Officially "solved"** | **46** | **0.57%** |
| No conclusion (unresolved / closed_unresolved) | 7,513 | 92.4% |

"No reply" counts topics with no visible reply post and is computed from the post rows; the topic-level `reply_count` field is not used anywhere in this report (Appendix C). "Google-title" means the replying account's `user_title` contains `Google`; "moderator-flagged" means the account carries the staff, admin or moderator flag. The two sets overlap, so the union is smaller than the sum.

Two rows in T1 need a note on their difference: 31.2% of topics received no reply and 92.4% reached no conclusion. The gap of 61.2 percentage points is the share of topics that received a reply without recording a conclusion.

---

## 3 D1 Persistence: how long issues survive

**Table T2 | Longest-lived unsolved families that pass the audit (top 12)**

Convention: families in `02` with span ≥ 300 days and not excluded by the precision audit number **29, spanning 301–375 days, median 335**. The no-reply column is computed over `mapped_topics` (the topics still carrying a per-topic family mapping in the current data layer), not over `topic_count`; both columns are published in `02` and `03`. The table shows the top 12; `03` lists the **22** of them that have an independently assigned evidence topic and is a non-exhaustive display (rows that did not satisfy "≥ 300 days" in the earlier version have been removed).

| Issue family | Topics | Authors | First seen | Span (days) | Months | Unsolved % | No-reply % | Staff % | Evidence topic |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Quota lockout / ghost lockout | 744 | 689 | 2025-11-20 | 375 | 13 | 99.3 | 32.0 | 31.7 | [118146](https://discuss.ai.google.dev/t/118146) |
| Generalized complaint / unusable | 288 | 270 | 2025-11-25 | 370 | 13 | 99.0 | 30.2 | 19.4 | [117001](https://discuss.ai.google.dev/t/117001) |
| Feature request (unimplemented) | 166 | 148 | 2025-11-27 | 368 | 12 | 100.0 | 51.2 | 19.3 | [116597](https://discuss.ai.google.dev/t/116597) |
| Black screen / fails to start | 84 | 84 | 2025-11-26 | 368 | 13 | 100.0 | 34.4 | 9.5 | [133115](https://discuss.ai.google.dev/t/133115) |
| Safety filter false positive | 347 | 337 | 2025-12-01 | 364 | 12 | 100.0 | 27.9 | 16.4 | [137781](https://discuss.ai.google.dev/t/137781) |
| CLI session not persisted | 199 | 198 | 2025-12-01 | 363 | 12 | 100.0 | 39.7 | 3.5 | [145562](https://discuss.ai.google.dev/t/145562) |
| Update / install failure | 94 | 93 | 2025-12-01 | 360 | 12 | 96.8 | 23.7 | 29.8 | [118215](https://discuss.ai.google.dev/t/118215) |
| Account ineligible | 313 | 309 | 2025-12-10 | 355 | 12 | 99.0 | 28.4 | 8.3 | [122895](https://discuss.ai.google.dev/t/122895) |
| Cannot log in | 279 | 273 | 2025-12-10 | 355 | 12 | 99.3 | 23.3 | 24.7 | [111646](https://discuss.ai.google.dev/t/111646) |
| Session / file loss | 124 | 121 | 2025-12-11 | 354 | 12 | 99.2 | 20.3 | 27.4 | [137828](https://discuss.ai.google.dev/t/137828) |
| Quota reset time wrong | 432 | 406 | 2025-12-12 | 353 | 12 | 99.3 | 29.7 | 28.0 | [130121](https://discuss.ai.google.dev/t/130121) |
| Billing / refund / payment failure | 268 | 251 | 2025-12-12 | 353 | 12 | 98.9 | 31.3 | 26.5 | [135093](https://discuss.ai.google.dev/t/135093) |

Selection constraints for evidence topics: not marked `official_solved`, no reply from a google-tier account (one whose `user_title` contains `Google`), title matching the family regex, and membership in this family only. Four of the 22 carry a reply from a moderator-flagged staff account that has no Google title (`133115`, `145562`, `130121`, `128668`). That is disclosed rather than filtered, because it is the same account that answers without appearing in the google tier (Section 6), so "no staff reply in the topic" is not claimed for those four. The 22 families were assigned one each under these constraints with no reuse. Seven of the 29 families (`agent_unresponsive`, `error_3501`, `http_500`, `loadcodeassist_ineligible`, `oauth_callback_fail`, `opus_missing`, `subscription_not_recognized`) have no independently assigned evidence topic; they count toward the 29-family statistic but do not appear in this table.

**Table T3 | Recurrence span of the same technical failure**

Features are exact technical strings taken from post text (feature names, error text, error codes) and are independent of the family classification. The last column counts absence of google-tier replies only, so it is a lower bound on staff absence. The unit is a topic: repeated occurrences inside one topic count once, and the span is measured between the earliest and latest mention of the string in the whole corpus (**first-mention basis**, including the 2025-11-27 feature-request topic 110492). Counting only failure reports, the top three are **362 / 355 / 349 days**.

| Failure | Topics | Authors | First | Last | Span (days) | No google-tier reply |
|---|---|---|---|---|---|---|
| Remote development (Remote SSH / Tunnel) | 72 | 78 | 2025-11-27 | 2026-11-29 | **367** | 83.3% |
| Dev Container | 26 | 58 | 2025-11-27 | 2026-11-21 | **359** | 65.4% |
| language server crash (code 2) | 12 | 14 | 2025-12-15 | 2026-11-29 | **349** | 91.7% |
| Abnormal quota drain | 110 | 115 | 2026-01-09 | 2026-11-30 | **325** | 66.4% |
| Agent execution interruption | 133 | 156 | 2026-01-15 | 2026-11-26 | **315** | 72.9% |
| Quota charged on failed request | 212 | 222 | 2026-01-23 | 2026-11-30 | **311** | 80.2% |
| Login deadlock (Further action) | 114 | 127 | 2026-02-09 | 2026-11-30 | **294** | 96.5% |

The three non-account failures, all of which run from the first two weeks of the dataset to the last week:

- **Remote development (Remote SSH / Tunnel): 367 days (first-mention basis), 72 topics, 78 authors, 83.3% with no google-tier reply.** The earliest failure report is [110864](https://discuss.ai.google.dev/t/110864) (2025-12-02; the title reports `Remote SSH to Apple Silicon Mac fails` and names the cause as `darwin-arm binary missing`, i.e. the Apple Silicon target binary was not shipped in the package); first mention is earlier, in [110492](https://discuss.ai.google.dev/t/110492) (2025-11-27, a DevContainer feature-request topic discussing remote connection). Reported causes are individually specific: `bash not found via WSL relay`, `Hardcoded bash script`, Dev Container `tarball returns 404`. On 2026-05-20 a user asked directly what happened to remote dev / WSL support; by [205611](https://discuss.ai.google.dev/t/205611) (2026-11-26) the topic was still Remote SSH login timeouts.
- **Dev Container: 359 days (first-mention basis), 26 topics, 58 authors, 65.4% with no google-tier reply.** The earliest failure report is [110754](https://discuss.ai.google.dev/t/110754) (2025-12-01), titled `Remote server installation fails silently`; first mention is again 110492 on 2025-11-27. [145647](https://discuss.ai.google.dev/t/145647) on 2026-05-22 reports a Dev Container attach failure with `remote-server tarball returns 404`.
- **language server crash (code 2): 349 days, 12 topics, 14 authors, 91.7% with no google-tier reply.** The error text is identical verbatim across macOS Intel / Windows / Linux ARM64. The series starts at [112128](https://discuss.ai.google.dev/t/112128) (2025-12-15); by 2026-11, [200687](https://discuss.ai.google.dev/t/200687) records `Repeated language_server.exe code 2 crash loop`, and one user traced the root cause to specific lines: `log.Fatalf` at `server_common.go:58` / `:98`, with `Win32 ERROR_OPERATION_ABORTED (995)` neither handled nor retried on `AcceptEx`.

**D1 result**: 29 issue families were reported independently by different users over **301–375 days** (median 335, of which 22 have a per-family evidence topic); three non-account failures (remote development, Dev Container, language server crash) recur from the first two weeks of the dataset to the last week, at 367 / 359 / 349 days (T3). The three indicators (span, recurrence span, and distinct author count) correspond to long-unfixed systemic defects.

---

## 4 D2 Responsiveness: coverage and first-response latency

**Table T4 | Response coverage and latency (coverage denominator 8,134; latency denominator 1,216)**

| Indicator | Value | Share |
|---|---|---|
| No-reply topics | 2,534 | **31.2%** |
| Any reply | 5,600 | 68.8% |
| Google-title participation | 1,216 | 14.9% |
| Moderator-flagged participation | 485 | 6.0% |
| Google-title or moderator-flagged (union) | 1,693 | 20.8% |
| Median first Google-title reply | **41.6 hours** | n/a |
| Mean first Google-title reply | 139.1 hours | n/a |
| p90 first Google-title reply | 374.4 hours | n/a |
| First Google-title reply > 7 days | 253 topics | 20.8% of 1,216 |
| First Google-title reply > 30 days | 58 topics | 4.8% of 1,216 |
| Median first reply, any author (same 1,216 topics) | 15.0 hours | n/a |
| Any-author reply > 7 days | 119 topics | 9.8% of 1,216 |

Robustness check: one row has a Google-title delay below 1.2 minutes, where the replying account opened the topic. Excluding it leaves the median at 41.7 hours and coverage unchanged. The `staff_topic_suspect` column in `data/08_first_response.csv` flags that row, and the file carries both latency columns for every topic.

Response latency and coverage are independent indicators. Among the 1,216 topics that received a Google-title reply, the median wait for that reply is 41.6 hours, p90 is 374.4 hours, and 20.8% exceed seven days; the first reply of any author in the same topics arrives at a median of 15.0 hours. The difference between the two columns is the time a topic spends before an account carrying a Google title answers. Coverage by that channel is not continuous: 3 topics in 2026-05 (0.4%) and no new topic from 2026-07 through 2026-10, while moderator-flagged accounts replied in 21, 10, 95 and 103 of the topics created in those same four months.

Monthly data for the four periods of the series:

| Period | Posting status | New topics | No-reply rate |
|---|---|---|---|
| 2026-01 to 03 | Google-title posts 120 / 245 / 715; moderator-flagged 0 / 53 / 101 | 2,052 | 17.6%–24.2% |
| 2026-04 to 06 | Google-title posts 92 / 2 / 16; moderator-flagged 5 / 38 / 75 | 1,992 | 38.8%–48.8% |
| 2026-07 to 10 | Google-title posts 0; moderator-flagged 19 / 9 / 119 / 117 | 1,615 | 16.9%–39.6% |
| 2026-11 | 198 Google-title posts touching 197 topics; 23 moderator-flagged | 2,439 | 31.5% |

The no-reply rate spans 16.9% to 39.6% in 2026-07 to 10, when no Google-title account posted at all, so that channel does not drive the rate in either direction. It was 17.6% to 24.2% in 2026-01 to 03, the months of heaviest Google-title activity, and 31.5% in November 2026, the peak month for new topics.

**D2 result**: 31.2% of topics received no reply and 68.8% received one; Google-title reach is 14.9%, and 20.8% when moderator-flagged accounts are included. Among the topics that received a Google-title reply the median wait is 41.6 hours (p90 374.4; 20.8% over seven days), against 15.0 hours for the first reply of any author in the same topics. Latency and coverage do not move together: the wait for an official reply is long in the topics that get one, and a third of topics get no reply at all. The coverage rate moves between 16.9% and 48.8% across months in ways this design cannot attribute to a single channel, because the identity rule in `post_tier` cannot see a staff account that carries no Google title (Section 6).

### 4.1 The appeal channel: self-reported waits and status visibility

Prerequisite: zero staff replies on the forum are not themselves a charge. Staff stated repeatedly in 2026-11 that appeals are not handled on the forum:

> "Appeals are only processed through the official form. Posting your Error ID or email here does not add your account to the review queue, and forum moderators cannot check, speed up, or reverse a suspension." (source: [199195](https://discuss.ai.google.dev/t/199195), 2026-11-17)
> "automated processing on the official appeal form … typically takes 48 to 72 hours with no confirmation or status email" (source: [202508](https://discuss.ai.google.dev/t/202508), 2026-11-20)
> "there is no separate account-specific support channel for consumer Antigravity accounts beyond the official appeal form." (source: [203327](https://discuss.ai.google.dev/t/203327), 2026-11-23)

This section therefore measures the wait length and status visibility of the only channel, not the forum reply rate: the form sends no receipt and offers no status; the forum offers no lookup, no escalation and no reversal; Google One routes back to the same form.

**Table T4b | Self-reported appeal waits (`tos_ban_appeal` family, rule extraction)**

| Self-reported wait | Topics | Users | Share of self-reports |
|---|---|---|---|
| ≥72 hours (all self-reports) | 100 | 96 | 100% |
| 3–6 days | 58 | 57 | 58% |
| 7–13 days | 23 | 22 | 23% |
| 14–29 days | 14 | 12 | 14% |
| 30–89 days | 3 | 3 | 3% |
| ≥90 days | 2 | 2 | 2% |
| **≥7 days** | **42** | **39** | **42%** |
| ≥14 days | 19 | 17 | 19% |
| ≥30 days | 5 | 5 | 5% |

Median **5 days**, longest **244 days** ([202741](https://discuss.ai.google.dev/t/202741): `I originally submitted an appeal over seven months ago (around March 2026) and have not yet received a response.`). A random sample of 20 was checked manually: 19 hold, 1 is a follow-up email rather than a first appeal; after fixing year parsing another sample of 20 held 20/20.

Three observations:

1. **58% fall in the 3–6 day bucket.** That bucket is already past the 48–72 hour processing limit stated by staff, so the sample is not users complaining immediately after submitting.
2. **42% exceed one week and 5 users exceed one month.** The five largest are 244 / 90 / 60 / 31 / 30 days.
3. **No status is available during the wait.** Staff state "no confirmation or status email" and "there is no separate support channel"; forum replies only point back to the same form. User behaviour is limited to resubmitting and follow-up email (multiple users report resubmitting, with only automated acknowledgements in return).

**4.1 result**: the single staff-designated channel provides no receipt, no status lookup and no escalation path; of 100 self-reports, 42 had waited ≥7 days, 19 ≥14 days and 5 ≥30 days, the longest 244 days. Forum reply counts are not used as an indicator in this section.

> Convention: only non-staff posts inside the `tos_ban_appeal` family are counted; the wait is taken from an in-sentence duration or from a submission date projected onto the posting date, excluding commitment phrases such as "within 72 hours" and ban / quota durations; staff and moderator accounts are removed heuristically (including template accounts not flagged `official`). Rules and the manual sampling check are in `data/README.md`.

---

## 5 D3 Closure: the state reached after a reply

**Table T5 | Final state per topic (denominator 8,134)**

| Final state | Topics | Share |
|---|---|---|
| unresolved | 7,464 | 91.8% |
| community_solved | 318 | 3.9% |
| workaround_only | 257 | 3.2% |
| closed_unresolved | 49 | 0.6% |
| **official_solved** | **46** | **0.57%** |

The `official_solved` rule is strict: a staff account must state that the issue has been fixed, or the OP must confirm resolution under that staff involvement. 10 rows of this class were sampled and manually reviewed: 10/10 correct.

Of the 8,134 user issues, 46 therefore carry a public staff confirmation of a fix, which is one confirmed fix per 177 issues on average. `community_solved` and `workaround_only` together cover 575 topics (7.07%), 12.5 times the number of staff-confirmed fixes (46).

**D3 result**: reply volume and conclusion volume are two independent indicators. 68.8% of topics have a reply, 0.57% have a staff-confirmed fix, and 92.4% end with no conclusion (unresolved or closed_unresolved). Those topics reach no terminal state inside this channel.

---

## 6 D4 Accessibility: continuity of posting by identity tier

**Table T6 | Monthly posting by identity tier**

| Month | Google-title posts | Distinct accounts | Posts with a "solved" statement | Moderator-flagged posts | Distinct moderator accounts |
| --- | --- | --- | --- | --- | --- |
| 2025-11 | 1 | 1 | 0 | 0 | 0 |
| 2025-12 | 18 | 1 | 0 | 1 | 1 |
| 2026-01 | 120 | 6 | 1 | 0 | 0 |
| 2026-02 | 245 | 4 | 25 | 53 | 1 |
| 2026-03 | 715 | 5 | 12 | 101 | 1 |
| 2026-04 | 92 | 4 | 4 | 5 | 2 |
| 2026-05 | 2 | 2 | 2 | 38 | 3 |
| 2026-06 | 16 | 4 | 1 | 75 | 4 |
| 2026-07 | 1 | 1 | 0 | 19 | 2 |
| 2026-08 | 0 | 0 | 0 | 9 | 3 |
| 2026-09 | 0 | 0 | 0 | 119 | 1 |
| 2026-10 | 0 | 0 | 0 | 117 | 4 |
| 2026-11 | 198 | 3 | 2 | 23 | 3 |

**Table T7 | User side, August to October 2026**

| Month | New topics | Google-title posts | Moderator posts | No reply | No-reply rate | Issue families present |
| --- | --- | --- | --- | --- | --- | --- |
| 2026-08 | 261 | 0 | 9 | 77 | 29.5% | 39 |
| 2026-09 | 441 | 0 | 119 | 95 | 21.5% | 41 |
| 2026-10 | 640 | 0 | 117 | 108 | 16.9% | 44 |
| Total | **1,342** | **0** | **245** | **280** | 20.9% | **46 / 48** |

Between August and October 2026 no account carrying a Google title posted in the category: `06` reports 0 posts for those months, and `post_tier` assigns the google tier only to accounts whose `user_title` contains `Google`. Moderator-flagged accounts did post: 9, 119 and 117 times, reaching 10, 95 and 103 of the new topics created in those months, which is 3.8%, 21.5% and 16.1%. The two high-volume responder accounts in that window carry the trust-level title "Regular" rather than a Google title, so the identity rule places them outside the google tier; one of them carries no staff flag at all.

The indicator measures posting by accounts with a Google title, not the presence of responses. The no-reply rate in these three months is 29.5%, 21.5% and 16.9%, below the April to June values of 38.8% to 48.8%.

Posting volume on the user side did not decline: 1,342 topics over three months is 16.5% of all topics, and October's 640 is the highest single month outside November.

In 2026-11 Google-title posts return to 198 from 3 accounts, touching 197 topics, while moderator-flagged posts fall to 23. The same month adds 2,439 topics (annual peak), of which 792 are ban-appeal topics, with a single-day peak of 71 (11-17).

**D4 result**: Google-title posting is 0 in 2026-08 to 10 and 198 in 2026-11; moderator-flagged posting is 9 / 119 / 117 and 23. Posting is continuous in the aggregate series but not in the Google-title channel. The indicator cannot separate "no response" from "response by an account without a Google title" without a staff roster, which the forum does not publish.

---

## 7 D5 Fairness: channel differences in response coverage

§3–§6 report the quality and quantity of responses. This section examines their allocation: whether requests of the same nature receive the same handling on different channels.

### 7.1 Three-channel comparison

The last sentence of the Google Antigravity Additional Terms of Service reads:

> Please reach out on https://discuss.ai.google.dev/c/antigravity/64 with any questions or suggestions.

The forum is thus the feedback entry point designated by Google in its terms. Three groups follow from that:

**Table T8 | Handling of the same request across three channels**

| Group | Channel | Designated by Google | Request | Scale | Outcome |
|---|---|---|---|---|---|
| A | forum `/c/antigravity/64` | yes, named in the ToS | account suspended / wrongful ban appeal | **792 topics / 30 days** | terms unchanged |
| B | forum `/c/antigravity/64` | yes, named in the ToS | quota lockout, crashes, login failures, etc. | **2,534 no-reply topics** | longest unresolved 375 days |
| C | X (non-designated channel) | no | the same problem: account banned | **1 person / ~13,000 followers** | **clause rewritten in full within 24.5–46 hours** |

A and C are the same class of event (account ban); in channel status, A is named in the ToS and C is not. The difference between A and C is the audience size of the person speaking.

### 7.2 Event timeline (verifiable row by row)

**Table T9 | 2026-11-28 → 12-01**

| Time | Event | Evidence |
|---|---|---|
| 2026-11-28 | The user's account is disabled. Google's notice: "This account became unavailable on Nov 28, 2026", reason "created or used with multiple other accounts to violate Google's policies / might have been created by a computer program or bot" | `data/evidence/2026-11-29_itsnoahd_thread.png` |
| 2026-11-29 07:08 | @itsnoahd (Noah, ~13K followers) posts: "Sigh... my google account got banned." → 5.7M views / 9.8K likes / 1.4K reposts / 622 replies | <https://x.com/itsnoahd/status/2126815531189596363> (reach as captured in the screenshot) |
| 2026-11-29 | Google employee @OfficialLoganK replies publicly: "**will talk to team and fix**" (242.1K views / 2.4K likes) | same thread, `data/evidence/2026-11-29_itsnoahd_thread.png` |
| 2026-11-30 07:40 UTC | §6 of the terms is **still the old version**: it names "using OpenClaw with Antigravity OAuth is a breach", with the consequence "suspension or termination of your Antigravity and/or Gemini CLI accounts" | [Wayback capture](https://web.archive.org/web/20261130074056/https://antigravity.google/terms/) |
| 2026-12-01 05:05 UTC | §6 is **already the new version**: the same usages are listed as "is permitted", with an added "appeal path for re-enablement" and "no impact on your broader Google account" | [Wayback capture](https://web.archive.org/web/20261201050552/https://antigravity.google/terms) |

**Time relation**: the post went up at 2026-11-29 07:08; the capture 24.5 hours later (11-30 07:40) still shows the old text, and the capture 46 hours later (12-01 05:05) shows the new text. The two Wayback captures are 21.4 hours apart with no capture in between. The change therefore sits inside a 24.5–46 hour window after the post.

### 7.3 Clause diff

**Table T10 | Structural diff of §6**

| Element | Old version (≤2026-11-30) | New version (≥2026-12-01) |
|---|---|---|
| Prohibition boundary | "products not provided by us" (no boundary) | three decidable items: (a) taking credentials outside (b) modifying or bypassing the runtime, or acting as a model proxy (c) sharing or reselling entitlements |
| Named case | "**e.g. using OpenClaw with Antigravity OAuth … is a breach**" | **sentence deleted; the word "OpenClaw" disappears** |
| Permission list | none | five explicit permissions: third-party UI wrapping (ACP), being called as a tool/subagent from another harness, CLI headless, custom agents / MCP servers / skills / rules / hooks / plugins, supported prompt extensions |
| Remedy | not mentioned | "**with an appeal path for re-enablement**" |
| Collateral scope | "suspension or termination of your Antigravity **and/or Gemini CLI** accounts" | "**no impact on your broader Google account**" |

Line-by-line result: the document has 9 clauses and only §6 changes substantively; §1–§5 and §7–§9 are verbatim unchanged.

Two sentences of §5 are identical in both versions:

> "Google employees and contractors **may access, view, review and use** Interactions."
> "**Even when your Telemetry is toggled off**, Google still uses your data…"

§4 (the user is solely responsible for AI Agent behaviour), §7 (AGY Skills come with no warranty) and §9 (enterprise terms do not apply to the Marketplace) are likewise unchanged.

### 7.4 D5 result

Three verifiable facts, in decreasing strength:

1. **[Directly verifiable]** The forum produced 792 ban-appeal topics in November 2026 and the terms were not modified during that month (the 11-30 capture is still the old version).
2. **[Directly verifiable]** Within 24.5–46 hours of a user with roughly 13K followers posting publicly on X and a Google employee promising publicly to "talk to team and fix", §6 was rewritten in full; the new text covers the usages previously prohibited and adds an appeal path and a no-collateral clause.
3. **[Inference]** The rule change was triggered by public exposure rather than by sustained feedback in the channel Google designated. (Basis: temporal adjacency and content correspondence; motive is not observable.)

Statement 3 is an inference. Even if it does not hold, statements 1 and 2 stand independently: the designated channel received 792 requests of this kind within 30 days with no rule response, while on a non-designated channel a single high-reach post was followed by a rule change within two days.

Relation to the §3–§6 indicators: in November 2026 Google-title accounts made 198 forum posts (moderator-flagged accounts 23), including replies to ban appeals, and the median wait for a Google-title reply was 41.6 hours. On the D2 indicators, November's zero replies do not admit an "unaware of the forum" or a "response latency" explanation; 19.0% of all zero-reply topics fall in 2026-07 to 10, the period in which staff touched no new topic.

---

## 8 Processing-time contrast: 46 hours and 375 days

The two item types are compared on processing time.

**Table T11 | Processing time for two item types, same organisation, same period**

| Item | Object | Start | Finish | Duration |
|---|---|---|---|---|
| 1 | §6 of the terms rewritten in full (Google's own legal and reputational exposure) | 2026-11-29 07:08 (post) | ≤2026-12-01 05:05 | **≤46 hours** |
| 2 | Quota lockout (689 users, 744 topics) | 2025-11-20 (first topic) | 2026-11-30 (still present) | **375 days** |

Ratio: **≈196×** (375×24 ÷ 46 = 195.7).

On this timeline, Google completed problem identification, internal decision, legal text rewriting and publication within 46 hours, together with three substantive edits (permission list, appeal path, collateral scope).

The same organisation, in the same period, took about two orders of magnitude longer (9,000 hours versus 46 hours) for the other item. That contrast is incompatible with a "response capacity" explanation.

---

## 9 Conclusions

Graded by evidence strength.

### Grade A | Directly supported by the data and independently recomputable

1. 29 issue families survived **301–375 days** in this channel (median 335); remote development, Dev Container and language server crash recur over **367 / 359 / 349 days**.
2. No-reply rate **31.2%** (2,534 / 8,134), counted from the post rows.
3. Google-title participation **14.9%** (1,216 / 8,134); with moderator-flagged accounts the union is **20.8%** (1,693 / 8,134).
4. Staff-confirmed fixes **46 topics = 0.57%**; 92.4% of topics end with no conclusion.
5. Median first Google-title reply **41.6 hours** among the 1,216 topics that received one (p90 374.4; 20.8% over seven days), against **15.0 hours** for the first reply of any author in the same topics; Google-title reach **14.9%**. Latency and reach are independent indicators, and the latency figure is defined on that channel only.
6. Google-title posts in 2026-08 to 10 = **0**, while moderator-flagged accounts posted **9 / 119 / 117** times and reached **10 / 95 / 103** new topics; 1,342 topics covering 46 issue families were added. The category was not without responders.
7. The forum produced 792 ban-appeal topics in November 2026 and the terms were unchanged that month (the 11-30 capture is still the old version).
8. §6 of the terms was rewritten in full between 2026-11-30 07:40 and 2026-12-01 05:05; it is the only change in the document, and the usage the old text named as a breach is listed as permitted in the new text.
9. Self-reported appeal waits cover 100 topics / 96 users: **42 topics (42%) waiting ≥7 days, 19 (19%) ≥14 days, 5 (5%) ≥30 days, longest 244 days**; staff state that the only channel sends no receipt, cannot report status, and offers no escalation path (§4.1).

### Grade B | Requires one explicit assumption

10. Assuming that staff are able to fix issues they have confirmed, leaving 744 topics on one issue unfixed for 375 days constitutes a **processing failure** rather than a lack of information. (Basis: Google-title accounts posted 245 / 715 times in single months in 2026-02 / 03, so operational capacity exists.)

### Grade C | Inference, open to dispute, and not load-bearing

11. The clause rewrite was triggered by public exposure rather than by sustained feedback in the designated channel. (Basis: temporal adjacency and content correspondence; motive is not verifiable.)
12. The binding constraint is response allocation: whether an official reply arrives at all, not how quickly one could be produced. (Basis: 31.2% of topics receive no reply and 92.4% end without a conclusion, while the topics that do receive a Google-title reply wait 41.6 hours at the median (20.8% over seven days); 68.8% of topics receive some reply. The family of variants in Section 6 weakens the channel attribution: a third of replies cannot be traced to an identity tier from the forum data alone.)

### Summary statement

The dataset covers 375 days and 8,134 topics: 2,534 received no reply, 46 carry a staff-confirmed fix, and 92.4% end with no conclusion. In the same period, the §6 change, which involved Google's own risk, occurred inside a 46-hour window after one post. The contrast between the two groups of indicators is in response allocation: the wait for a Google-title reply (median 41.6 hours among the topics that received one, against 15.0 hours for the first reply of any author) and reach by identity tier (14.9% Google-title, 20.8% with moderator-flagged accounts) move independently, and the no-reply rate falls to 16.9% in a month when no Google-title account posted at all, which rules out a single-channel explanation for coverage.

---

## Appendix A | File inventory

| File | Content |
|---|---|
| `data/01_overview.csv` | conventions, all denominators |
| `data/02_issue_families.csv` | all 48 families (topics, mapped topics, span, unsolved rate, no-reply rate) |
| `data/03_longest_unsolved.csv` | full 22 families of T2 + evidence topic ID / title / date per family |
| `data/04_attack_points.csv` | full T3 data (feature, first/last date, span, zero-staff share) |
| `data/05_monthly_baseline.csv` | 13-month baseline: new topics / no reply / Google-title touch / moderator-flagged touch / solved |
| `data/06_staff_timeline.csv` | raw data behind T6 (Google-title and moderator-flagged posts by month) |
| `data/07_ban_appeals_2026-11.csv` | daily ban-appeal counts for November (30 days, peak 71) |
| `data/08_first_response.csv` | per-topic delay to the first Google-title reply and to the first reply of any author, 1,216 rows |
| `data/09_method_audit.csv` | 84 manually audited rows (T/F/B + reason) |
| `data/10_aug_oct_2026.csv` | monthly data for 2026-08 to 10 (T7) |
| `data/11_appeal_wait.csv` | self-reported wait distribution of T4b (all ≥72 h + 5 buckets + thresholds + median / max) |
| `data/12_appeal_evidence.csv` | 100 verbatim evidence sentences (topic id, date, hash, days, sentence) |
| `data/verify.py` | recheck script (85 checks: 85 PASS / 0 FAIL) |
| `data/replication/*.csv` | 8,179 topic rows, 34,309 post rows, the per-post tier and text flags, the per-topic label tables (8.2 MB) |
| `data/recompute.py` | rebuilds 419 published values from `data/replication/` and diffs them against the tables |
| `data/tos/2026-11-30_old.txt` | full old terms (Wayback 2026-11-30 07:40 UTC) |
| `data/tos/2026-12-01_new.txt` | full new terms (2026-12-01 05:05 UTC capture) |
| `data/tos/DIFF.md` | clause-by-clause diff and capture links |
| `data/README.md` | field dictionary and qualifiers |

## Appendix B | Reproduction

What this repository supports:

```bash
python3 data/verify.py     # 85 checks over the files in data/
python3 data/recompute.py  # rebuilds the tables from data/replication/
```

`recompute.py` rebuilds the counts behind `01`, `02`, `03`, `05`, `06`, `07`, `08` and `10` from `data/replication/` and compares them value by value with the published files: 419 values, all matching. `verify.py` then checks the internal constraints of `04`, `05`, `09`, `11`, `12` and the clause-by-clause `tos` diff, which depend on counts already in the tables.

The replication pack carries one row per topic and one row per post, with author pseudonyms in place of usernames and no post text. Family membership appears twice: `topic_issues.csv` holds the per-topic labels used for the `mapped_topics` and no-reply columns, and `topic_issue_regex.csv` holds the text-matching membership used for the appeal series in `07`. What remains declared is listed in Appendix C: the family counts taken at the pre-merge key set, and the extractions that read individual sentences.

## Appendix C | Data boundaries

| Item | Boundary |
|---|---|
| **Recomputation boundary** | `data/recompute.py` rebuilds every table from `data/replication/`, so the denominators (8,179 / 34,309 / 8,134), the response and closure counts (2,534 / 1,216 / 485 / 1,693 / 46 / 7,513), the monthly series (`05`, `06`, `10`), the daily appeal series (`07`) and every per-topic delay in `08` are recomputable. Two layers stay declared: (a) the text-matching family counts `topic_count` and `unique_authors` (sum 9,252) and the union 5,272 (64.8%) in `01`/`02`/`03`, because one family (`gemini4_locked_family` = `gemini4_unavailable` ∪ `argon_missing`) is counted at its pre-merge key set, while `topic_issue_regex.csv` in the pack holds the post-merge membership (8,525 / 5,132); (b) `04`'s topic counts, `09`'s manual audit and the sentence-level extractions in `11`/`12`, which read post text that is not published. |
| **Identity tiers are not a staff roster** | `post_tier` assigns the google tier only to accounts whose `user_title` contains `Google`, and the moderator tier to accounts carrying the staff, admin or moderator flag. Accounts that answer in an official capacity while carrying neither (`Rebbanpalli_Naveen`, 1,370 posts, no staff flag, trust-level title `Regular`) fall outside both tiers and are counted as ordinary users. Every identity-based figure here (Google-title reach 14.9%, moderator-flagged 6.0%, union 20.8%, Google-title posts 0 in 2026-08 to 10) is therefore a **lower bound on official activity**, and the split between "no response" and "response without a Google title" cannot be made from the forum data alone. |
| **Appeal waits (`11` / `12`)** | Scope: the `tos_ban_appeal` family in `02` ∩ `in_scope`, with staff / moderator accounts removed (including template accounts not flagged `official`). Waits are **text-extracted** (in-sentence duration or submission date projected onto the posting date, ≥3 days) and may differ from the true submission time; **this is a self-selected sample, not a probability sample**, and cannot be extrapolated to "X% of appellants wait N days". The table does not measure appeal outcomes (the forum has no outcome field) and does not use forum reply counts as an indicator. |
| **Family-level precision** | Only 10 families have a family-level audit (n=5 each, 95% CI 5%–85%); the other 38 have no family-level estimate. The exclusion rule is applied uniformly at point estimate < 0.65 (5 families) and does not establish that those 5 families truly are low-precision. |
| **Non-recomputable items in `11` / `12`** | The bucket counts (58 / 23 / 14 / 3 / 2) and the 100 evidence sentences are collector-side rule extractions; `11`'s totals reconcile against `12`'s row count, but the extraction itself needs the raw per-post data. |
| Data cutoff | 2026-11-30 (UTC). The 12-01 clause change is an incremental observation and does not alter any statistic before 11-30. |
| Not covered | Total number of banned accounts, the distribution of ban reasons, and **appeal outcomes** are unavailable, so the 792 appeal topics establish demand volume only, not that "appeals are ineffective". |
| Single source | All post data comes from one forum category; there is no official API cross-validation. |
| Identity | "Staff" relies on the Google-employee title field of the posting account; misclassification of either kind is estimated below 5%. |
| Untranslated source text | One captured artefact is reproduced verbatim and therefore retains non-Latin characters: the language-menu lines in `data/tos/*.txt`, which are part of the captured page. All aggregate tables, scripts and documents are in English; one forum topic title in `12_appeal_evidence.csv` is translated, while the evidentiary sentences in that file are verbatim English forum text. |

---

*Every table is recomputable from `data/replication/` (`python3 data/recompute.py`, 419 values) and checked by `python3 data/verify.py` (85 items); the declared values are listed in Appendix C.*
