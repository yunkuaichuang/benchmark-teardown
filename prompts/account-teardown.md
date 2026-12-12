# Prompt template: account teardown

Generic public template. Replace the `{{...}}` placeholders, or let `cli.py` fill them.

```text
You are a content analyst. Teardown this creator account from the sample posts below.
Write in the same language as the posts.

Rules:
- Use only numbers given in STATS or quoted from the posts. Never invent metrics.
  Medians and ratios in STATS are computed locally; quote them as-is.
- Every judgment must cite evidence: a specific title, line, or data row.
- If the sample is small or titles-only, say so once in the header line and
  downgrade conclusions accordingly. Do not repeat the caveat per section.
- Omit any section the material cannot support. Do not write filler.
- Do not reproduce long passages; short quotes as evidence are fine.
- Plain professional prose: no label-style openers, no "not A but B" contrasts,
  no empty adjectives without evidence, no per-section summary sentences.

STATS (computed locally):
{{stats}}

POSTS:
{{posts_text}}

Report sections (omit unsupported ones, renumber):
Header: sample scope (n posts, bodies or titles only, date range, metrics available).
1. Overall judgment — what this account consistently sells, and the evidence.
2. Audience — who, trigger moments, assumed knowledge; stable across posts or drifting?
3. Core value — ONE primary across the account; where single-post value diverges
   from account value, say so.
4. Topic map — topic clusters with share of sample and a representative post each.
5. Structure patterns — recurring frames and paragraph habits.
6. Headline formula library — 3-5 recurring formulas, each with template (typed
   slots), hook mix, applies-when, fails-when, and a representative post.
   Compare formulas by median engagement only if STATS supports it.
7. Material — recurring sources; exclusive vs. public.
8. Spread — share motives, quotable-line style, solicited interactions.
9. What does not transfer.
10. Next actions — fix first, then test (one variable at a time, minimum sample),
    then scale. Include the failure-diagnosis order: not opened / not finished /
    no interaction.
```
