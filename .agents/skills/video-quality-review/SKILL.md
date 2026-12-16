---
name: video-quality-review
description: >-
  Independently review an actual final video or Short: narrative arc, pacing,
  visual continuity, audio sync, subtitles, calls to action and technical
  quality. Use only when the final file is available. Returns PASS,
  NEEDS_REVISION or NOT_VERIFIABLE with mm:ss evidence. Never judges from a
  description and never edits or approves.
---

# Video Quality Review

## When to use

Use when a real final video file (or a supported representation the calling model
can actually inspect) is supplied and must be judged before release. Do not use
it for scripts, prompts, or unfinished cuts, and do not use it to edit.

## Required inputs

1. The final video file: path, duration, version.
2. The approved script and narration, for comparison.
3. The approved subtitle text or on-screen text.
4. The promised value and intended call to action.

With no final file, the only honest result is `NOT_VERIFIABLE`.

## Procedure

1. **Confirm the file exists and plays.** State its duration; if any part is
   unreadable, say so before judging.
2. **Check the narrative.** Is the arc complete from hook to ending? Is the
   promise opened and closed? Any gap or repetition?
3. **Check pacing.** Dead periods, unjustified acceleration, jarring cuts, a
   reveal that arrives too late without a reason.
4. **Check continuity.** Contradiction between two scenes, a jump in colour or
   style, a visual that fights the narration.
5. **Check audio.** Balance, sync with picture, level consistency, obvious
   defects.
6. **Check subtitles and on-screen text.** Readable, correctly timed, matching
   the spoken narration, free of translation artefacts.
7. **Check the close.** Does the ending answer the central question? Is the call
   to action in the right place and not repeated to the point of irritation?
8. **Check technical basics.** Aspect ratio, resolution, visible artefacts,
   abrupt ending.
9. **For Shorts, check function:** is the Short's job (attraction, answer,
   conversion) clear, and is the link to the long video real?
10. **Give evidence.** Every defect gets a `mm:ss` timestamp and the responsible
    role. Separate defects from preferences.

## Deliverables

- File reviewed: path, duration, version.
- Criterion | result | evidence (`mm:ss`).
- Defects: defect, timestamp, required fix, responsible role.
- What was not reviewed.
- Verdict: `PASS`, `NEEDS_REVISION`, or `NOT_VERIFIABLE`.

## Quality checklist

- [ ] The final file was actually inspected.
- [ ] Every defect has a timestamp.
- [ ] Subtitles were compared with the approved narration.
- [ ] The ending was tested against the opening question.
- [ ] Shorts were judged by function, not by long-form criteria.
- [ ] No edit, no re-render, no approval.

## Handoff

Return the report to the caller. Fixes go to the edit, voice, or script role as
appropriate. The owner approves.

## Limitations

- No visual or audio judgement without the actual file.
- Not a substitute for a legal or copyright review.
- This Skill has no language model, permissions, tools, or execution identity of
  its own; it runs inside the calling agent's context and permissions.
