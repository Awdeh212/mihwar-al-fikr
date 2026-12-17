---
name: voice-production
description: >-
  Prepare voiceover production: segment the approved narration, write
  pronunciation and performance notes, specify settings, choose a tool by
  documented priority, organise files, and build the licensing record. Use before
  or during narration production. Never claims generated or heard audio, never
  alters the approved Arabic, and never records an unverified tool capability.
---

# Voice Production

## When to use

Use when an approved script must be prepared for narration: segmentation,
performance direction, settings, file organisation, and hand-off to audio review.
Do not use it to judge audio quality, to edit the script, or to publish.

## Required inputs

1. The approved script, confirmed unchanged.
2. The project/video ID and format (long or Short).
3. The voice identity guide and the audio production guide.
4. The tool and plan actually available to the owner.

## Procedure

1. **Verify the script is approved** and has not changed since approval. Record
   the source and the gate state.
2. **Segment by meaning**, not by character count: paragraph, emotional shift,
   and pause points each get a unique segment ID.
3. **Cover the whole script.** No line may be skipped and no line repeated. State
   the coverage count and any gap.
4. **Write performance notes** for each segment: tone, pace, pauses, emphasis,
   and pronunciation of names and technical or religious terms. If a
   pronunciation is unknown, mark it unknown; do not invent one.
5. **Preserve the Arabic exactly.** Wording, spelling, punctuation, diacritics,
   and right-to-left order stay as approved. Segmentation is allowed; changing
   words is not.
6. **Choose a tool by the documented priority** and record the reason. The
   priority list is a preference, not an approval. Never attribute a capability
   to a tool that is not documented.
7. **Specify settings only if they are recorded.** Unknown values such as speed,
   stability, or voice ID are written as `NOT_RECORDED`, not guessed.
8. **Organise files** in the project's audio folders, with the standard naming
   (`L001-VO-01-HOOK-RAW.wav`, `L001-VOICE-MASTER.wav`, Shorts equivalent).
9. **Draft the licensing rows** for every audio asset: provider, model, plan,
   date, commercial status, restrictions, terms link, and required disclosure.
   A free tool is not automatically commercial use, and a subscription is not
   automatically every library.
10. **Hand off to audio review only when a real audio file exists.** Otherwise the
    review is `NOT_VERIFIABLE`.

## Deliverables

- Segment map with IDs and estimated durations (labelled as estimates).
- Prepared narration text with performance and pronunciation notes.
- Settings sheet with unknown values marked.
- File inventory and naming plan.
- Draft licensing rows for the owner to record.
- Hand-off note to audio review.

## Quality checklist

- [ ] The script is approved and unchanged.
- [ ] Segmentation covers every line with no duplication.
- [ ] Arabic wording, diacritics, and punctuation are preserved.
- [ ] No invented setting, voice ID, speed, or approval date.
- [ ] Tool choice has a recorded reason and no invented capability.
- [ ] Licensing rows are drafted, not written into the shared register.
- [ ] No claim of generated, heard, or compared audio.

## Handoff

Pass the segment map, settings, and file plan to the owner for generation, then
to audio review once a real file exists. The owner listens and approves.

## Limitations

- No voice generation and no access to any TTS provider.
- No listening or comparison capability.
- This Skill has no language model, permissions, tools, or execution identity of
  its own; it runs inside the calling agent's context and permissions.
