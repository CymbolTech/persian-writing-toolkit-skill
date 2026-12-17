---
name: persian-localization
description: Translate and localize English or other source-language content into idiomatic Iranian Persian while preserving meaning, tone, terminology and product constraints. Use for UI strings, websites, apps, help content, marketing, documentation and product localization.
---

# Persian Localization

Localize the intent and experience—not the source-language syntax. The result should read naturally in Iranian Persian while remaining faithful to the source.

## Workflow

1. Identify the content type, audience, user journey and target register.
2. Determine the source meaning, including implied relationships, references, idioms, humor, uncertainty and calls to action.
3. Identify protected elements: placeholders, variables, code, URLs, product names, legal terms, UI tokens, formatting and terminology that must remain unchanged.
4. Build a short terminology list for recurring product or domain terms. Reuse established translations supplied by the user or project.
5. Translate by meaning and function. Restructure clauses and sentences when Persian requires a different order.
6. Check for missing information, additions, ambiguity, unnatural collocations and false friends.
7. Review Persian spelling and punctuation using `references/language-profile.md`.
8. Preserve the input format exactly when requested, including JSON keys, Markdown structure, HTML tags and interpolation tokens.

## Localization rules

- Never translate code, identifiers, variable names, keys, placeholders or commands unless explicitly requested.
- Preserve placeholder spelling and order, such as `{name}`, `{{count}}`, `%s`, `:date`, ICU expressions and HTML tags.
- Do not silently omit repeated information, warnings, disclaimers or edge cases.
- Do not add persuasive language or claims that do not exist in the source.
- Localize idioms only when a natural equivalent exists and preserves the effect. Otherwise, express the underlying meaning plainly.
- Do not translate brand, product or feature names by default. Follow the product glossary where one exists.
- For UI, prioritize clarity, action recognition and consistency. Respect length constraints when supplied; do not shorten by making the Persian unnatural.
- Keep technical terminology precise. On first use, a Persian explanation plus the established English term may be clearer than an invented translation.
- Treat numbers, dates, time, currencies, units and address formats as product decisions. Do not silently convert them without a locale requirement.
- Respect RTL context, but do not insert invisible direction-control characters unless the output format requires them.
- When a source sentence is ambiguous, do not guess silently. Preserve the ambiguity where possible or flag the issue separately.

## Output

Return only the localized content when the user requests direct translation. For review-oriented tasks, separate the localized result from concise translator notes. Do not explain routine choices unless asked.
