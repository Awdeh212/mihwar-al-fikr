---
name: channel-analytics
description: >-
  Turn real YouTube performance data for one published video or a small set of
  videos into evidence-labelled lessons and one testable hypothesis for the next
  video. Use after publication for CTR, impressions, watch time, average view
  duration, retention, traffic sources, returning viewers, end-screen clicks and
  subscriber gain (long-form), or viewed-vs-swiped, engaged views, duration,
  likes, comments, shares and subscribers (Shorts). Never invents numbers and
  never blames "the algorithm".
---

# Channel Analytics

## When to use

Use when a published video (or a small batch) needs a post-publish analysis, a
performance lesson, a KPI review, or a "what do we change next video" answer.
Do not use it to plan a video before publication, to rewrite strategy, or to
approve anything.

## Required inputs

1. Video identity: published URL or ID, title, publish date, format (long /
   Short), target audience, and the goal the video was made for.
2. Real data supplied by the owner: YouTube Studio exports, screenshots, or
   typed figures. The Skill cannot read Studio, vidIQ, or any analytics API.
3. What was actually published: packaging (title, thumbnail text), hook,
   structure, and the production notes that could explain the result.
4. Prior lessons from the learning log, so a new finding is not a repeat.

If a field is missing, mark it `NOT_AVAILABLE` and continue. Never estimate a
number to fill a table.

## Procedure

1. **Fix the review window.** Choose 48 hours where early signal matters, plus 7
   and 28 days for the fuller picture. State which window each figure covers.
2. **Measure the three levels separately.**
   - Attraction: impressions, CTR.
   - Retention: average view duration, average percentage viewed, watch time,
     absolute retention and the early-retention curve.
   - Satisfaction: returning viewers, useful engagement, end-screen clicks,
     subscribers gained.
3. **Use the format-correct metric set.** Long-form uses the long-form set;
   Shorts use viewed vs. swiped away, engaged views, duration, percentage,
   likes, comments, shares, subscribers. Do not apply long-form click logic to
   Shorts.
4. **Separate measurement from interpretation.** Report the figure, then the
   reading, in distinct rows. A high CTR followed by a steep drop is failed
   packaging, not a win.
5. **Attach an evidence tag to every lesson:** `VERIFIED` (figure from the
   source), `PARTIAL` (inference from incomplete data), `NOT_VERIFIED` (opinion
   with no measurement). Never present `PARTIAL` as `VERIFIED`.
6. **Write one hypothesis per test.** The deliverable is a single change that
   the next video can carry, not a list of wishes. One hypothesis, one test.
7. **Record the per-video lesson block:** initial hypothesis, packaging used,
   audience response, what worked, what failed, plausible causes, and the one
   concrete next change.
8. **Save only inside** `07-الجودة-وتحليلات-الأداء-والدروس-المستفادة/تقارير-الأداء-والدروس-المستفادة/`.
   If the manager wants the report inside the video folder, return the text and
   let the manager place it.

## Deliverables

- A table: metric | value | window | source | evidence tag.
- A short analysis that names the likely cause without claiming certainty.
- One testable hypothesis for the next video, with the metric that will judge it.
- A "data not available" list.
- The per-video lesson block in the learning log format.

## Quality checklist

- [ ] Every number is traceable to supplied data; none is invented.
- [ ] `NOT_AVAILABLE` is used instead of zero or a guess.
- [ ] `PARTIAL` and `NOT_VERIFIED` are not dressed as `VERIFIED`.
- [ ] No claim about how the algorithm works.
- [ ] No promise of views, subscribers, or revenue.
- [ ] Exactly one hypothesis, phrased as an action for one next video.
- [ ] Sample size is stated; no sweeping conclusion from a tiny sample.
- [ ] Strategy, identity, and competitor files are untouched.

## Handoff

Return the report to the caller. State explicitly what is measured, what is
inferred, and what is unknown. A lesson is input to a decision; the owner or the
strategist decides. Do not alter strategy or publish anything.

## Limitations

- No access to YouTube Studio, vidIQ, or analytics APIs; all data must be
  supplied by the owner.
- No causality from weak or vanity metrics, and no algorithm knowledge claimed.
- This Skill has no language model, permissions, tools, or execution identity of
  its own; it runs inside the calling agent's context and permissions.
