# Surfaces: Packaging, Installing, and Maintaining a Skill

Read this file when you package a finished skill for one or more
surfaces, write install instructions, or plan updates.

One skill, many homes. The core is always the same folder —
`skill-name/SKILL.md`, plus optional `scripts/`, `references/`, and
`assets/`. Each surface below wraps that core differently. Design for
the lowest common denominator first (plain spec frontmatter, relative
references one level deep), then add surface-specific extras as
optional layers.

## 1. Paste-in chat (ChatGPT, Claude, Gemini chat)

For chat surfaces with no skill system, ship a single file the user can
paste into a new conversation — call it `PROMPT.md`.

- **Strip the frontmatter.** Chat models do not parse YAML metadata;
  turn `name` and `description` into a plain opening line instead,
  e.g. "You are using the Meeting Notes skill: use it when…".
- **Inline or summarise references.** There is no folder to load from,
  so paste in the reference content the workflow needs, or summarise it
  and say what was left out. Keep the total short enough to paste
  comfortably; cut examples before cutting rules.
- **Scripts cannot run.** Replace script steps with instructions the
  model can do itself, or tell the user to run the script locally and
  paste the result back.
- **Add conversation starters.** End with 3–4 example first messages
  the user can copy, e.g. "Here are my raw notes: … Turn them into the
  standard format." Starters teach the trigger phrases better than
  explanations do.
