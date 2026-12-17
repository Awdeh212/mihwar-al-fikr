---
name: editorial-content-review
description: >-
  Independently review an idea or script before the content gate for accuracy,
  sourcing, coherence, audience fit, originality and promise integrity. Use when
  a draft must be judged, not written. Returns PASS, NEEDS_REVISION or
  NOT_VERIFIABLE with a quote or location for every defect. Catches unsourced
  claims, opinion-as-fact, straw-man argument, repetition and misleading
  framing. Read-only and never approves.
---

# Editorial Content Review

## When to use

Use when an idea, outline, or script must be judged as content before a gate.
Use it as a second pair of eyes that did not produce the draft. Do not use it to
rewrite the draft, to review audio or visuals, or to approve publication.

## Required inputs

1. The exact file(s) under review, with path and version.
2. The approved idea/angle card and the intended promise.
3. The claim-to-source ledger, if one exists.
4. The recent published-video list, to test repetition.

## Procedure

1. **Judge the argument, not the grammar.** Correct Arabic does not make a claim
   true.
2. **Check sourcing.** Every religious, scientific, psychological, historical, or
   statistical claim needs a source. A claim with no support is a `FAIL`.
3. **Check separation.** Religious text must be distinct from interpretation,
   from scientific opinion, from quotation, and from the reviewer's own reading.
4. **Check for reasoning failures:** opinion presented as settled fact, the
   weakest version of an opposing view (straw man), an unstated assumption
   carrying the whole argument, or certainty where the evidence is contested.
5. **Check the promise.** Does the draft deliver what the title, hook, and
   thumbnail promise? Does it introduce a different promise halfway?
6. **Check repetition.** Is this a previous video reworded, or a genuinely new
   angle? Name the earlier video when it is a repeat.
7. **Check the nine hard limits** and treat any breach as `FAIL`: no invented
   conspiracy, no accusation stated as fact, no fabricated study or conclusion,
   no false religious claim or altered quotation, no falsified history, no
   insulting the viewer to manufacture authority, no psychological dependency on
   the channel, no misleading title or thumbnail, no manufactured outrage.
8. **Grade contested material.** A documented event is presented with its
   evidence; a reasonable hypothesis is labelled as a hypothesis with its limits;
   an accusation is attributed, never asserted; unsourced speculation is cut or
   labelled.
9. **Separate proven defects from optional improvements.** "Looks good" is not a
   judgment.
10. Issue `PASS`, `NEEDS_REVISION`, or `NOT_VERIFIABLE`. If a needed source or
    asset is missing, the affected criterion is `NOT_VERIFIABLE`.

## Deliverables

- Files reviewed (path + version).
- Criterion | result | evidence (quotation or location).
- Proven defects: problem, location, required correction, responsible role.
- Optional improvements, kept separate.
- What was not reviewed and why.
- Verdict.

## Quality checklist

- [ ] Every defect is tied to a quotation or a location.
- [ ] A claim without a source is failed, not softened.
- [ ] Religious text, interpretation, and scientific opinion are distinguished.
- [ ] Repetition of earlier content is named.
- [ ] Promise integrity was tested against the actual draft.
- [ ] No edit, no rewrite, no approval, no status change.

## Handoff

Return the report to the caller. Fixes go back to the producing role. The owner
approves; this review only informs.

## Limitations

- Cannot judge audio, image, or edit quality; that needs the relevant evidence.
- Cannot certify a source it cannot see.
- This Skill has no language model, permissions, tools, or execution identity of
  its own; it runs inside the calling agent's context and permissions.
