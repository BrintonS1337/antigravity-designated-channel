# Data documentation

All CSVs are UTF-8 without BOM and carry a header row. Row counts match the tables in REPORT.md and can be recomputed directly.

---

## 01_overview.csv

Conventions overview. Every denominator in the report is defined here.

| Field | Meaning |
|---|---|
| `metric` | indicator name (see the key list below) |
| `value` | value (or an interval as a string) |
| `value_pct` | percentage for that indicator; empty when meaningless; on the rows that carry a note, that note sits in this column |
| `note` | convention note |

`metric` keys: `topics_crawled`, `posts_crawled`, `of_which_replies`, `topics_excluded`, `analysis_denominator`, `issue_family_count`, `topics_in_any_family`, `zero_reply_topics`, `staff_touched_topics`, `mod_touched_topics`, `staff_or_mod_touched_topics`, `officially_solved_topics`, `unresolved_or_closed_topics`, the five `final_state:*` rows, and `crawl_period`.

There are three kinds of row: ① collector-side denominators (crawled, excluded, analysis denominator); ② core indicators (no reply, Google-title and moderator-flagged participation, solved, no conclusion); ③ `final_state:*`, the five final states of REPORT table T5, which sum to 8,134.

> `posts_crawled` = 34,309 is the collector-side sum of per-topic post counts; the forum's live `post_count` was 33,709 posts / 8,314 topics at 2026-12-01 12:40 UTC, a difference of about 600 posts, mostly posts deleted or hidden after collection. The two conventions are not directly comparable.

## 02_issue_families.csv

The complete table of 48 issue families. **This is the core data of the report.**

| Field | Meaning |
|---|---|
| `issue_key` | unique family key |
| `category` | first-level class (ACCESS / AUTH / ENTITLEMENT / QUOTA / CLIENT / FEATURE_AVAIL / CLI / BILLING / PRIVACY_SEC / REQUEST / SOLUTION / NOISE) |
| `label` | English family label |
| `topic_count` | topics (per-family counts sum to more than the union because one topic may belong to several families) |
| `unique_authors` | distinct authors |
| `mapped_topics` | topics still carrying a per-topic family mapping in the current data layer; **this is the denominator of the two no-reply columns**, and it is smaller than `topic_count` because a later refinement pass narrowed the per-topic map |
| `first_seen` / `last_seen` | first / last occurrence (UTC date) |
| `span_days` | span in days = `last_seen` − `first_seen` |
| `months_count` | number of calendar months in which the family appears |
| `no_reply_topics` / `no_reply_pct` | topics with no visible reply post / share of `mapped_topics`, % |
| `google_reply_pct` | share of topics with a Google employee reply, % |
| `workaround_pct` | share of topics whose replies contain a community workaround, % (**tightened; auxiliary only, must not be cited as a "community self-rescue rate"**) |
| `resolution_pct` | share of topics whose replies contain a "solved" statement, % |
| `status` | `ongoing` (new topics in the last 30 days) / `stale` |
| `member_breakdown` | sub-family topic counts for the merged family |
| `audit_n` / `audit_hits` | family-audit sample size / hits (only 10 families are audited, 5 each; empty otherwise) |
| `audit_precision` | family-level point estimate `audit_hits / audit_n` (empty = not audited) |
| `arg_eligible` | `Y` usable in argument / `N` excluded. Exclusion rule: **any family with a family-level audit point estimate below 0.65 is excluded**, 5 families in total |
| `exclusion_note` | exclusion reason (for per-family verification) |

> Note: with n=5 the 95% confidence interval spans 5%–85%, so `audit_precision` **is not a precision finding**, only a uniformly applied conservative threshold. The 38 unaudited families are kept under "no evidence, no exclusion".

## 03_longest_unsolved.csv

The evidence subset behind table T2: **22 families** (`span ≥ 300` days, `arg_eligible = Y`, evidence topic assigned), sorted by `span` in descending order, spanning 301–375 days with a median of 353 days.

