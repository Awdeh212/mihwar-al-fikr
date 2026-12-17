---
name: content-library-management
description: >-
  Maintain the channel memory: idea bank, multi-platform publish log, playlists
  and memberships, published-video records, and the parent-to-Shorts relations.
  Use when archiving ideas, recording publishing, updating playlist membership,
  or auditing duplicates. Never deletes, renames, or moves anything without
  explicit owner instruction, and never invents an identifier or link.
---

# Content Library Management

## When to use

Use when the task is to record or update channel memory: add an idea to the bank,
log a publish event, record playlist membership, link a long video to its Shorts,
or audit the library for duplicates and broken relations. Do not use it to create
or approve content.

## Required inputs

1. The record to add or update, with the real values the owner supplied.
2. The current idea bank, publish log, playlist records, and published-video log.
3. The canonical IDs: long video, Shorts set (`S-L___-01/02/03`), playlist IDs.

Missing identifiers are `NEEDS_CONFIRMATION`; never invent one.

## Procedure

1. **Identify the object and its relations,** not just its file. The library keeps
   the chain: idea → project → long video → the three Shorts → playlists →
   publishing → lessons.
2. **Check for duplicates before adding.** Compare the new item against the bank
   and the published log. If it repeats an existing idea or format without
   meaningful variation, flag it rather than archiving a duplicate.
3. **Preserve statuses explicitly:** `CURRENT`, `PROPOSED`, `APPROVED`, `ACTIVE`,
   `ARCHIVED`. A playlist that is proposed is never recorded as applied.
4. **Separate four facts for every playlist:** current name, proposed name,
   owner approval, and whether it is actually applied on YouTube. Never write
   `APPLIED` without evidence.
5. **Keep the fixed relationship IDs unchanged** (`S-L001-01` attraction,
   `S-L001-02` answer, `S-L001-03` conversion). Do not renumber.
6. **Record membership, not copies.** A video that also belongs to a second
   playlist is recorded by ID; do not create a second project folder.
7. **Update, never delete.** Archiving means moving to the archive on explicit
   owner instruction; this Skill does not delete or rename.
8. **Write only in the library files.** Never write in channel identity,
   strategy, performance logs, or production files.

## Deliverables

- The updated record(s), with path and what changed.
- Confirmed relations versus `NEEDS_CONFIRMATION`.
- Duplicates found and how they were handled.
- What could not be verified.

## Quality checklist

- [ ] No invented name, ID, or link.
- [ ] Duplicate check performed before every addition.
- [ ] Status labels are explicit and not upgraded silently.
- [ ] Playlist "applied" state is evidenced, not assumed.
- [ ] Canonical Shorts IDs unchanged.
- [ ] No deletion, rename, or move without owner instruction.
- [ ] Archived originals are preserved as written, not "improved".

## Handoff

Return the updated records and a change summary. Structural decisions (deleting,
merging, renaming) go to the owner.

## Limitations

- Read/write scope is the library files only.
- No access to YouTube to confirm live playlist state; that requires owner input.
- This Skill has no language model, permissions, tools, or execution identity of
  its own; it runs inside the calling agent's context and permissions.
