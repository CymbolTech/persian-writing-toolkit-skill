# Persian Writing Toolkit

**Natural, idiomatic and context-aware Persian for AI agents.**

Persian Writing Toolkit is an open collection of Agent Skills for writing, localizing, editing and reviewing Persian text. It targets Iranian Persian (`fa-IR`) by default and is designed to work across compatible AI-agent environments.

> Core principle: write Persian as Persian—not as English sentence structures with Persian words.

## Skills

| Skill | Purpose |
|---|---|
| `persian-native-writer` | Write original Persian from a brief, outline or set of facts. |
| `persian-localization` | Localize source content into natural Persian while preserving intent and constraints. |
| `persian-editorial-review` | Diagnose and improve existing Persian without changing its meaning or voice unnecessarily. |
| `persian-product-copywriting` | Write product, SaaS, UX and marketing copy that is specific rather than formulaic. |

The repository-level [`references/`](references/) directory is the canonical editorial guidance. Each skill also bundles its own copies under `skills/<skill-name>/references/`, so any one skill can be installed independently without depending on files outside its folder.

## Install

The repository follows the open [Agent Skills](https://agentskills.io/specification) format. Each skill is a directory containing a `SKILL.md` file and optional references.

After this repository is published, install an individual skill with:

```bash
npx skills add https://github.com/CymbolTech/persian-writing-toolkit-skill \
  --skill persian-editorial-review \
  --agent codex
```

Replace `codex` with another supported agent, or omit `--agent` to use the installer’s interactive selection. To install a different skill, replace the skill name with one of the names in the table above.

For local testing before publication:

```bash
npx skills add ./persian-writing-toolkit-skill \
  --skill persian-editorial-review \
  --agent codex
```

Check the current [skills CLI documentation](https://skills.sh/docs) for supported agents and installation options.

## Language scope

- Default locale: contemporary standard Iranian Persian (`fa-IR`).
- This project does not treat Dari or Tajik as interchangeable with Iranian Persian.
- Register is task-dependent: formal, professional, conversational, technical, literary or another explicitly requested voice.
- The toolkit does not force every text to sound casual, short, promotional or alike.

## Design principles

1. **Meaning before style.** Preserve facts, intent, nuance, uncertainty and commitments.
2. **Native syntax.** Do not carry English syntax into Persian when Persian would naturally organize the thought differently.
3. **Specificity over slogans.** Prefer concrete product behavior and useful detail to generic claims.
4. **Register follows context.** Professional Persian can be formal without becoming bureaucratic.
5. **Edit with restraint.** Do not rewrite a good sentence just to make it sound different.
6. **No fake AI detection.** A style issue is not proof that a model wrote the text. Review observable language, not authorship.
7. **Typography serves readability.** Apply Persian orthography consistently without turning the output into a mechanical formatting exercise.

## Repository layout

```text
persian-writing-toolkit/
├── README.md
├── skills/
│   ├── persian-native-writer/SKILL.md
│   ├── persian-localization/SKILL.md
│   ├── persian-editorial-review/SKILL.md
│   └── persian-product-copywriting/SKILL.md
├── references/
│   ├── language-profile.md
│   ├── anti-patterns.md
│   └── editorial-checklist.md
├── examples/
│   └── before-and-after.md
├── evals/
│   ├── test-cases.jsonl
│   └── evaluation-rubric.md
└── scripts/
    └── validate.py
```

## Evaluate before claiming quality

The examples and evaluation cases are an initial seed set, not a validated benchmark. Before calling a release production-ready:

- Add varied samples from real writing contexts, with permission where needed.
- Ask multiple native Persian editors to rate outputs independently.
- Compare the same model and task with and without each skill.
- Track meaning preservation separately from fluency and style.
- Include negative cases where formal, technical or deliberately colloquial Persian is correct.
- Record model, date, prompt, skill version and evaluation results.

See [`evals/evaluation-rubric.md`](evals/evaluation-rubric.md).

## Contributing

Contributions should include the context in which a rule applies, a counterexample where useful, and at least one test case. Avoid universal rules based on one editor’s personal preference. Do not add private customer content or copyrighted copy without permission.

## Project status

**Pre-release / experimental.** The first version establishes the structure and initial editorial principles. The rules and examples need review by native Persian editors and evaluation across multiple models before a stable public release.

## License

License is intentionally unset in this starter package. Choose and add a license before public release; see the project setup notes shared with the maintainer.
