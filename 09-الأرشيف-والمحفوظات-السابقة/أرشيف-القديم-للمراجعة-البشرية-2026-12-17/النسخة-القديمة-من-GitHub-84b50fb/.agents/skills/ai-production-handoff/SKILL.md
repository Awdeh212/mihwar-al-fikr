---
name: ai-production-handoff
description: >-
  Build the seven-document AI production handoff package for one long-form video
  from already approved content, and write it inside 03-الإنتاج/<project>/10-حزمة-AI/.
  Use after GATE A, when an approved script, research report and QA result exist and a
  new ChatGPT session must receive a complete package. Never invents identifiers,
  links, settings or approval states, never changes approved Arabic, and never
  claims to have generated audio, images or video.
---

# AI Production Handoff

## When to use

Use when an approved long-form video needs its AI production package built:
content map, master brief, voice plan, visual plan, thumbnail concepts, ChatGPT
prompts, and shared sources. Requires `GATE A` to be passed.

Do not use it to write or change the script, to approve anything, to publish, or
to generate media.

## Capability limits (read first)

- A Skill has no model of its own, no permissions of its own, and no independent
  execution identity. The calling employee's Agent permissions apply.
- Writing into `10-حزمة-AI/` is only possible if the calling employee has an
  approved `edit` scope for that path. If writing is denied, report the exact
  blocked path and stop; never write elsewhere instead.
- Never claim that a package was approved, uploaded, or reviewed by someone else.

## Required inputs — seven sources

1. Approved video card: idea, goal, audience, viewer outcome.
2. Approved script: verbatim text, structure, call to action.
3. Passing QA report: what was verified, what is restricted, what may not be claimed.
4. Research and claim-to-source documents.
5. Approved video strategy: angle, message, promise.
6. Channel identity guide, with not-yet-approved items marked.
7. Verified playlist records (no unverified identifiers or links).

If a mandatory source is missing, continue only where a source exists, mark the
rest `[يُملأ]` or `NEEDS_CONFIRMATION`, and record the gap.

## Preflight

1. Read the assigned task brief: project, path, deliverable, acceptance criteria, out of scope.
2. Confirm `GATE A` passed (final script approved by the owner, research complete, QA review passed). No `GATE A` means stop and report.
3. Confirm the destination `10-حزمة-AI/` exists. If it does not, report a blocker; do not create a substitute folder.
4. Read all seven sources before writing a line.

## Procedure

1. **Respect source precedence.** Approved script → official video card and
   strategy → passing QA report → research documents → approved identity and
   production decisions → verified playlist records. Never replace an approved
   source with an inferred version. On conflict: name both sources, state the
   conflict, stop the affected part, and return it to the orchestrator.
2. **Write the content map** `00_MASTER_CONTENT_MAP.md`: one parent video, three
   children with verified IDs and functions, playlist relations, four-day order,
   gate status, document inventory, upload order, end-screen path.
3. **Write the master brief** `01_LONG_FORM/01_VIDEO_MASTER_BRIEF.md`: idea,
   problem, audience, outcome, promise, approved title.
4. **Write the voice plan** `01_LONG_FORM/02_VOICE_PRODUCTION.md`: numbered
   segments that together cover the whole script. The script text is transferred
   verbatim; splitting is allowed, changing words is not. Performance notes are
   labelled as suggestions. Never invent a voice, speed, model or availability.
   Open items stay `[يُملأ …]`.
5. **Write the visual plan** `01_LONG_FORM/03_VISUAL_PRODUCTION.md`: one
   independent generation prompt per scene, with script reference, intended
   meaning, composition, camera angle, aspect ratio and lighting. Duration comes
   from the audio, never from estimation. No full faces; shadow, reflection or
   detail only. No colour codes presented as approved.
6. **Write three thumbnail concepts** `01_LONG_FORM/04_THUMBNAIL_PRODUCTION.md`:
   three genuinely different concepts, each with visual idea, 2–4 word text,
   composition, mobile legibility and reason. Mark all as proposed, not approved.
7. **Write copy-ready ChatGPT prompts** `01_LONG_FORM/05_CHATGPT_PROMPTS.md`:
   numbered, sequential, each stating attached files, task, expected result,
   quality check, and what the owner verifies before continuing. Include the
   mandatory review prompt and the `OpenCode` correction prompt format.
8. **Write the source ledger** `03_SHARED_SOURCES.md`: verified fact, religious
   text and attribution, scientific evidence, quotation, opinion, and
   `VERIFIED` / `NEEDS_CONFIRMATION` / `REJECTED`. Never invent a quotation or
   upgrade an unverified claim.
9. **Write the gate section** inside `00_MASTER_CONTENT_MAP.md` using only
   `PASSED`, `NOT_PASSED`, `NOT_RECORDED`. Missing evidence is `NOT_RECORDED`,
   and the gate is treated as not passed. Explicitly list actions blocked now.
10. **Self-check, then hand off.** Re-read the seven files as one package:
    same title, same IDs, no contradictions, no invented value. Then hand off
    for independent review (`ai-handoff-quality-review`, then ChatGPT, then the
    owner).

## Outputs

Seven documents in `10-حزمة-AI/`, plus structural documentation updates under
`02_SHORTS/` only where the workflow permits. No media assets.

## Quality checklist

- Seven non-empty documents; no template placeholders left unexplained.
- Script text verbatim; no reworded approved Arabic.
- Every project value traceable to a named source.
- Gate status honest, with evidence or `NOT_RECORDED`.
- No invented playlist ID, link, setting, date or approval.
- No claim that audio, images, thumbnails or editing were produced.

## Delivery

Return a report: file inventory, origin of each value, what is missing and why,
conflicts, gate status, what was not verified. Your report is not an approval.