- **State limits honestly:** no automatic triggering, no file access,
  and the skill lasts only for that conversation (unless the user
  saves it in the product's custom-instructions or project feature).

> Note on custom GPTs: some recent sources claim OpenAI is retiring
> custom GPTs, but this is **unverified**. Check OpenAI's current help
> pages before targeting the GPT Store or telling users to build one.
> The safe, portable route is the paste-in `PROMPT.md`, which works in
> any chat product. (GPT Builder background:
> https://help.openai.com/en/articles/8554397-creating-and-editing-gpts)

## 2. `npx skills add` (the open skills CLI)

The Vercel `skills` CLI installs skills from a GitHub repo into many
different agents, and skills.sh is its public directory.

```bash
npx skills add owner/repo --skill skill-name   # one skill from a repo
npx skills add owner/repo --skill skill-name -g  # install globally (all projects)
npx skills find                                # search the directory
npx skills add owner/repo --list               # list skills in a repo first
```

- `-a agent` targets specific agents; `-y` skips confirmation prompts.
- Installs are recorded in `skills-lock.json` with the source commit
  and a content hash, so users can restore exactly the version they
  audited (see `security.md` on pinning).
- Skills land in a shared `.agents/skills/` folder, linked into each
  agent's own location — so one install can serve several tools.
- `skills use` runs a skill as a prompt without installing it, handy
  for a quick trial.
- skills.sh does not host files; your GitHub repo is the source of
  truth, and listings appear through install activity. Keep the repo
  tidy: a clear README is your storefront.

## 3. Claude Code plugin and marketplace

A plugin bundles skills (and optionally agents, hooks, MCP servers)
for Claude Code.

- Add `.claude-plugin/plugin.json` at the repo root. Only `name` is
  required; include `version`, because **the version gates updates** —
  users only receive a new release when the version changes.
- To run your own marketplace, add `.claude-plugin/marketplace.json`
  listing your plugins. Users then run:

```text
/plugin marketplace add owner/repo
/plugin install skill-name@marketplace-name
```

- Alternatives: share a zip of the plugin, or point Claude Code at a
  local folder with `--plugin-dir` while developing.
- Claude Code accepts extra frontmatter beyond the open spec (for
  example `when_to_use`, `disable-model-invocation`, `context: fork`).
  Add these only in the Claude-specific copy or accept that strict
  validators for other surfaces may reject unknown fields. Names must
  not contain the reserved words `anthropic` or `claude`.

## 4. Codex

- Skills live in `.agents/skills/` inside a repo (shared with the team)
  or `~/.agents/skills/` for one user across projects.
- Optional UI metadata goes in `agents/openai.yaml` inside the skill
  folder: `display_name`, `short_description`, `default_prompt`, and
  invocation policy. Setting `allow_implicit_invocation: false` means
  the skill only runs when the user asks for it by name — the Codex
  equivalent of Claude Code's `disable-model-invocation`. Use it for
  skills with side effects.
- Keep the core `SKILL.md` spec-clean; `openai.yaml` is an extra layer,
  not a replacement.

## 5. Cursor

- Cursor is one of the many agents the `skills` CLI can target, so
  `npx skills add owner/repo --skill skill-name` is the simplest route.
- The shared `.agents/skills/` convention is increasingly common across
  tools; where your Cursor version supports it, the same folder serves
  Cursor and other agents at once.
- If in doubt, manual copy (section 7) into the skills folder your
  Cursor version documents. Paths and support change quickly — verify
  against current Cursor docs before publishing install instructions,
  and date the instructions you ship.

## 6. Gemini CLI

- Workspace skills: `.gemini/skills/` or `.agents/skills/` in the
  project. User skills: `~/.gemini/skills/` or `~/.agents/skills/`.
- Prefer `.agents/skills/` when you want one copy shared with Codex
  and other tools; use `.gemini/skills/` for Gemini-only skills.
- The format is the same open standard — no Gemini-specific file is
  required. Gemini CLI also ships a built-in skill-creator for
  scaffolding.

## 7. Manual copy

The universal fallback, and the right choice for private or offline
use:

1. Copy the whole `skill-name/` folder into the agent's skills
   directory (project-level or user-level, per that tool's docs).
2. Keep the folder name identical to the `name` in the frontmatter —
   the spec requires them to match.
3. Restart or reload the agent if it does not pick up new skills live.
4. Test with one of your trigger phrases before relying on it.

Manual copy has no update mechanism, so note the version in the README
and tell users where to check for newer releases.

## 8. `.skill` zip package

- A `.skill` file is a zip of the skill folder, produced by Anthropic's
  packaging script (`scripts/package_skill.py` in the `skill-creator`
  skill). Some surfaces accept it as a one-file upload/install.
- Zip the folder itself (so unzipping gives `skill-name/SKILL.md`),
  not the loose contents.
- Treat a `.skill` file like any download: users should only install
  one from a source they trust, and ideally check it against the
  published repo version (see `security.md`).

## 9. What to include per surface

| Item | Paste-in chat | npx skills | Claude plugin | Codex | Cursor | Gemini CLI | Manual / .skill |
|---|---|---|---|---|---|---|---|
| `SKILL.md` (spec frontmatter) | rewritten as `PROMPT.md`, no frontmatter | yes | yes | yes | yes | yes | yes |
| `references/` | inlined or summarised | yes | yes | yes | yes | yes | yes |
| `scripts/` | no — replace with instructions | yes | yes | yes | yes | yes | yes |
| `assets/` | describe or link | yes | yes | yes | yes | yes | yes |
| `agents/openai.yaml` | no | optional | no | yes (UI metadata) | no | no | optional |
| `.claude-plugin/plugin.json` | no | no | yes | no | no | no | no |
| `.claude-plugin/marketplace.json` | no | no | if you run a marketplace | no | no | no | no |
| Conversation starters | yes | in README | in README | `default_prompt` | in README | in README | in README |
| README with install + permissions | short version in `PROMPT.md` | yes | yes | yes | yes | yes | yes |
| `skills-lock.json` | no | created by CLI | no | no | via CLI | no | no |

## 10. Description limits differ — warn, don't truncate silently

The description is the triggering contract, and each surface caps it
differently:

- Open spec: **1–1024 characters**.
- Claude Code: `description` + `when_to_use` together are truncated at
  **1536 characters** in the skill listing.
- Some chat surfaces are far stricter — around **200 characters** has
  been reported for claude.ai skill creation.
- Other surfaces' limits are not always documented and can change.

Practical rules:

- Aim for **≤ ~500 characters**, front-load the trigger keywords, and
  put the most important "use when…" phrases first, so truncation
  hurts least.
- When a skill targets a surface with a lower limit, **warn the user**
  and offer a shortened variant. Never silently cut the description —
  a truncated trigger phrase changes when the skill fires.
- Keep the full description in the repo README even if a surface needs
  a shorter one, so users can see the intended triggers.

## 11. Maintenance and versioning

- **Semantic versioning:** `MAJOR.MINOR.PATCH`. Patch = fixes that do
  not change behaviour; minor = new capability, same triggers; major =
  changed triggers, inputs, outputs, or permissions. Put the version
  in `metadata` in the frontmatter and in `plugin.json` where used.
- **Version gates updates:** on plugin surfaces, users only get a new
  release when the version number changes. Bump it on every release,
  even small ones — an unbumped fix never reaches anyone.
- **Changelog:** keep `CHANGELOG.md` with a dated entry per version:
  what changed, why, and — loudly — any new permission, network
  destination, or tool. Permission growth is a major-version event.
- **Re-run evals when the world changes:** a new model version, a new
  harness/agent release, or a description edit can all change
  triggering and output quality. Re-run your trigger set and output
  cases before releasing, and compare against the previous version's
  results, not just "it still works once".
- **Collect failures:** every real-world miss (didn't trigger,
  triggered wrongly, bad output) becomes a new eval case or a gotcha
  in `SKILL.md`. That loop is how a skill improves after release.
- **Deprecation and migration:** if you rename, split, or retire a
  skill, say so in the README and changelog, keep the old version
  installable (pinned) for a stated period, and give a short migration
  note: what replaces it, what users must change, and what happens to
  their existing installs. Never silently change what an existing name
  does.

## Sources

- Agent Skills specification (folder layout, frontmatter, limits):
  https://agentskills.io/specification
- `skills` CLI and skills.sh ecosystem:
  https://vercel.com/changelog/introducing-skills-the-open-agent-skills-ecosystem
  and https://www.genaibrief.com/tools/skills-sh-npx-skills-add/
- Claude Code plugins and marketplaces:
  https://code.claude.com/docs/en/plugins/publish
- Anthropic skills repository (`skill-creator`, `.skill` packaging):
  https://github.com/anthropics/skills
- Codex skill-creator summary (`agents/openai.yaml`, `.agents/skills`):
  https://explainx.ai/skills/openai/skills/skill-creator
- Gemini CLI skills (`.gemini/skills`, `.agents/skills`):
  https://geminiskill.org/how-to/how-to-create-gemini-skills
- Custom GPTs — verify current status before targeting:
  https://help.openai.com/en/articles/8554397-creating-and-editing-gpts
- Skill creation best practices and evaluating skills:
  https://agentskills.io/skill-creation/best-practices and
  https://agentskills.io/skill-creation/evaluating-skills
