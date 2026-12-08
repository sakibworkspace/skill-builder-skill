# Agent Skills Specification — Summary

A short, practical summary of the open Agent Skills standard.
Use it when you design, write, or validate a skill.

For the full official text, see Sources at the end.
If this summary and the official spec disagree, the official spec wins.

---

## 1. What a Skill Is

A skill is a folder with instructions that teach an agent one repeatable job.
The agent reads the skill only when the task matches. This saves context
and keeps behavior consistent.

Design for the lowest common denominator first (the open spec).
Add vendor extras only as optional adapters (Section 7).

---

## 2. Folder Structure

```text
skill-name/
  SKILL.md            # required: frontmatter + instructions
  scripts/            # optional: executable code
  references/         # optional: docs loaded on demand
  assets/             # optional: templates, images, data files
```

Rules:

- `SKILL.md` is required. The folder name must match the `name` field.
- `scripts/` — executable code. Make scripts self-contained, or document
  their dependencies clearly. Give helpful error messages.
  Scripts can run without being loaded into context.
- `references/` — extra documentation, loaded only when needed.
  Keep each file focused on one topic.
- `assets/` — templates, images, data files used in output.
- Other files are allowed, but keep the folder clean.
- Reference files with paths relative to the skill root.
- Keep references **one level deep** from `SKILL.md`.
  Do not chain: SKILL.md → reference A → reference B → reference C.
- In `SKILL.md`, say **when** to read each reference.
  Example: "Read `references/spec.md` before writing frontmatter."
- For a large reference file (over about 100–300 lines), add a table of
  contents at the top.

Minimal valid skill:

```text
my-skill/
  SKILL.md
```

---

## 3. Frontmatter Fields

`SKILL.md` starts with YAML frontmatter between `---` lines.
The spec defines only these 6 fields. Validators may reject unknown fields
in the core file. Put vendor extras in vendor files, not here (Section 7).

| Field | Required | Limits and rules |
|---|---|---|
| `name` | Yes | 1–64 characters. Lowercase letters, numbers, and hyphens only. No leading hyphen, no trailing hyphen, no consecutive hyphens (`--`). Must match the parent folder name. |
| `description` | Yes | 1–1024 characters, non-empty. Say what the skill does and when to use it. Include trigger keywords users actually type. See Section 5. |
| `license` | No | Short license name (for example `MIT`), or the name of a bundled license file. |
| `compatibility` | No | 1–500 characters. Use only if the skill has specific environment needs: a product, packages, network access, operating system. Omit it if there is nothing special. |
| `metadata` | No | A map of string keys to string values (for example `author`, `version`). Use unique, specific keys to avoid collisions. All values must be strings. |
| `allowed-tools` | No | Space-separated list of pre-approved tools. **Experimental.** Support varies by platform. Use least privilege: list only tools the job truly needs. |

### Example

```yaml
---
name: weekly-post-writer
description: Use this skill when the user wants a weekly social post drafted from rough notes, asks to turn notes into a post, or shares bullet points for a post. Do not use for ads, scripts, or long articles.
license: MIT
metadata:
  author: example-author
  version: "1.0.0"
---
```

Notes:

- Quote version numbers (`"1.0.0"`) so YAML keeps them as strings.
- Do not put secrets, tokens, or private data in frontmatter or anywhere
  in the skill.
- Some platforms ban reserved words in `name` (for example `anthropic`,
  `claude` on Claude surfaces) and ban XML tags. Avoid both for portability.

---

## 4. Progressive Disclosure and Budgets

Skills load in three levels. This is the core cost idea of the standard.

| Level | What loads | When | Budget |
|---|---|---|---|
| 1. Metadata | `name` + `description` | Always, for every installed skill | About 100 tokens per skill |
| 2. Instructions | `SKILL.md` body | When the skill activates | Under 500 lines and under about 5,000 tokens (recommended) |
| 3. Resources | `references/`, `assets/`, `scripts/` | Only when needed | No fixed budget; keep focused |

Why budgets matter:

- Every description taxes every session, even when the skill never runs.
  A long catalog of skills has a real token cost. Audit the total.
- A huge body slows activation and buries key instructions.
  Move detail to `references/` and point to it.
- Scripts can execute without loading their code into context.
  Prefer a script for deterministic, repetitive work.

Body writing guidance (no strict format is required):

- Step-by-step instructions in imperative form ("Read X. Then write Y.").
- Input and output examples.
- Edge cases and a gotchas section. Gotchas are high-signal; keep them
  in `SKILL.md`, not buried in references.
- An explicit output template when format matters.
- Defaults, not menus of options. Pick the best default; mention the
  alternative in one line.
- Explain why, instead of shouting ALWAYS / NEVER. Reasons generalize;
  caps-lock rules break on new cases.
- Add what the agent lacks; omit what it already knows.
- One coherent job per skill. Skills should compose, not overlap.
- Calibrate control: exact sequence for fragile steps, freedom plus
  reasoning for judgment tasks.

---

## 5. Description Writing Rules

