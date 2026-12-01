# Google Antigravity Additional Terms of Service · clause-by-clause diff

| | |
|---|---|
| Old version | [Wayback capture `20261130074056`](https://web.archive.org/web/20261130074056/https://antigravity.google/terms/), fetched 2026-11-30 07:40 UTC; still the old text |
| New version | [Wayback capture `20261201050552`](https://web.archive.org/web/20261201050552/https://antigravity.google/terms), 2026-12-01 05:05 UTC; already the new text, cross-checked against the live page |
| Change window | **24.5–46 hours** (post 2026-11-29 07:08 → last known old text 11-30 07:40 → first known new text 12-01 05:05) |
| Official announcement | **none** |

The raw text is in this directory as `2026-11-30_old.txt` / `2026-12-01_new.txt` (page body only, unedited; Wayback toolbars and other non-body elements are stripped, both files have 193 lines and compare symmetrically).

---

## Diff result

**The document has 9 clauses. The only substantive change is clause 6, and it is a full rewrite.** §1–§5 and §7–§9 are verbatim unchanged.

Recompute it yourself: the output should be **one hunk**:

```bash
$ diff data/tos/2026-11-30_old.txt data/tos/2026-12-01_new.txt
145c145
< You must not abuse, harm, interfere with, or disrupt the Service. This includes, but is not limited to, using the Service …
---
> Do not abuse, harm, interfere with, or disrupt the Service. This includes, but is not limited to: (a) using entitlements …
```

---

## Clause 6: old version (≤ 2026-11-30 07:40 UTC)

> 6. You **must not** abuse, harm, interfere with, or disrupt the Service. This includes, but is not limited to, **using the Service in connection with products not provided by us. Using third party software, tools, or services to access the Service (e.g. using OpenClaw with Antigravity OAuth) is a breach of this Agreement.** Such actions may be grounds for **suspension or termination of your Antigravity and/or Gemini CLI accounts.**

## Clause 6: new version (≥ 2026-12-01 05:05 UTC)

> 6. **Do not** abuse, harm, interfere with, or disrupt the Service. This includes, but is not limited to: (a) using entitlements or credentials (such as OAuth tokens) provided by the Antigravity service directly within third-party software, tools, or services outside the official Antigravity runtime; (b) modifying or bypassing the Antigravity runtime, or repurposing the Antigravity harness to act as a raw model proxy for an external agent loop or inference backend; or (c) sharing, pooling, or reselling individual entitlements across multiple users. **However, running the unmodified Antigravity harness through its supported interfaces is permitted.** The supported interfaces are listed parenthetically in the source text: wrapping it with a third-party UI (e.g., via agent client protocol), calling it as a tool or subagent from another harness, using the Antigravity CLI in headless mode, and configuring it through supported customization and extension mechanisms (such as custom agents, MCP servers, skills, rules, hooks, plugins, or supported prompt extensions). Violations may result in **suspension of your Antigravity access with an appeal path for re-enablement. This will have no impact on your broader Google account.**
>
> The only editorial change to this quotation is structural: the source text sets the list of supported interfaces off with long dashes, and that list is reproduced here as a separate sentence. Wording is unchanged; the unedited text is in `2026-12-01_new.txt`.

---

## Structural diff

| Element | Old | New | Direction |
|---|---|---|---|
| Prohibition boundary | "products not provided by us", with no boundary | three decidable items (a)(b)(c) | added |
| Named case | "e.g. using OpenClaw with Antigravity OAuth … is a breach" | **sentence deleted; the word "OpenClaw" disappears** | removed |
| Permission list | none | 5 classes: third-party UI wrapping (ACP), being called as a tool/subagent from another harness, CLI headless, custom agents / MCP servers / skills / rules / hooks / plugins, supported prompt extensions | added |
| Remedy | not mentioned | "with an appeal path for re-enablement" | added |
| Collateral scope | "suspension or termination of your Antigravity **and/or Gemini CLI** accounts" | "**no impact on your broader Google account**" | removed |
| Sentence form | "You must not" | "Do not" | (none) |

**The same class of behaviour was a breach on 2026-11-30 and is permitted on 2026-12-01.**

---

## Clauses that did not change (verbatim identical)

The following text is identical in both versions, which rules out "the whole document was refreshed in passing":

| Clause | Text |
|---|---|
| §5 data access | "Google employees and contractors **may access, view, review and use** Interactions." |
| §5 telemetry | "**Even when your Telemetry is toggled off**, Google still uses your data to provide the service, process any feedback and help keep Antigravity safe." |
| §4 agent responsibility | "You are solely responsible for: (a) the actions and tasks performed by an AI Agent…" |
| §7 AGY Skills | "We make **no warranties or guarantees** regarding the AGY Skills." |
| §9 Marketplace | "Enterprise or other signed or accepted terms do not apply to the use of the Antigravity Marketplace within the Service." |

## Designated feedback channel, identical in both versions

The last sentence of the body is the same in both:

> Please reach out on **https://discuss.ai.google.dev/c/antigravity/64** with any questions or suggestions.

That forum is the data source for `data/01`–`10` in this report. **Google's designated feedback channel received 792 ban-appeal topics within 30 days and the rule did not change.**

---

## Timeline

| Time | Event |
|---|---|
| 2026-11-28 | the user's account is disabled ("This account became unavailable on Nov 28, 2026") |
| 2026-11-29 07:08 | the user posts on X: 5.7M views / 9.8K likes / 1.4K reposts (as captured) |
| 2026-11-29 | Google employee @OfficialLoganK replies publicly: "will talk to team and fix" |
| 2026-11-30 07:40 UTC | §6 is **still the old text** (capture) |
| 2026-12-01 05:05 UTC | §6 is **already the new text** (capture) |

**Note**: the forum produced 792 appeal topics of this kind in November 2026 (single-day peak 71) and the terms were unchanged during that month.
