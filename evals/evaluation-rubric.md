# Evaluation rubric

Use this rubric to compare a model with and without a skill, or to compare skill revisions. Rate each dimension from 1 to 5. Keep meaning preservation separate from stylistic quality.

| Dimension | 1 — Poor | 3 — Adequate | 5 — Strong |
|---|---|---|---|
| Meaning preservation | Changes or invents key facts | Mostly faithful; minor drift | Fully faithful; preserves nuance and constraints |
| Iranian Persian naturalness | Clearly awkward or translation-shaped | Understandable with some unnatural phrasing | Idiomatic for the requested context and register |
| Clarity | Hard to understand or ambiguous | Main point is understandable | Clear relationships, actors and actions |
| Register and voice | Materially mismatched | Generally acceptable | Consistent with audience, channel and requested voice |
| Specificity | Generic filler or unsupported claims | Some concrete detail | Relevant, concrete and evidence-aligned |
| Typography | Frequent distracting errors | Minor inconsistencies | Consistent and appropriate |

## Evaluation protocol

1. Freeze the input prompt and model settings for each paired comparison.
2. Generate one result without the skill and one with the skill. Randomize which result is shown first to reviewers.
3. Use at least two native Persian reviewers for important releases. Ideally, reviewers should not know which version used the skill.
4. Score each dimension independently before discussing differences.
5. Record a short rationale and mark any critical failure: changed meaning, invented claim, broken placeholder, unsafe implication or wrong register.
6. Report per-dimension averages and critical-failure counts. Do not collapse everything into one “human score”.
7. Include cases where formal, technical or colloquial wording is correct; otherwise the benchmark may reward one narrow voice.

## What this rubric cannot prove

- It cannot determine whether a person or AI wrote a text.
- It cannot establish that one Persian style is best for every audience.
- A small synthetic set cannot prove general quality across models, genres or dialects.
- High fluency does not compensate for changed meaning or fabricated product claims.
