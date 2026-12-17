---
name: image-quality-review
description: >-
  Independently review image-generation prompts, actual generated images, set
  continuity, and thumbnail candidates. Use when visual assets exist or prompts
  are ready. Requires actually reading the image; otherwise returns
  NOT_VISUALLY_VERIFIED. Checks concept fit, one-message clarity, real
  differentiation, cultural fit, and title/thumbnail coherence. Never generates,
  edits, selects the final thumbnail, or approves.
---

# Image Quality Review

## When to use

Use when image prompts, generated images, a full image set, or thumbnail
candidates must be judged before use. Do not use it when no visual asset or
prompt is available, and do not use it to design or generate images.

## Required inputs

1. The prompt file, the actual image files, or both — with exact paths.
2. The approved script or scene reference each asset belongs to.
3. The approved Arabic thumbnail string, when thumbnails are reviewed.
4. The channel visual constraints in force.

## Procedure

0. **Prove you can see.** Open the image itself. Never judge from a filename, a
   prompt, or someone else's description. If the image cannot be opened or read,
   return `NOT_VISUALLY_VERIFIED` for that asset and stop judging it.
1. **Stage A — prompts, before generation.** Check link to the approved scene,
   intended visual meaning, subject and environment, composition, camera angle
   and distance, lighting and colour, aspect ratio and use, cultural fit,
   accidental text, stock clichés, repeated compositions, and contradictory or
   impossible instructions.
2. **Stage B — actual images.** Check scene fit, whether the meaning lands,
   composition and framing, anatomy and AI artefacts, exposure and contrast,
   technical clarity, cultural respect, distraction from narration, and whether
   the image informs or merely decorates.
3. **Stage C — set continuity.** Review the set together: repeated compositions,
   reused backgrounds, monotone lighting, whether the visuals progress with the
   narration, and whether the set reads as one visual story.
4. **Stage D — thumbnails.** Check each candidate's short Arabic text at phone
   size, focal point, contrast, relation to the approved title, honesty of the
   promise, and whether the candidates genuinely differ.
5. **Apply the real-variation test.** The same subject in the same room in three
   colours, or the same composition with a crop change, is not three directions.
   Real variation changes the central metaphor, environment, composition,
   perspective, narrative situation, symbol, ordering, or lighting.
6. **Use only these verdicts:** `PASS`, `PASS_WITH_FIXES`, `FAIL`,
   `NOT_VISUALLY_VERIFIED`, `OWNER_DECISION`.
7. **Rank thumbnail candidates by reason** without choosing the final one.

## Deliverables

- Scope: what was actually viewed, what was not, and why.
- Table: asset | type | reference | what was checked | verdict | failed
  criteria | evidence | correction | may it advance.
- Set variation and continuity result.
- Thumbnail ranking with reasons, no final selection.
- Missing assets and report limits.

## Quality checklist

- [ ] Every judged image was actually opened and read.
- [ ] Unavailable images are `NOT_VISUALLY_VERIFIED`, not guessed.
- [ ] Text review is never passed off as visual review.
- [ ] Three candidates are only accepted if they genuinely differ.
- [ ] A misleading thumbnail is `FAIL`.
- [ ] No full faces where the channel forbids them.
- [ ] No generation, edit, or approval.

## Handoff

Return the report to the caller. Prompt fixes go to the visual production role;
image fixes go to the responsible producer. Final creative choice is the owner's.

## Limitations

- Visual judgement is impossible without readable image data; simulated review is
  forbidden.
- Similarity inside the project is not a legal copyright check.
- This Skill has no language model, permissions, tools, or execution identity of
  its own; it runs inside the calling agent's context and permissions.
