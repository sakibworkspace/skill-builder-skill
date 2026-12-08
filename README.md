# Skill Builder

**Create an AI skill the right way: interviewed step by step,
confirmed before building, tested before shipping — in any AI,
in any language.**

Most skill creators start writing immediately. Skill Builder
starts by understanding. It interviews you **one question at a
time** until the requirement is completely clear, shows you a
confirmation summary, and only builds after you say yes. Then it
designs, writes, tests with evals, and packages your skill for
every surface: a portable `SKILL.md` folder, a Claude plugin, and
a single paste-in prompt for ChatGPT, Claude, or Gemini chat.

It also will not flatter you. If your requirement is weak, vague,
or would make the skill worse, Skill Builder pushes back —
respectfully, with reasons and a better alternative. Your informed
decision still wins; it just makes sure the decision is informed.

## Use it in 10 seconds (any AI chat)

1. Open [PROMPT.md](PROMPT.md) and copy everything below the line.
2. Paste it into ChatGPT, Claude, Gemini, or any AI chat.
3. Tell it what skill you want. Answer its questions one at a time.

No install, no account, no coding needed.

## Install as a skill (coding agents)

```bash
npx skills add sakibworkspace/skill-builder-skill
```

Or copy the `skills/skill-builder/` folder into your agent's skills
directory (Claude Code, Codex, Cursor, Gemini CLI, Copilot and
other Agent Skills-compatible tools). Claude Code users can also
add this repo as a plugin marketplace:

```
/plugin marketplace add sakibworkspace/skill-builder-skill
/plugin install skill-builder@skill-builder-skill
```

Then just ask: *"Create a skill for …"* or *"Turn this workflow
into a skill."*

## How it works

0. **Triage** — Is a skill even the right tool? One-off task,
   always-on rule, or connector need? It says so instead of
   building the wrong thing. Checks existing skills first.
1. **Gated interview** — One question per message, multiple-choice
   when you are fuzzy, only questions that change the build.
   A visible ledger tracks confirmed / assumed / unresolved /
   decisions. It keeps asking until everything is clear.
2. **Readiness gate** — Purpose, triggers *and* near-misses,
   inputs, output with a concrete example, non-goals, permissions,
   surfaces, success criteria. Then a confirmation summary and an
   explicit *"Confirm and I'll build it?"* — and it waits.
3. **Design checkpoint** — Name, description, scope, structure,
   permissions inventory. Sign-off before writing.
4. **Write** — Spec-correct `SKILL.md` under 500 lines: procedures,
   defaults, gotchas, output template, worked example, security
   rules (least privilege, no secrets, no hidden behaviour).
5. **Validate + evals** — Trigger tests (should-fire and near-miss
   should-not-fire) and output tests, with vs without the skill.
   Results reported honestly, failures included.
6. **Review** — Skill, eval results, risks, open assumptions,
   walked through with you.
7. **Package** — Skill folder, paste-in `PROMPT.md`, Claude plugin,
   Codex metadata, install instructions with permissions disclosed.
8. **Publish + maintain** — Versioning, changelog, re-testing when
   models change, failures collected into gotchas and evals.

## Why not the existing skill creators?

Honest comparison, based on research into the leading options:

| | Skill Builder | Anthropic skill-creator | Superpowers writing-skills | BMAD Toolsmith |
|---|---|---|---|---|
| One-question gated interview until fully clear | **Yes — core design** | Checklist interview | In brainstorming skill, coding-focused | Gap-filling questions |
| Hard gate: no building before you confirm | **Yes** | Confirm intent | Yes (design approval) | Yes (plan approval) |
| Pushes back instead of pleasing you | **Yes — explicit rule** | Principle of lack of surprise | Anti-rationalization | Review lenses |
| Beginner / non-coder friendly | **Yes** | Heavy (Python, subagents) | Coding-agent audience | Needs BMAD setup |
| Any language | **Yes** | English-centric | English-centric | English-centric |
| Paste into any chat (ChatGPT/Gemini/Claude) | **Yes — PROMPT.md** | No | No | No |
| Evals (trigger + output, with/without) | Yes, guided + manual protocol | **Best in class** (benchmarks, viewer) | TDD pressure tests | Trial run + trigger eval |
| Packages for every surface | **Yes** | `.skill` + marketplace | Multi-harness plugins | BMAD modules |

Anthropic's skill-creator remains the benchmark for eval depth, and
Skill Builder reuses its proven eval recipes with attribution. The
difference is the front door: a guided, gated, multilingual
interview anyone can use, on any AI, before a single file is written.

## Repository structure

```
skill-builder-skill/
  PROMPT.md                  # paste-in version for any AI chat
  skills/skill-builder/
    SKILL.md                 # the meta-skill (gated interview + pipeline)
    references/              # interview playbook, spec cheatsheet,
                             # description guide, eval guide,
                             # security + quality checklists, surfaces
    assets/                  # templates for the skills it builds
    scripts/                 # validator (stdlib Python)
    evals/                   # tests for Skill Builder itself
  .claude-plugin/            # Claude Code plugin + marketplace
  examples/                  # finished skills built with it
```

## Examples

See [examples/](examples/) for complete sessions: the interview,
the confirmation gate, and the finished skill — including a
non-coding skill and a non-English interview.

## Security

A skill steers tool use like code. Skill Builder applies least
privilege, forbids secrets and fetch-and-follow instructions in
the skills it creates, inventories permissions before writing,
and discloses them in the README it generates. Audit any skill —
including this one — before installing it, and pin versions.

## Contributing

Method improvements, domain templates, translations, and eval
cases are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).
Ground rules: keep `SKILL.md` under 500 lines, mirror process
changes in `PROMPT.md`, no invented facts, and the hard gate and
no-sycophancy rules are not negotiable.

## License

MIT — see [LICENSE](LICENSE).

Made by **Mi Sakib** — graphic design, video editing, and social
media content. Built after deep research into existing skill
creators, the Agent Skills standard, and eval best practices.