The description is a triggering contract. It is the only text the agent
sees before deciding to load the skill. Write it for that decision.

### Rules

1. **Start imperative:** "Use this skill when..."
2. **Describe user intent, not implementation.**
   Good: "when the user wants a post drafted from notes."
   Weak: "runs a Python script that formats text."
3. **Front-load trigger keywords.** Put the most important words early.
   Some surfaces truncate long descriptions in listings.
4. **Be pushy.** Agents under-trigger. List the contexts, including cases
   where the user does not name the domain.
   Example: "...or shares rough bullet points and asks for a draft."
5. **Use words users actually type.** Include real phrases from the
   interview, in the user's language if they trigger in that language.
6. **Add near-miss boundaries** when confusion is likely:
   "Do not use for ads or long articles."
7. **Third person, plain language.** No marketing fluff.
8. **Length:** spec maximum is 1024 characters. Target about 500
   characters or less when possible, for portability. Some chat surfaces
   have far lower limits (for example, about 200 characters has been
   reported for one chat skill-creation surface). Warn the user when a
   description exceeds their target surface limit.
9. **One skill, one job.** If the description needs "and also" three times,
   split the skill.

### Weak vs strong

Weak:

```yaml
description: Helps with writing.
```

Problems: no trigger, no intent, fires on everything or nothing.

Strong:

```yaml
description: Use this skill when the user wants a weekly social post drafted from rough notes, asks to turn bullet points into a post, or wants a post rewritten in a friendly tone. Do not use for ads, video scripts, or long-form articles.
```

Why it works: imperative start, user intent, real trigger phrases,
near-miss boundary, short enough to survive truncation.

### Trigger testing note

A perfect description still may not trigger on simple one-step tasks;
agents often just do those directly. Test with substantive, realistic
requests. Use near-misses as negative tests — obviously unrelated
requests test nothing. See the eval guide for the full method
(about 20 queries, should-trigger + should-not, repeated runs).

---

## 6. Naming

- `name`: lowercase letters, numbers, hyphens; 1–64 characters;
  must match the folder name.
- Prefer a clear noun or gerund form: `weekly-post-writer`,
  `reviewing-pull-requests`, `pdf-form-filler`.
- Avoid reserved vendor words (`anthropic`, `claude`) for portability.
- Avoid names that collide with well-known skills on the target surface.
  A distinct name prevents trigger and install collisions.
- No XML tags in name or description.

---

## 7. Vendor Extensions — Keep Out of the Core

Platforms add their own fields and files. They are useful on that platform
and harmful if baked into the portable core: validators may reject them,
and other platforms ignore or misread them.

Rule: **core `SKILL.md` uses only the 6 spec fields.**
Emit vendor extras as separate optional adapter files, clearly labelled.

### Claude Code extensions (avoid in core)

| Extension | What it does | Portable alternative |
|---|---|---|
| `when_to_use` | Extra trigger text. On Claude, `description` + `when_to_use` are combined and truncated at 1536 characters in listings. | Put trigger text in `description` itself, front-loaded, about 500 characters target. |
| `disable-model-invocation` | Skill runs only when the user invokes it by name. | State invocation preference in docs; use the platform adapter if the user needs it. |
| `context: fork` | Runs the skill in a forked / subagent context. | Write instructions that work in the main context; add fork only as a Claude adapter. |

Other Claude-specific frontmatter (model, agent, hooks, paths, shell,
and similar) follows the same rule: adapter only, never core.

### Codex extension (optional adapter)

Codex reads UI / invocation metadata from a separate file:

```text
skill-name/
  SKILL.md
  agents/
    openai.yaml     # optional Codex adapter
```