> This is a **non-exhaustive subset**. The exhaustive count is computed in `02`: 33 families have a span ≥ 300 days; after removing 4 low-precision families, **29 families span 301–375 days with a median of 335 days** (`data/verify.py` recomputes this). Another 7 families (`agent_unresponsive`, `error_3501`, `http_500`, `loadcodeassist_ineligible`, `oauth_callback_fail`, `opus_missing`, `subscription_not_recognized`) have no independently assigned evidence topic and count only toward the 29-family statistic.

| Field | Meaning |
|---|---|
| `issue` / `name` | family key / English name |
| `topics` / `authors` | topics / distinct authors |
| `mapped_topics` | topics with a current per-topic family mapping (denominator of `no_reply_pct`) |
| `first` / `last` | first / last occurrence |
| `span` | span in days |
| `months` | calendar months spanned |
| `unsolved` / `solved` | topics without a staff-confirmed fix / topics with a staff-confirmed fix |
| `unsolved_pct` | unsolved share, % |
| `no_reply_topics` / `no_reply_pct` | topics with no visible reply post / share of `mapped_topics`, % |
| `g_pct` | staff participation, % |
| `active30` | new topics in this family in the last 30 days |
| `evidence_tid` | evidence topic_id. Selection constraints: not marked `official_solved`, **no reply from a google-tier account** (one whose `user_title` contains `Google`), title matches the family regex, and the topic belongs to this family only; no reuse across the 22 families. Four rows (`133115`, `145562`, `130121`, `128668`) do carry a moderator-flagged reply from a staff account without a Google title, which the `evidence_g_posts` column does not count; this is disclosed, not filtered |
| `evidence_title` / `evidence_date` | evidence topic title / date (any client version fragment in a title is elided as `...`; the original is one click away) |
| `evidence_g_posts` | staff posts inside that evidence topic (all 0, for verification) |
| `evidence_fams` | number of families the evidence topic belongs to (0 or 1; smaller is a poorer representative) |

Topic link format: `https://discuss.ai.google.dev/t/{evidence_tid}`

## 04_attack_points.csv

Recurrence span of the same technical failure. **Independent of the family classification:** features are exact strings taken from post text.

| Field | Meaning |
|---|---|
| `point` | failure name (remote development / Dev Container / language server crash code 2 / abnormal quota drain / agent execution interruption / quota charged on failed request / login deadlock) |
| `note` | how that failure is identified |
| `topics` | matching topics (repeated occurrences inside one topic count once) |
| `authors` | distinct authors mentioning the feature (a topic can be mentioned by several people, so this may exceed `topics`) |
| `first` / `last` | earliest / latest mention of the feature in the corpus |
| `span_days` | recurrence span in days |
| `zero_official` / `zero_official_pct` | matching topics with no reply from a google-tier account (`user_title` contains `Google`), count and share; moderator-flagged replies are not counted, so this is a lower bound on staff absence |
| `first_topic` / `last_topic` | topic_id of the earliest / latest mention (documentation locator only; the report cites stronger evidence topics) |

> **Independent of `02`**: these rows are matched on exact source strings, not on the regex family rules. So even when a family of the same name in `02` (e.g. `quota_drains_fast`) is excluded for precision, the T3 row "Abnormal quota drain" is unaffected.
>
> **Span convention**: measured on a **first-mention** basis (including the 2025-11-27 feature-request topic 110492); counting only failure reports (remote development 110864 / 2025-12-02, Dev Container 110754 / 2025-12-01), the top three are **362 / 355 / 349 days**.

## 05_monthly_baseline.csv

The 13-month baseline.

