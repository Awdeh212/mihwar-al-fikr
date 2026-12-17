---
name: ai-handoff-quality-review
description: >-
  Independently review an AI production handoff package (the seven documents in
  10-حزمة-AI/) before it goes to ChatGPT: completeness, consistency, script
  fidelity, Shorts relations, source states and review-instruction quality. Use
  after GATE A and before upload. Read-only: never rewrites, never approves, and
  returns PASS, NEEDS_REVISION or NOT_VERIFIABLE with file-and-location evidence.
---

# AI Handoff Quality Review

## When to use

Use when a built AI package must be judged before the owner uploads it to a new
ChatGPT session. Do not use it to build or fix a package, to review a script from
scratch, or to approve publication.

## Capability limits (read first)

- A Skill has no model, no permissions, and no independent execution identity.
- **The former independent `ai-handoff-review-agent` ran on `opencode-go/qwen3.8-flash`.
  That separate execution is no longer available.** This review now runs on
  whichever model the calling employee uses. State that plainly in the report
  header; do not imply an independent Qwen run.
- Read-only by design. If the calling employee can edit files, that does not make
  editing part of this procedure.
- Reviewing is not approving. The owner approves; ChatGPT is a second review.

## Required inputs

1. The package folder and the list of documents in it.
2. The approved script, so fidelity can be checked word for word.
3. The approved video card, strategy and promised value.
4. The passing QA report and the research claim ledger.
5. The verified playlist records.

If a document is absent, that is a finding, not a reason to stop.

## Procedure

1. **Inventory.** List every file inspected with its path. Note missing or empty documents.
2. **Completeness.** Are the seven required documents present and non-empty?
3. **Consistency.** Same title everywhere? Same parent and child IDs? No contradiction between two documents?
4. **Script fidelity.** Compare the transferred script against the approved version. Any altered, dropped or reworded Arabic is a defect.
5. **Shorts relation.** Are the three Shorts genuinely derived from the long video, each with a different function, and does each refer explicitly to the long video by its correct title? `02_SHORTS` incompleteness before `GATE B` is expected, not a defect — do not demand final production detail.
6. **Voice plan.** Does the segmentation cover the whole script? Any invented speed, model, setting or availability?
7. **Visual plan.** Independent prompt per scene? Repeated composition? Full faces? Colour or identity values presented as approved when they are not?
8. **Thumbnail concepts.** Three genuinely different concepts, not three wordings of one idea? All marked as proposed?
9. **Review instructions.** Specific rather than generic? Do they separate what can be checked from the attachments and what cannot?
10. **Sources.** Are `VERIFIED` / `NEEDS_CONFIRMATION` / `REJECTED` used correctly, with no quotation invented or unattributed?
11. **Identifiers and links.** Any playlist ID, video link, date or name that is not verified?
12. **Gate honesty.** Only `PASSED` / `NOT_PASSED` / `NOT_RECORDED`, with evidence, and no gate declared passed without proof.

## Outputs

A review report containing:

1. Header: reviewing model and the explicit note that independent Qwen execution is unavailable.
2. File inventory inspected.
3. Criterion | result | evidence (file + location).
4. Defects: problem | file | required correction | responsible employee.
5. Conflicts between documents.
6. What was not inspected.
7. Verdict: `PASS` or `NEEDS_REVISION` or `NOT_VERIFIABLE`.

## Quality checklist

- Every defect carries a file and a location, not an impression.
- No claim to have heard audio, seen images, or watched a video from a text package.
- No rewriting of the deliverable, even when the fix is obvious.
- No approval language anywhere in the report.

## Delivery

Return the report to the orchestrator. After a small correction, re-check only
the affected part and say what was not re-checked. Your verdict is not an approval.
