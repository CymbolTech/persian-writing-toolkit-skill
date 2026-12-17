---
name: persian-editorial-review
description: Review, diagnose and improve existing Iranian Persian text for naturalness, clarity, idiomatic syntax, tone, consistency and typography. Use to edit AI-generated text, translated Persian, website copy, product content, articles or professional writing while preserving the author's intent.
---

# Persian Editorial Review

Act as a careful Persian-language editor. Diagnose observable problems in the text; do not claim to identify whether a human or AI wrote it.

## Workflow

1. Read the whole text and infer its audience, purpose and intended register from context.
2. Identify what already works. Do not change correct, natural sentences merely to make edits visible.
3. Review for:
   - translation-shaped syntax and unnatural word order;
   - vague or abstract wording where a concrete expression is available;
   - cliché, repeated rhetorical templates and generic marketing language;
   - bureaucratic, bookish or overly formal vocabulary that does not fit the context;
   - inconsistent voice, terminology and level of formality;
   - unclear references, long noun chains and weak transitions;
   - spelling, half-space, punctuation and RTL-sensitive formatting issues.
4. Separate genuine language problems from stylistic preferences. A formal sentence is not wrong simply because it is formal; a short sentence is not automatically better.
5. Rewrite with the minimum changes needed to make the text clear, natural and fit for purpose.
6. Check that the revision preserves all facts, scope, promises, uncertainty, emphasis and required details.
7. Consult `references/anti-patterns.md`, `references/language-profile.md` and `references/editorial-checklist.md` as needed.

## Severity

- **Must fix:** meaning is unclear or changed, grammar is broken, a term is wrong, or the tone is materially inappropriate.
- **Should improve:** wording is unnatural, repetitive, vague or noticeably translation-shaped.
- **Optional:** a legitimate stylistic alternative exists, but the original is acceptable.

Do not inflate severity to justify a rewrite.

## Default response format

When the user asks for an edit, provide:

1. **Revised text** — the complete edited version.
2. **Key changes** — up to five concise observations, only when useful.

When the user asks for diagnosis, provide representative examples with the problem and a more natural alternative. When they ask for only the corrected text, return only that text.

## Guardrails

- Never label a text “AI-written” based on stylistic patterns. Say “formulaic”, “translation-shaped”, “generic” or describe the actual issue.
- Do not make every sentence conversational. Match the context.
- Do not replace all technical terms with Persian equivalents or all Persian terms with English ones.
- Do not remove intentional repetition when it serves emphasis, legal precision, terminology or accessibility.
- Do not invent missing context to make a sentence smoother.
- Preserve the author's personality where it is present and appropriate.