| Field | Meaning |
|---|---|
| `month` | month (YYYY-MM) |
| `topics` | new topics that month |
| `zero_reply` | of which no visible reply post exists (computed from the post rows) |
| `zero_reply_pct` | no-reply rate, % |
| `google_touched` | new topics that month with a reply from an account whose `user_title` contains `Google` |
| `google_pct` | Google-title participation, % |
| `mod_touched` | new topics that month with a reply from a staff / admin / moderator flagged account |
| `mod_pct` | moderator-flagged participation, % |
| `fix_official_solved` | new topics marked solved by staff |
| `fix_workaround_only` | new topics with only a community workaround |

> `zero_reply` and `google_touched` are disjoint by construction: a topic with no visible reply post cannot carry a reply of any tier, and the series is counted from the post rows. The 13-month totals reconcile to 8,134 / 2,534 / 1,216 / 485 / 46.

## 06_staff_timeline.csv

Monthly Google employee activity.

| Field | Meaning |
|---|---|
| `month` | YYYY-MM |
| `google_posts` | posts by accounts whose `user_title` contains `Google` |
| `distinct_staff` | distinct such accounts posting that month |
| `resolution_posts` | "solved"-type replies by those accounts that month |
| `mod_posts` | posts by staff / admin / moderator flagged accounts (includes one account that also answers in an official capacity) |
| `distinct_mod` | distinct moderator-flagged accounts posting that month |

> All 13 months are present. `google_posts` is 0 for 2026-08/09/10 while `mod_posts` is 9 / 119 / 117; the identity rule, not the posting activity, produces the zero. One high-volume responder in that window carries no staff flag at all and appears in neither tier, so both columns undercount official activity.

## 07_ban_appeals_2026-11.csv

Daily ban-appeal counts for November 2026.

| Field | Meaning |
|---|---|
| `date` | YYYY-MM-DD |
| `appeal_topics` | ban-appeal topics created that day |

792 topics over 30 days, peak 71 (2026-11-17).

## 08_first_response.csv

Per-topic response delay for the 1,216 in-scope topics that hold a reply from a google-tier account.

| Field | Meaning |
|---|---|
| `topic_id` | forum topic ID |
| `created` | topic creation time (UTC) |
| `delay_hours` | first google-tier reply minus topic creation time, in hours |
| `first_reply_hours` | first reply of any author minus topic creation time, in hours (same topic) |
| `staff_topic_suspect` | `1` = `delay_hours` below 1.2 minutes, i.e. the replying account opened the topic (1 row) |

Statistics for `delay_hours`: median **41.6 h** / mean 139.1 h / p90 374.4 h (linear interpolation) / >7 days **20.8%** / >30 days 4.8%. For `first_reply_hours` on the same rows: median **15.0 h** / mean 68.7 h / p90 164.9 h / >7 days 9.8%.

Robustness: removing the single `staff_topic_suspect=1` row leaves the median at 41.7 h and coverage unchanged at 14.9%.

## 09_method_audit.csv

Method self-audit: 84 manually judged rows from a stratified sample.

| Field | Meaning |
|---|---|
| `idx` | sample index |
| `group` | sampling group: `family:<family key>` / `B:NOISE` / `C:workaround` / `D:resolution` |
| `topic_id` / `title` | the topic (any client version fragment in a title is elided as `...`; the original is one click away) |
| `verdict` | `T` hit / `F` miss / `B` borderline |
| `counted_as` | denominator assignment for that row: `correct` / `wrong` / `borderline` |
| `note` | reason (only typical misjudgements are recorded) |

`counted_as` totals: correct 51 / wrong 24 / borderline 9. Two conventions side by side:

| Convention | Calculation | Result |
|---|---|---|
| Borderline counted as **failure** | 51 / 84 | **60.7%** |
| Borderline **excluded** | 51 / 75 | 68.0% |

By group: family group A (10 families × 5) 35/50 = 70.0%; group C (workaround) 5/12 = 41.7%; group D (resolution) 10/10 = 100%; of the 12 `B:NOISE` rows, **11 do belong to a family and only 1 is genuinely noise**. This is the direct evidence that the residual 35.2% is a recall gap, not noise. `T` in the `B:NOISE` group means "genuinely noise", the opposite polarity to groups A/C/D, so always read the `counted_as` column.