`agents/openai.yaml` can carry fields such as `display_name`,
`short_description`, `default_prompt`, and invocation policy
(for example `allow_implicit_invocation: false`, which is similar to
Claude's `disable-model-invocation`).

Treat it as an optional adapter:

- Generate it only when the user targets Codex.
- Keep `SKILL.md` complete without it.
- Keep its short description consistent with the core `description`.

### Other surfaces

- Gemini CLI and several agents share `.agents/skills/` or use their own
  skills folder (for example `.gemini/skills/`). The folder format is the
  same open format; only install paths differ.
- Chat-only surfaces (ChatGPT, Claude chat, Gemini chat) may have no
  filesystem. Provide a paste-in single-file prompt version: frontmatter
  stripped, key references inlined or summarized.
- Description length limits differ by surface. Always check the target
  surface and warn if the description is too long for it.

### Adapter checklist

- [ ] Core skill works with all adapter files deleted.
- [ ] Each adapter is labelled with its platform.
- [ ] No adapter changes the skill's meaning, only its platform behavior.
- [ ] README states which files are core and which are adapters.

---

## 8. Scripts, References, Assets — When to Use Each

| Need | Use | Notes |
|---|---|---|
| Deterministic, repetitive steps | `scripts/` | Self-contained, pinned dependencies, helpful errors, no surprise network calls. Signal: every test run reinvented the same helper. |
| Long detail, tables, checklists | `references/` | One topic per file, one level deep, say when to read it. |
| Templates, example files, images | `assets/` | Output templates the agent copies and fills. |
| Judgment that varies by case | `SKILL.md` instructions | Give principles, defaults, examples, gotchas. |

Security notes:

- A skill is code-like: instructions steer tool use, scripts run with the
  agent's permissions, auto-trigger loads instructions the user did not
  ask for in that moment.
- Contents must match the stated purpose ("lack of surprise").
- No secrets in the skill. No fetch-and-follow remote instructions.
  Pin versions and commits for dependencies.
- `allowed-tools`: least privilege only.
- Tell consumers to install only from trusted sources and audit bundled
  files, dependencies, and external connections.

---

## 9. Validation Checklist

Run this before packaging or publishing. Fix errors; do not ship around them.

### Structure

- [ ] Folder name matches `name` exactly.
- [ ] `SKILL.md` exists at the folder root.
- [ ] References are relative paths, one level deep from `SKILL.md`.
- [ ] Every referenced file exists. No broken links.
- [ ] Large references (over about 100–300 lines) have a table of contents.
- [ ] `SKILL.md` says when to read each reference.

### Frontmatter

- [ ] YAML parses without error.
- [ ] Only the 6 spec fields in core: `name`, `description`, `license`,
      `compatibility`, `metadata`, `allowed-tools`.
- [ ] `name`: 1–64 chars, lowercase / numbers / hyphens, no leading,
      trailing, or consecutive hyphens.
- [ ] `description`: non-empty, 1024 characters maximum,
      about 500 or less if possible.
- [ ] `compatibility` (if present): 1–500 characters, truly needed.
- [ ] `metadata` values are all strings; version is quoted.
- [ ] `allowed-tools` (if present): least privilege, tools truly needed.
- [ ] No vendor fields in core (`when_to_use`,
      `disable-model-invocation`, `context: fork`, etc.).
- [ ] No reserved words, no XML tags, no secrets.

### Description quality

- [ ] Starts with "Use this skill when..." (imperative).
- [ ] Describes user intent, not implementation.
- [ ] Trigger keywords front-loaded; real user phrases included.
- [ ] Pushy enough: covers cases where the user does not name the domain.
- [ ] Near-miss boundary included if confusion is likely.
- [ ] Fits the target surface limit; user warned if it does not.

### Body and budgets

- [ ] Body under 500 lines and about 5,000 tokens.
- [ ] Metadata cost about 100 tokens; catalog total considered.
- [ ] Step-by-step instructions, examples, edge cases, gotchas present.
- [ ] Output template present if format matters.
- [ ] Defaults chosen; no pointless option menus.
- [ ] Explains why, not only ALWAYS / NEVER.

### Scripts and safety

- [ ] Scripts self-contained or dependencies documented and pinned.
- [ ] Helpful error messages; no surprise network calls.
- [ ] Permission inventory written down: files, network, credentials, tools.
- [ ] No secrets, no remote instruction fetching.
- [ ] Contents match stated purpose.

### Adapters (only if targeting that platform)

- [ ] Codex `agents/openai.yaml` consistent with core description.
- [ ] Claude extras kept out of core or clearly labelled as adapter.
- [ ] Paste-in chat version tested if chat is a target surface.
- [ ] Core skill still works with adapters removed.

### Tooling

- Reference validator: `skills-ref validate <skill-dir>`
  (also `read-properties` for JSON, `to-prompt` for an
  `<available_skills>` XML block). It is a demonstration reference
  library, not a production tool; install from its repository checkout.
- Ship or use a simple local validator for portability, and use
  `skills-ref` as a cross-check when available.

---

## 10. Distribution Notes (Brief)

- GitHub repository as source of truth, with license and version.
- Manual copy into the agent's skills folder.
- `npx skills add owner/repo --skill <name>` via the Vercel `skills` CLI
  and the skills.sh directory. Shared `.agents/skills/` convention with
  per-agent links.
- Claude Code plugins / marketplaces bundle skills with a
  `.claude-plugin/plugin.json` manifest; version gates updates.
- Zip packaging (for example Anthropic `.skill` files) for single-file sharing.
- Paste-in prompt file for chat-only surfaces.

Always disclose permissions in the README: what files, network, tools,
and credentials the skill needs, and what it never does.

---

## 11. Sources

- Agent Skills specification: https://agentskills.io/specification
- Best practices: https://agentskills.io/skill-creation/best-practices
- Optimizing descriptions: https://agentskills.io/skill-creation/optimizing-descriptions
- Evaluating skills: https://agentskills.io/skill-creation/evaluating-skills
- Reference validator (`skills-ref`): https://github.com/agentskills/agentskills/tree/main/skills-ref
- Anthropic skills repository: https://github.com/anthropics/skills
- Anthropic skill-creator: https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md
- Claude Code plugins: https://code.claude.com/docs/en/plugins/publish
- Vercel skills ecosystem: https://vercel.com/changelog/introducing-skills-the-open-agent-skills-ecosystem

Note: platform limits and extensions change over time. Check the official
spec and the target platform docs before publishing claims about limits.
