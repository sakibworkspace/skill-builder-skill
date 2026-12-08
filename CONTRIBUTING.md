# Contributing to Skill Builder

Thank you for helping make skill creation clearer, safer, and more
accessible for everyone — coders and non-coders, in every language.

## Ways to contribute

- **Interview improvements** — better questions, ordering, or
  multiple-choice forks, with a reason tied to a real session.
- **Domain templates** — starting points for writing, data,
  research, support, education, business operations, and other
  non-coding domains.
- **Translations** — interview prompts and trigger phrases in your
  language. Users trigger skills in the language they speak.
- **Eval cases** — trigger queries (especially near-misses) and
  output test cases for Skill Builder itself.
- **Examples** — a finished skill built with Skill Builder, showing
  the interview, confirmation gate, and result.
- **Surface notes** — verified install/packaging details for a
  specific AI tool, with a source link and date checked.

## Ground rules

1. **The hard gate is non-negotiable.** No building before the
   brief is confirmed; step by step, one step at a time.
2. **No sycophancy.** Changes must not weaken honest pushback,
   honest eval reporting, or challenge of weak requirements.
3. **Keep `SKILL.md` under 500 lines.** Move detail into
   `references/` and point to it.
4. **Mirror process changes in `PROMPT.md`.** The paste-in version
   must never drift from the skill version.
5. **No invented facts.** Claims about tools, limits, or research
   need a source link. Mark unverified claims as unverified.
6. **Security first.** Least privilege, no secrets, no
   fetch-and-follow instructions, permissions disclosed.
7. **Beginner-friendly, plain language.** Explain jargon once.
   If a non-coder cannot follow it, simplify it.

## Making a change

1. Open an issue describing the problem and your proposed change,
   or go straight to a pull request for small fixes.
2. Keep each pull request to one change-set.
3. If you change the process, update `SKILL.md`, `PROMPT.md`, and
   the README process overview together.
4. Add or update eval cases when behaviour changes, and say how
   you tested.
5. Bump the version in `SKILL.md` metadata and
   `.claude-plugin/plugin.json`, and add a `CHANGELOG.md` entry.

## Review

Maintainers review for the ground rules above, clarity, and honest
evidence. Disagreement is welcome and expected — bring reasons.
