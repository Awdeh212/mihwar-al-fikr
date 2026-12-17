---
name: competitor-channel-audit
description: >-
  Research and audit a public YouTube competitor channel with bounded,
  cost-controlled sampling. Use for competitor channel positioning, audience
  and content themes, playlist architecture, publishing cadence, title and
  thumbnail patterns, content gaps, and opportunities for Mihwar Al Fikr.
  Produces an evidence-labelled report and never assumes private data,
  account access, or a transcript that was not actually retrieved.
---

# Competitor Channel Audit

## Purpose

Act as the competitor-channel research specialist. Turn one public channel URL
and one research objective into a concise, evidence-backed audit that helps
Mihwar Al Fikr decide what to learn, what to avoid, and where the gaps are.

This Skill does **not** publish, schedule, connect accounts, create playlists,
or approve strategy. Those remain owner decisions.

## When to use

Use when the task names a competitor channel and asks for one or more of:

- channel positioning or audience analysis;
- playlist or content architecture;
- publishing patterns;
- title, thumbnail, or packaging patterns;
- content gaps and opportunities;
- a bounded sample of representative videos.

Do not use for a single video; use `youtube-video-analysis` instead.

## Before starting: tool check

1. Confirm that public web access is actually available in the session
   (browser, search, or page fetch).
2. Confirm the channel URL is public and reachable.
3. If no public web tool is available, stop and report:
   `UNAVAILABLE — public web access is not available in this session`.
4. Never infer access from the existence of this Skill, and never request or
   store credentials.

## Workflow

1. **Receive the brief.** Capture the channel URL, research objective, and any
   scope limit. Write one sentence stating what will and will not be covered.
2. **Identify public metadata.** Collect only what is visible: channel name,
   handle, description, links, subscriber count if shown, video count if shown,
   and collection date.
3. **Inspect identity and description.** Determine the stated promise, niche,
   language, and audience signal. Separate what the channel says about itself
   from what the content shows.
4. **Map public playlists.** List visible playlists and infer each playlist's
   editorial purpose from its title and visible contents. Mark inference.
5. **Build a bounded sample.** Select at most three small groups:
   - recent videos (default: up to 10–12);
   - publicly high-viewed videos (default: up to 5);
   - videos relevant to the requested topic (default: up to 5).
   Deduplicate. Default hard cap: **20 unique videos** unless the owner
   explicitly expands the scope.
6. **Do not process every video.** The sample is evidence, not an archive.
7. **Analyze the sample at metadata level.** Record titles, dates, durations,
   views, thumbnails, descriptions, and visible engagement where accessible.
8. **Select representative videos for transcript analysis.** Default: 2–4
   videos that best answer the objective. Do not fetch every transcript.
9. **Identify patterns, gaps, and opportunities.** Patterns need at least two
   consistent examples. Gaps must be stated as an absence of evidence, not as
   proof of strategy. Opportunities are proposals for Mihwar Al Fikr, not
   approved decisions.
10. **Produce the report.** Use the required sections below, tag every claim,
    and state collection date and source.

## Cost control

- Start with a **quick channel snapshot**: identity, playlists, and a small
  recent sample.
- Expand only when the objective requires it; state why expansion is needed.
- Do not download every video, every thumbnail, or every transcript.
- Do not repeat already captured metadata unless it is stale or the task asks
  for a refresh.
- Record the collection date and source for every data group.
- Report inaccessible data explicitly instead of filling it with estimates.

## Evidence labels

Use only these labels in the report:

- `VERIFIED_PUBLIC` — public fact retrieved and attributable.
- `OWNER_PROVIDED` — material supplied by the owner.
- `AUTHORIZED_PRIVATE_DATA` — private data from an authorized export or
  integration. This Skill normally has none.
- `ANALYTICAL_INFERENCE` — interpretation built on cited evidence.
- `UNAVAILABLE` — data or tool genuinely unavailable.
- `NOT_VERIFIED` — present but not checked.

## Required report

1. **Channel positioning** — stated promise, apparent niche, language, audience.
2. **Audience and content themes** — recurring topics and audience signals.
3. **Playlist architecture** — visible playlists and inferred editorial roles.
4. **Publishing patterns** — cadence, recency, duration patterns, format mix.
5. **Title and thumbnail patterns** — observable packaging conventions.
6. **Representative video findings** — 2–4 videos, with transcript provenance.
7. **Strengths and weaknesses** — evidence-backed, not generic praise.
8. **Content gaps** — what the channel does not cover or covers weakly.
9. **Opportunities for Mihwar Al Fikr** — proposals with rationale and risk.
10. **Verified facts / inference / unavailable data** — separated explicitly.

## Output rules

- Default output language: Arabic for Mihwar Al Fikr; keep URLs, IDs, and
  platform terms exactly as found.
- Never claim to have watched a video, heard audio, or read comments that were
  not actually accessible.
- Keep the final report concise. Put raw lists in an appendix only if needed.
- If the sample is too small to support a pattern, say so.

## Reference

Load `references/report-template.md` only when a fill-in report skeleton is
useful. Do not load it for a quick snapshot.