## 10_aug_oct_2026.csv

Monthly data for 2026-08 to 10, the window in which no Google-title account posted.

| Field | Meaning |
|---|---|
| `month` | YYYY-MM |
| `new_topics` | new topics that month |
| `google_posts` | posts by accounts whose `user_title` contains `Google` (0 for all three months) |
| `mod_posts` | posts by staff / admin / moderator flagged accounts (9 / 119 / 117) |
| `zero_reply` | topics with no visible reply post that month |
| `zero_reply_pct` | no-reply rate, % |
| `issue_families` | issue families present that month (39 / 41 / 44). The three-month **union of 46 families** can be recomputed from the `first_seen` / `last_seen` intervals in `02` covering August to October |

## 11_appeal_wait.csv

Distribution of self-reported appeal waits (table T4b). **Not a reply-rate indicator:** staff state that appeals are handled only via the form and cannot be queried on the forum (REPORT §4.1).

| Field | Meaning |
|---|---|
| `scope` | `self_report` (all self-reports) / `bucket` / `summary` / `stat` |
| `bucket` | `>=72h` / `3-6` / `7-13` / `14-29` / `30-89` / `90+` / `>=7d` / `>=14d` / `>=30d` / `median_days` / `max_days` |
| `posts` | self-reporting topics (or the median / maximum in days) |
| `users` | distinct users (each user is bucketed by their longest self-reported wait, so bucket user counts sum to the total) |
| `share_posts_pct` | share of all self-reporting topics, % |

Extraction conventions:

- Scope: the `tos_ban_appeal` family in `02` ∩ `in_scope`, with staff / moderator accounts removed (including template accounts not flagged `official`);
- Sentence condition: contains both an appeal action word (submit/sent/filed/appeal/form/ticket/case id) and a wait cue (no response / still / nothing / heard / yet / pending…);
- Duration: an in-sentence duration phrase (hours converted to days) or a submission date (projected onto the **posting date**);
- Excluded: `within 72 hours`, `48 to 72`, and sentences misread as ban / quota / trial durations;
- Threshold: ≥3 days (72 hours).

Known limits: waits are text-extracted and may be over- or underestimated; **this is a self-selected sample (users who write English and choose to post), not a probability sample**, and cannot be extrapolated to "X% of appellants wait N days". A random sample of 20 was checked manually: 19 hold (1 was a follow-up email rather than a first appeal); after fixing year parsing and re-sampling 20, all 20 hold.

## 12_appeal_evidence.csv

The per-post evidence behind `11` (100 rows, reconciling with `posts=100` in `11`).

| Field | Meaning |
|---|---|
| `topic_id` / `post_no` / `post_date` | topic, post number, posting date (UTC) |
| `author_hash` | de-duplication token for the poster (first 10 hex digits of a sha1; no usernames stored) |
| `wait_days` | self-reported wait in days (≥3) |
| `title` / `evidence` | topic title and the verbatim evidence sentence (truncated at 320 characters) |

> Cite the distribution in `11` and the sentences in `12`, and keep the "self-reported, not a probability sample" qualifier; do not describe it as an appeal reply rate. One topic title is translated into English from the original Chinese-language post; the `evidence` sentences are verbatim English forum text.

## tos/

