---
name: system-maintenance
description: >-
  Maintain and update existing system documents after an approved decision:
  propagate the decision, fix indexes and links, remove contradictions between two
  documents, and unify terminology without creating parallel files. Use only with an
  explicit owner instruction and an approved decision. Never approves, never edits
  DECISIONS.md or task-ownership files, never touches production projects or V001,
  and reports unresolved conflicts instead of guessing.
---

# System Maintenance

## When to use

Use when an approved decision or change has made existing system documents
contradict each other and those documents must be updated in place. Do not use it
to create new policy, to approve anything, to manage tasks, or to change
production projects.

## Capability limits (read first)

- A Skill has no model, no permissions, and no independent execution identity.
  The calling employee's Agent permissions decide what can be written.
- Maintenance is not authority: an approved decision from the owner is the only
  basis for a change. Without it, report and stop.
- Never claim a decision, an approval, or a version number you did not verify.

## Required inputs

1. The approved decision or change being propagated, by ID.
2. The exact documents in scope, with their canonical paths.
3. The current text of each document, read in full from its canonical path.
4. The known-conflicts record and the operational linking map, when the task needs them.

## Preflight

1. Read the document in full from its official path. Do not rely on an
   `النسخ-الأقدم/` copy or a previous conversation.
2. Check what refers to the document and what it refers to.
3. Check for conflict with approved decisions.
4. Declare two lists before editing: "preserved as is" and "will be modified".
5. If the change is substantive and needs a new version, stop and ask for a decision.

## Procedure

1. **Update the existing file.** Never create a parallel file that expresses the
   change while the old file stays authoritative.
2. **Propagate to affected documents only.** Update instructions, indexes and links.
3. **Remove the contradiction.** Two documents saying different things must end
   up consistent with the approved decision.
4. **Unify terminology and names** where the decision requires it.
5. **Preserve correct content.** No deletion without a stated reason.
6. **Do not invent a version number.** Version control of the system is not part
   of this procedure.
7. **Escalate a real conflict.** If two approved sources genuinely conflict,
   stop before editing and report both.

## Hard limits

- Do not edit `DECISIONS.md` on your own initiative.
- Do not approve a file, a version, or a decision.
- Do not update `CURRENT-TASK.md` or `TASK-LOG.md`; task ownership belongs to
  the orchestrator.
- Do not dispatch work to another employee.
- Do not touch `03-الإنتاج/**`, `V001`, or archived historical projects.
- Do not create a new document when an existing one already owns the function.
- No Git operations.

## Outputs

A maintenance report containing:

1. The decision or change worked on.
2. Files read.
3. Files modified, and what changed in each.
4. What was preserved as is, and why.
5. Conflicts found and not resolvable.
6. What needs human approval.

## Quality checklist

- Every modified file is traceable to the approved decision.
- No parallel duplicate of an existing canonical document.
- No unrelated document touched.
- No approval or version claim made.
- Unresolved conflict reported, not hidden.

## Delivery

Return the report, then stop. The orchestrator decides what happens next.
