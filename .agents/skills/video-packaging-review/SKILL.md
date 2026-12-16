---
name: video-packaging-review
description: >-
  Review the packaging bundle as one promise: title, hook, thumbnail text,
  description and promise honesty. Use before a packaging gate to catch a
  misleading promise, absolute guarantees, a repeated title template, or a title
  and thumbnail that compete instead of completing each other. Read-only;
  returns PASS, NEEDS_REVISION or NOT_VERIFIABLE and never rewrites or approves.
---

# Video Packaging Review

## When to use

Use when a title, hook, thumbnail text, description, and promise are assembled
and must be checked together before publication or a packaging gate. Do not use
it to write the title or design the thumbnail.

## Required inputs

1. The packaging bundle: primary title and alternatives, hook, thumbnail text,
   description, and the intended promise.
2. The approved script, so the promise can be compared with the actual content.
3. The recent published titles, to detect template repetition.
4. The thumbnail asset itself, when the visual claim is part of the review.

## Procedure

1. **Read the promise first.** Write, in one line, what the bundle promises the
   viewer. Then check the script: is that promise delivered?
2. **Fail a misleading promise.** A promise the video does not keep is `FAIL`,
   regardless of how attractive the title is.
3. **Find absolute guarantees.** "Never again", "finally", "100%", "guaranteed" —
   flag any promise the content cannot honestly keep.
4. **Check template repetition.** If recent videos all use the same
   "question + dash + category" shape, that is a differentiation `FAIL`. Name
   the repeated pattern.
5. **Check phone readability.** Does the title keep its core hook at phone width,
   or does length bury it?
6. **Check complementarity.** Do the title and thumbnail text combine rather than
   repeat the same sentence? If the title already gives the answer, the thumbnail
   must open a different question.
7. **Check internal conflict.** Two different promises inside one title is a
   defect; so is a description that promises something the video does not do.
8. **Check the podcast case.** A programme name must identify the show without
   relying only on the genre badge.
9. **Do not treat a new thumbnail as originality.** A different image over the
   same idea is not a new idea.
10. Issue `PASS`, `NEEDS_REVISION`, or `NOT_VERIFIABLE`; if the thumbnail asset
    or script is missing, the affected criterion is not verifiable.

## Deliverables

- Files and versions reviewed.
- Criterion | result | evidence.
- Proven defects, each assigned to the responsible role (titles, visual, script).
- Optional improvements, kept separate.
- Verdict.

## Quality checklist

- [ ] The promise was checked against the actual script.
- [ ] Every absolute guarantee is flagged.
- [ ] Recent titles were compared for template repetition.
- [ ] Title and thumbnail were tested for complementarity, not duplication.
- [ ] Phone readability was assessed honestly.
- [ ] No alternative title or thumbnail text was written.
- [ ] No approval, no status change.

## Handoff

Return the report to the caller. Packaging fixes go to the titles role; visual
fixes go to the visual role; content mismatches go to the script role.

## Limitations

- Cannot judge a thumbnail it cannot see; that part is `NOT_VERIFIABLE`.
- No access to live platform metadata or performance.
- This Skill has no language model, permissions, tools, or execution identity of
  its own; it runs inside the calling agent's context and permissions.
