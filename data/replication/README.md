# Replication pack

Per-topic and per-post records behind every table in `data/`, at the level of detail needed to recompute them. Post text is not included.

```bash
cd ../..                      # repository root
python3 data/recompute.py     # rebuilds 419 published values and diffs them
python3 data/recompute.py -v  # same, printing every compared value
```

Expected output:

```
recomputed 419 values from data/replication/ (8179 topics, 34309 posts)
PASS 419 / FAIL 0
```

## Files

| File | Rows | Content |
|---|---|---|
| `topics.csv` | 8,179 | one row per topic: created / last-posted / bumped times, `posts_count`, `reply_count`, views, likes, accepted answer, closed, archived, pinned, visible, author pseudonym, tags |
| `posts.csv` | 34,309 | one row per post: post number, timestamps, author pseudonym, staff / admin / moderator / official / bot flags, trust level, user title, hidden, post type, deleted time, first-post flag, reply target, reads, likes, accepted answer |
| `post_flags.csv` | 34,309 | `tier` (`google` / `mod` / `bot` / `user`) assigned from the posting account, the text-derived flags (`is_workaround`, `is_resolution`, `is_boilerplate`, `is_thanks`), text length, duplicate ratio |
| `topic_issues.csv` | 7,670 | per-topic family membership (`issue_key`, `in_title`, `evidence`), the layer behind `mapped_topics` in `02` and `03` |
| `topic_issue_regex.csv` | 13,454 | text-matching family membership, the layer behind the daily appeal series in `07` |
| `topic_scope.csv` | 8,179 | `in_scope` and `reason`, which define the 8,134-topic denominator |
| `topic_fixstatus.csv` | 8,179 | `fix_status` per topic: official / community / workaround / closed / unresolved |
| `topic_entities.csv` | 8,179 | extracted versions, OS, surfaces, error codes, models, plans, normalised length, appeal-template flag |

## Conventions

- `author_hash` is a stable pseudonym (salted SHA-256 prefix). One account carries one hash across the three post-level files, so distinct-author counts reproduce, but the mapping back to a username is not here.
- `tier` follows the same rule as `post_tier` in the collection pipeline: `bot` first, then an account whose `user_title` contains `Google`, then the staff / admin / moderator flag, otherwise `user`. It is an identity marker, not a staff roster (REPORT.md Appendix C).
- Timestamps are UTC, ISO 8601, as returned by the forum.
- Hidden posts are kept in `posts.csv` with `hidden=1`; the reply-based counts in the report exclude them.
- Zero-reply means: no visible post with `post_number > 1` in a topic inside the analysis denominator.
- `topic_count` and `unique_authors` in `02`, and the family union in `01`, are not derived from this pack; see "Declared values" in `../README.md#recomputation-boundary`.
