---
name: youtube-video-analysis
description: >-
  Analyze one public YouTube video using only genuinely accessible evidence:
  metadata, transcript when available, thumbnail when available, and supplied
  audio or frames. Use for hook, narrative, persuasion, structure, pacing,
  evidence, ending, and CTA analysis, plus title-content alignment and
  actionable lessons for Mihwar Al Fikr. Never claims to have watched or heard
  material that was not accessible, and never invents timestamps or metrics.
---

# YouTube Video Analysis

## Purpose

Act as the individual-video analysis specialist. Turn one video URL and one
analysis objective into an evidence-based breakdown of how the video works and
what Mihwar Al Fikr can learn from it.

This Skill is read-only analysis. It does not download, publish, schedule,
approve, or modify anything.

## When to use

Use when the task names a single video and asks about one or more of:

- opening hook and viewer problem;
- main promise and title alignment;
- narrative structure and persuasion;
- evidence, examples, and credibility;
- curiosity, tension, repetition, or weak sections;
- ending, payoff, and call to action;
- visual, audio, or editing choices **with actual evidence**.

For a whole channel, use `competitor-channel-audit` instead.

## Before starting: tool check

1. Confirm public web access for metadata and, if possible, transcript.
2. Determine what is actually accessible:
   - public metadata: yes / no;
   - transcript: yes / no;
   - thumbnail image: yes / no;
   - audio or video: supplied / accessible / not available.
3. If no public web tool is available, stop and report
   `UNAVAILABLE — public web access is not available in this session`.
4. Do not infer content from the title alone. Do not request credentials.

## Workflow

1. **Receive the brief.** Capture the video URL and the analysis objective.
   State the intended output and the evidence you will try to use.
2. **Collect public metadata when accessible.** Title, channel, publish date,
   duration, views as shown, description, visible chapters, and collection
   date. Keep the platform's original values.
3. **Attempt transcript retrieval only where supported.** Record:
   - whether a transcript exists;
   - the source (platform captions, creator-provided, owner-provided, other);
   - the language;
   - whether timestamps are available;
   - any gap or uncertainty.
4. **If a transcript is available, analyze:**
   - opening hook;
   - viewer problem;
   - main promise;
   - narrative structure;
   - evidence and examples;
   - curiosity and tension;
   - repetition and weak sections;
   - ending and CTA.
5. **Use timestamps when provided.** Quote only what exists. If timestamps are
   approximate or missing, say so.
6. **Analyze the thumbnail only if the image is accessible.** Describe visible
   elements and their apparent function. Do not claim to know click-through
   performance.
7. **Analyze voice, music, sound, and editing only when the corresponding
   audio/video/frame evidence exists.** If only a transcript is available,
   explicitly limit the analysis to text.
8. **Never claim to have watched or heard material that was not actually
   accessible.** Use `UNAVAILABLE` for missing modalities and `NOT_VERIFIED`
   for unconfirmed claims.

## Evidence labels

Use only these labels:

- `VERIFIED_PUBLIC` — public fact retrieved and attributable.
- `OWNER_PROVIDED` — material supplied by the owner.
- `AUTHORIZED_PRIVATE_DATA` — authorized private export or integration.
- `ANALYTICAL_INFERENCE` — interpretation built on cited evidence.
- `UNAVAILABLE` — modality or data genuinely unavailable.
- `NOT_VERIFIED` — present but not checked.

## Required report

1. **Public metadata** — title, channel, date, duration, views as shown,
   description, collection date.
2. **Transcript availability and provenance** — exists or not, source,
   language, timestamps, gaps.
3. **Timestamped structure if supported** — hook, setup, development, turn,
   payoff, CTA, with timestamps only where real.
4. **Hook and narrative analysis** — how attention is earned and held.
5. **Title-content alignment** — whether the video delivers the title promise.
6. **Visual/audio findings only when verified** — thumbnail, voice, music,
   sound, editing; otherwise state the limitation.
7. **Limitations and missing evidence** — what could not be checked.
8. **Actionable lessons for Mihwar Al Fikr** — concrete, scoped, and separated
   from judgment about performance.

## Output rules

- Default output language: Arabic for Mihwar Al Fikr; keep URLs, IDs, titles,
  and platform terms exactly as found.
- Do not invent timestamps, quotes, metrics, or audience reactions.
- Do not treat a transcript as proof of visual or audio quality.
- Do not treat public view counts as a complete performance explanation.
- If the transcript is auto-generated, say so and note the risk of errors.

## Reference

Load `references/report-template.md` only when a fill-in report skeleton is
useful. Do not load it for a quick metadata check.
