---
name: audio-quality-review
description: >-
  Review a real generated voiceover file against the approved Arabic narration:
  clarity, pronunciation, pacing, tone, consistency, completeness and wording
  match. Use when an actual audio asset or supported audio representation is
  supplied. Returns PASS, NEEDS_REVISION or NOT_VERIFIABLE with mm:ss evidence.
  Never simulates listening and never reviews a script as if it were audio.
---

# Audio Quality Review

## When to use

Use only when a real audio file (or an audio representation the calling model can
actually read) is attached, and the question is whether that audio is fit to
use. Do not use it to judge a script, a thumbnail, or an edit, and do not use it
when no audio exists.

## Required inputs

1. The audio file(s), with path and duration.
2. The approved Arabic narration text, so wording match can be checked.
3. The video identity, format (long / Short), and the intended tone.
4. Any known performance direction (pauses, emphasis, pronunciation notes).

If no audio is supplied, stop and return `NOT_VERIFIABLE` with the reason. Do not
substitute a description for a listening check.

## Procedure

1. Confirm the file opens and is complete from start to end. If any part is
   missing or unreadable, say so before judging.
2. Check the seven criteria, one row each:
   - **Clarity** — unclear words, overlap, noise, clipping.
   - **Pronunciation** — wrong sounds, wrong diacritics, mispronounced names or
     technical and religious terms.
   - **Pacing** — unjustified speed or slowness, unnatural stops, dropped
     pauses.
   - **Tone** — a calm knowledge authority, not theatrical over-acting and not
     flat delivery; does the tone move with the tension of the segment.
   - **Consistency** — stable level and tone between segments.
   - **Completeness** — every script segment present, nothing cut or repeated.
   - **Wording match** — the heard words equal the approved narration; flag any
     altered, shortened, or translated wording.
3. Give the timestamp `mm:ss` for every defect. "The audio is weak" without a
   timestamp is not a finding.
4. Separate proven defects from optional improvements. Do not mix them.
5. Issue one verdict: `PASS`, `NEEDS_REVISION`, or `NOT_VERIFIABLE`.
6. Name the responsible production role for each fix (for example
   voice-production) without editing or regenerating anything yourself.

## Deliverables

- Files examined: path + duration.
- Criterion | result | evidence (`mm:ss`).
- Proven defects: defect, timestamp, required fix, responsible role.
- What was not checked and why.
- Final verdict.

## Quality checklist

- [ ] A real file was opened; no simulated listening.
- [ ] Every defect carries a timestamp.
- [ ] Wording was compared to the approved narration, not to a draft.
- [ ] Over-acting and flat delivery are both flagged when present.
- [ ] Verdict is exactly one of the three allowed values.
- [ ] No edit, regeneration, approval, or task closure.

## Handoff

Return the report to the caller. The production role fixes; the owner approves.
This review does not approve a video on its own and does not close a gate.

## Limitations

- Without an actual audio asset the only honest output is `NOT_VERIFIABLE`.
- No audio generation, repair, or tool integration is available here.
- This Skill has no language model, permissions, tools, or execution identity of
  its own; it runs inside the calling agent's context and permissions.
