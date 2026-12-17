---
name: system-versioning
description: >-
  Audit system files and their versions: find duplicates, stale copies,
  contradictions with approved decisions, dead paths and version logs that do
  not match reality. Use for a documentation or version-health check. Read-only:
  reports findings and proposes updates but never edits, approves, or runs
  commands, and never claims a Git check it cannot perform.
---

# System Versioning

## When to use

Use when the question is which version of a document is current, whether two
files do the same job, whether a document contradicts an approved decision, or
whether the version log reflects what is actually on disk. Do not use it to
write or fix documentation.

## Required inputs

1. The scope: which folders or documents to inspect.
2. The version log and the decisions log.
3. The documents themselves, read directly.

## Procedure

1. **Read, do not assume.** Never state that an identifier or file is missing
   without checking it directly.
2. **Resolve "newest" in a fixed order:** status in the filename
   (`FINAL` > `APPROVED` > `REVIEW` > `DRAFT`), then the higher version number,
   then the version index. If the index conflicts with the files, stop and
   report the conflict instead of choosing.
3. **Keep two facts apart:** the newest copy that exists is not necessarily the
   newest approved copy. Say which is which.
4. **Treat `النسخ-الأقدم/` as comparison material only**, never as a source.
5. **Look specifically for:** the same filename in two paths; two files doing the
   same job; a document that contradicts an approved decision; a reference to a
   path that does not exist; a version log that does not match the files; a
   written standard that is not actually applied.
6. **Check policy consistency**, including conflicting language rules between
   documents, agents, and templates. A label is not proof of application.
7. **Produce a diff-style finding**, not a rewrite: file A, file B, what differs,
   which is authoritative and why.
8. **Propose** the version-log update and the files that need review or approval;
   do not apply either.

## Deliverables

- Scope of the inspection.
- Files actually read.
- Version state: approved vs. merely present.
- Duplicates and stale copies.
- Conflicts with approved decisions.
- What could not be verified (for example Git state, which requires a shell).
- Recommendation: which version deserves registration, which files need approval.

## Quality checklist

- [ ] Every claim is backed by a file actually read.
- [ ] Status and version-number precedence is applied, not guessed.
- [ ] Existing vs. approved is stated explicitly.
- [ ] The archive folder is not treated as a source.
- [ ] No file was edited, renamed, or deleted.
- [ ] No approval was granted.
- [ ] Impossible checks (such as Git) are declared, not simulated.

## Handoff

Return the audit to the caller. Updates and approvals are owner decisions and
belong to the maintenance role with explicit instruction.

## Limitations

- Read-only by design.
- No shell, so no Git history, hashes, or runtime state.
- This Skill has no language model, permissions, tools, or execution identity of
  its own; it runs inside the calling agent's context and permissions.