| File | Content |
|---|---|
| `2026-11-30_old.txt` | plain text of the old terms (from [Wayback capture 20261130074056](https://web.archive.org/web/20261130074056/https://antigravity.google/terms/), fetched 2026-11-30 07:40 UTC) |
| `2026-12-01_new.txt` | plain text of the new terms (from [Wayback capture 20261201050552](https://web.archive.org/web/20261201050552/https://antigravity.google/terms), cross-checked against the live page, effective by 2026-12-01 05:05 UTC) |
| `DIFF.md` | clause-by-clause diff and structural comparison |

> Both captures are reproduced verbatim, including the page's own language-menu lines, which retain non-Latin script. They are part of the captured document and are not translated.

## evidence/

| File | Content |
|---|---|
| `2026-11-29_itsnoahd_thread.png` | single screenshot of the X thread, with the account address in the notice pixelated: the account-disabled notice inside the user's post, the post's reach as displayed (5.7M views / 9.8K likes / 1.4K reposts / 622 replies), the Google staff reply "will talk to team and fix" (242.1K views / 2.4K likes), and both profile cards (13K followers; staff bio) |

Original post: <https://x.com/itsnoahd/status/2126815531189596363>

Reach figures are as displayed in the screenshot at capture time and change on the live page; the document's argument uses the publication time and the reply, not the reach counts.

---

# Qualifiers (read before citing)

| Item | Statement |
|---|---|
| **Denominator** | 8,134 topics. Raw 8,179, minus 2 announcement/category topics and 43 MCP ads. |
| **Family coverage** | 48 families cover 5,272 topics = 64.8% (union over all topics, **a descriptive indicator**). Five families are excluded from argument (next row), so the coverage used in argument is **≤ 64.8%**. The remaining 35.2% is a **recall gap, not noise**: 11 of 12 residual samples do belong to a family (the `B:NOISE` group in `09`). |
| **Family identification** | regex rules. **Not** an LLM classifier, **not** vector clustering (vector FPR 0.25–0.48; used only to surface candidates). |
| **Precision** | 84 manual audit rows: correct 51 / wrong 24 / borderline 9 → **60.7%** (51/84, borderline counted as failure); 68.0% (51/75) with borderline excluded. Family samples are only 5 rows (95% CI 5%–85%), so **no per-family precision claim is made**; the exclusion rule is uniformly "point estimate < 0.65 is excluded", 5 families (`app_crash` 313, `code_quality_regression` 46, `gemini4_locked_family` 759, `quota_drains_fast` 141, `non_gemini_unusable` 62) **are not used in any argument**. This is a conservative treatment, not a precision finding. |
| **Merged family** | `gemini4_locked_family` = `gemini4_unavailable` ∪ `argon_missing` (Jaccard 0.72, nested by construction); sub-family split retained in `member_breakdown`. |
| **`workaround_pct`** | tightened (1,745 → 257 topics); **must not be cited as a "community self-rescue share"**. |
| **Zero-reply convention** | subject to a near-30-day window bias; the report uses either the full-period or the ≥120-day fair convention throughout. |
| **Sample nature** | the forum is a negative sample. **Not usable to infer overall satisfaction or the share of affected users.** |
| **"Unfixed" test** | defined as "no visible conclusion", with three conditions used to rule out "fixed but unmarked": continuous new reports throughout (first-to-last span 375 days, new topics in the last 30 days) + the largest gap in `quota_lockout` is only 15 days + a no-reply share of 32.0% in that family. |
| **Identity** | "Google-title" derives from the posting account's `user_title` field; "moderator-flagged" from the staff / admin / moderator flag. Neither is a staff roster: an account that answers in an official capacity without either marker (`Rebbanpalli_Naveen`, 1,370 posts, no staff flag) is counted as an ordinary user, so every identity-based share is a lower bound. The split between "no response" and "response without a Google title" cannot be made from the forum data. |
| **Time** | all UTC. The 46-hour window uses the 07:08 shown in the screenshot as UTC; a viewer timezone offset shifts the window in the same direction (while the Wayback bounds 11-30 07:40 → 12-01 05:05 = **21.4 hours** are independent of the screenshot time), so the direction is unchanged. |
| **Terms change** | the change window is inferred from Wayback captures (old at 11-30 07:40 → new at 12-01 05:05); **Google published no announcement**. Motive is not claimed. |
| **Reply counting** | A topic counts as answered when it holds a visible post with `post_number > 1`; every reply-based share is a count of that condition over the post table. The topic-level `reply_count` field is not used, because it does not correspond to the posted replies. |
| **Appeal outcomes** | the repository holds no appeal-outcome data. The 792 topics establish **demand volume** only, and **cannot** be read as "appeals are ineffective". `11`/`12` measure whether a reply exists, not whether an appeal was granted. |
| **Family-level precision** | only 10 families are audited (5 each); the other 38 have no family-level estimate. See `audit_*` / `arg_eligible` in `02`. |

---

# Recomputation boundary

`python3 data/recompute.py` rebuilds the tables from `data/replication/` and diffs them value by value against the published files: **419 values, all matching**. `python3 data/verify.py` adds **85 internal checks** across the files in this directory (cross-file sums, recomputed percentages, set constraints, the line-by-line ToS diff).

## `data/replication/`

One row per topic and one row per post, with author pseudonyms and no post text.

| File | Rows | Content |
|---|---|---|
| `topics.csv` | 8,179 | topic id, category, created / last-posted / bumped times, `posts_count`, `reply_count`, views, likes, accepted answer, closed, archived, pinned, visible, author pseudonym, tags |
| `posts.csv` | 34,309 | post id, topic id, post number, created / updated times, author pseudonym, staff / admin / moderator / official / bot flags, trust level, user title, hidden, post type, deleted time, first-post flag, reply target, reads, likes, accepted answer |
| `post_flags.csv` | 34,309 | tier (`google` / `mod` / `bot` / `user`), text-derived flags (`is_workaround`, `is_resolution`, `is_boilerplate`, `is_thanks`), text length, duplicate ratio |
| `topic_issues.csv` | 7,670 | per-topic family membership used for `mapped_topics` (`issue_key`, `in_title`, `evidence`) |
| `topic_issue_regex.csv` | 13,454 | text-matching membership, the layer behind the appeal series in `07` |
| `topic_scope.csv` | 8,179 | analysis denominator: `in_scope`, `reason` |
| `topic_fixstatus.csv` | 8,179 | `fix_status` per topic (official / community / workaround / closed / unresolved) |
| `topic_entities.csv` | 8,179 | extracted versions, OS, surfaces, error codes, models, plans, normalised length, appeal-template flag |

`author_hash` is a stable pseudonym (salted SHA-256 prefix). The same account carries the same hash across `topics.csv`, `posts.csv` and `post_flags.csv`, so distinct-author counts are recomputable, but the mapping back to a username is not in this repository. Post text, and therefore everything sentence-level, is not published.

## Recomputed from the pack

`recompute.py` covers: the layer counts in `01` (8,179 / 34,309 / 26,130 / 45 / 8,134); response coverage (2,534 / 1,216 / 485 / 1,693 with their shares); closure (46 / 318 / 257 / 49 / 7,464 / 7,513); the monthly series in `05` and `06` (every column, every month); the daily appeal series in `07` (792 topics, 30 rows, per-day counts); every per-topic delay and the summary statistics in `08`; all columns of `10`; and the `mapped_topics` / `no_reply_topics` / `no_reply_pct` columns of `02` and `03`.

## Declared values

| Value | Why it is not derived from the pack |
|---|---|
| `topic_count` and `unique_authors` in `02` (sum 9,252), the union 5,272 (64.8%) in `01`, and `topics` / `unsolved` / `unsolved_pct` in `03` | text-matching counts taken at the 48-key family set, one key of which (`gemini4_locked_family`) is a merged family (`gemini4_unavailable` ∪ `argon_missing`). `topic_issue_regex.csv` carries the post-merge membership, so its totals (8,525 / 5,132) are smaller by the topics that only carried the retired key |
| Topic counts and spans in `04` | string matches inside post text |
| The 84 audited rows in `09` and their precision figures | manual coding of sampled topics |
| Bucket counts in `11` (58 / 23 / 14 / 3 / 2) and the 100 sentences in `12` | sentence-level extraction from post text |
| Appeal outcomes | the forum has no outcome field and no follow-up was done; `11`/`12` measure whether a reply exists, not whether an appeal was granted |
