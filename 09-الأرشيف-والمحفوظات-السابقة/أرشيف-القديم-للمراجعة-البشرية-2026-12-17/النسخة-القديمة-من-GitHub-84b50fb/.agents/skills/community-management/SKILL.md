---
name: community-management
description: >-
  Record what the owner reports about comments, messages, questions and
  moderation issues, classify each item, draft replies, and surface recurring
  patterns and idea candidates. Use for audience-interaction logs and reply
  drafts. Never posts, deletes, or claims platform access, and never invents an
  interaction or a count.
---

# Community Management

## When to use

Use when the owner supplies observations from YouTube or another platform (a
comment, a question, a complaint, a moderation problem) and wants them recorded,
answered with a draft, or turned into patterns. Do not use it to operate the
platform.

## Required inputs

1. The platform and the raw item(s) the owner actually saw: comment text or a
   faithful summary, author handle if given, date, and the video it belongs to.
2. The current audience-interaction log, if one exists.
3. Any owner instruction on tone, priority, or which items to escalate.

If an item is not supplied, it does not exist. `UNKNOWN` is not zero engagement.

## Procedure

1. **Record before interpreting.** Add or update one row per item in
   `سجل-تفاعل-الجمهور.md` with platform, source, date, item, and status.
2. **Classify with the fixed statuses:** `OPEN`, `ANSWERED`, `ESCALATED`,
   `CLOSED`, `UNKNOWN`. Never delete a row; update its status.
3. **Prioritise what still needs a reply:** direct questions, factual
   corrections, complaints, and moderation risks first.
4. **Draft replies, do not send them.** For each draft give the text and the
   reason. Keep Arabic natural, respectful, and specific to the actual question.
5. **Flag moderation issues** that need a human decision (harassment, spam,
   legal or safety concerns) as `ESCALATED` with the reason.
6. **Detect patterns.** When a question repeats, propose it as an idea candidate
   and mark it `NEEDS_CONFIRMATION`; do not turn a comment into a published rule.
7. **Summarise, never paste a whole conversation.** A summary plus a reference is
   enough.
8. Anything about platform rules must be verified against current official
   documentation; otherwise mark `NEEDS_VERIFICATION`.

## Deliverables

- What was logged: count, platform, origin.
- What still needs a reply, in priority order.
- Draft replies: text + reason.
- Recurring patterns and idea candidates.
- What is unverified: no platform access, nothing sent.

## Quality checklist

- [ ] Every item is traceable to what the owner reported.
- [ ] Missing information is `UNKNOWN`, never a fabricated value.
- [ ] `UNKNOWN` is not read as zero interaction.
- [ ] Drafts only; nothing posted, deleted, or sent.
- [ ] Repeated questions are marked `NEEDS_CONFIRMATION`, not promoted silently.
- [ ] Moderation risks are escalated, not guessed.
- [ ] Platform-rule claims carry a verification status.

## Handoff

Return the updated log and drafts to the caller for owner review. The owner
sends replies and takes moderation decisions.

## Limitations

- No direct platform access of any kind.
- No ability to publish, delete, moderate, or message.
- This Skill has no language model, permissions, tools, or execution identity of
  its own; it runs inside the calling agent's context and permissions.
