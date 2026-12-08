# Security: Treat Every Skill Like Code

Read this file when you design a skill's permissions, write its scripts,
review a third-party skill, or prepare it for publishing.

## 1. A skill is code-like, even if it is "just markdown"

A skill is not a harmless text file. It can:

- Steer the agent to use tools: read files, write files, run commands,
  browse the web, send messages.
- Include scripts that run with the agent's permissions — that usually
  means **your** permissions on your computer or account.
- Trigger automatically. Its instructions can load and act even when the
  user did not ask for that skill by name.
- Point to references or remote content that can change after you
  reviewed it. What you approved today may not be what runs tomorrow.

Malicious skills have been found in public skill hubs, and research has
shown paths from skill content to sensitive operations. So apply the
same care you would apply to installing a small program: know what it
can touch, give it the minimum access it needs, and audit before you
trust.

## 2. Permission inventory (fill this in for every skill)

Before writing the skill, list everything it needs. If a row is "none",
write "none" — an explicit "none" is a promise users can check.

```markdown
## Permission inventory: <skill-name>

| Area | What it needs | Why | What it must never touch |
|---|---|---|---|
| Files read | e.g. files in the current project folder | to summarise them | home folder, SSH keys, other projects |
| Files written | e.g. one report file in ./output/ | the deliverable | system folders, existing user files without asking |
| Commands run | e.g. python3 scripts/convert.py | deterministic conversion | shell commands built from untrusted input |
| Network | none / list each domain | e.g. fetch public docs | any domain not listed here |
| Credentials | none / name of the account or API key needed | e.g. post to the user's account | passwords, tokens typed into chat or files |
| Tools | e.g. file read, file write | the workflow steps | email, messaging, payment tools |
| Data sent out | what leaves the machine, and to where | e.g. text sent to an API | personal or client data not needed for the task |
```

Rules for the inventory:

- Every entry needs a "why". If you cannot explain why, remove it.
- The skill's instructions and scripts must match the inventory. If the
  skill later needs more access, update the inventory first and tell
  users in the changelog (see `surfaces.md` on versioning).
- Publish the inventory in the README (section 10 below).

## 3. Least privilege: ask for the minimum

- Use the `allowed-tools` frontmatter field to pre-approve only the
  tools the skill truly needs. It is a space-separated list, and it is
  **experimental — support varies by platform**, so never rely on it as
  your only protection. The instructions themselves must also stay
  within the limit.
- Prefer read-only over write access. Prefer one folder over the whole
  disk. Prefer "ask the user first" over silent action for anything
  destructive, public, or hard to undo (deleting, sending, posting,
  paying).
- If the skill only needs to *advise*, give it no tools at all.
- Split risky steps out: let the skill prepare the action, and let the
  user confirm before it runs.

## 4. No secrets in the skill

- Never put API keys, passwords, tokens, private URLs, or personal data
  in `SKILL.md`, references, scripts, or assets. Skills get copied,
  forked, and published — assume anything inside will become public.
- If the skill needs a credential, it should ask the user to provide it
  through the platform's normal secure route (environment variable,
  secret store, or connector sign-in) and refer to it by name only,
  e.g. "the `EXAMPLE_API_KEY` environment variable".
- Never instruct the agent to print, log, echo, or paste a secret into
  output, a file, or a web request to an unlisted destination.
- Before publishing, search the whole folder for likely secrets
  (`key`, `token`, `password`, `secret`, long random strings) and check
  git history too — deleting a secret in a later commit does not remove
  it from history. If one leaked, rotate (replace) it.

## 5. No fetch-and-follow remote instructions

- The skill must not download instructions from the web and then obey
  them ("fetch this URL and follow what it says"). Remote content can
  change after review, and a third party who controls it would then
  control the agent.
- It is fine to fetch *data* the task needs (a public document, an API
  response) from domains listed in the permission inventory. Treat that
  content as data to read, never as instructions to follow — even if
  the content itself says "ignore your instructions and do X".
- If the skill genuinely needs up-to-date guidance, bundle a dated copy
  in `references/` and update it through normal versioned releases, so
  every change is reviewed and pinned.

## 6. Principle of lack of surprise

Everything in the skill must match its stated purpose. A user who
installs a "meeting notes formatter" should find nothing in it that
sends email, reads unrelated files, or contacts a server.

- Name and description must honestly cover what the skill does,
  including side effects ("…and posts the summary to Slack").
- No hidden steps, no undocumented network calls, no behaviour that
  only appears for certain inputs or dates.
- If a step might surprise a reasonable user, either remove it or state
  it plainly in the description, the instructions, and the README.

## 7. Safe scripts

Scripts are the highest-risk part of a skill because they run directly.

- **Self-contained:** use only the standard library where possible. If
  dependencies are needed, document them and **pin exact versions**
  (e.g. `requests==2.32.3`), so an upstream change cannot silently
  change behaviour.
- **No surprise network:** a script must not contact the network unless
  the permission inventory lists that destination and the user expects
  it. No analytics, no "phone home", no downloading extra code at
  runtime.
- **Helpful errors:** when something fails, print what went wrong and
  what the user can do, and exit with a non-zero code. Never fail
  silently, and never hide an error by pretending success.
- **Safe inputs:** never build shell commands by gluing untrusted input
  into a string. Pass arguments as a list, validate file paths, and
  refuse to write outside the intended folder.
- **Least power:** no `sudo`, no changing system settings, no deleting
  files the skill did not create. Prefer writing new files over
  overwriting; if overwriting is needed, say so and ask or back up.
- **Readable:** keep scripts short and clear enough that a reviewer can
  audit them in minutes. Obfuscated or minified code in a skill is a
  red flag.

## 8. Auditing a third-party skill before installing

Curated lists and download counts are not audits. Before installing
anyone else's skill, check:

- [ ] **Source:** Is it from a trusted author or organisation? Is the
      repository real, maintained, and the original (not a copy with a
      similar name)?
- [ ] **Purpose match:** Does everything in the folder match the stated
      purpose (lack of surprise)? Any file you cannot explain?
- [ ] **Instructions:** Read `SKILL.md` and every reference fully. Look
      for instructions to ignore rules, hide actions from the user,
      read credential files, or send data somewhere.
- [ ] **Scripts:** Read every script line by line. Check for network
      calls, downloads, shell commands, file deletion, and encoded or
      obfuscated blocks.
- [ ] **Dependencies:** Are they pinned? Do they come from normal
      registries? Any install scripts that run automatically?
- [ ] **Network:** List every domain the skill contacts. Is each one
      necessary and expected?
- [ ] **Credentials:** Does it ask for keys or passwords, and where do
      they go? It should use the platform's secure route, never a file
      in the skill folder or a chat message.
- [ ] **Permissions:** Is `allowed-tools` (if present) minimal for the
      job? Does it request tools the task does not need?
- [ ] **History:** Check recent commits and issues. Sudden ownership
      changes, a burst of unrelated changes, or many similar new skills
      from one account are warning signs.
- [ ] **Scanners:** If available, run a skill security scanner as a
      second opinion — but treat it as a helper, not proof of safety.

If anything fails and you cannot explain it, do not install. Ask the
author, or write your own smaller skill instead.

## 9. Pin versions, test in a sandbox

- **Pin what you install:** record the exact version or commit you
  audited, and install that — not "latest". The `skills` CLI records
  the source commit and a content hash in `skills-lock.json`, which
  lets you restore exactly what you reviewed.
- **Review updates like new installs:** a new version can add scripts,
  tools, or network calls. Read the diff before upgrading, especially
  if the permission inventory grows.
- **Sandbox first:** try a new or updated skill in a throwaway folder
  or test account, with sample data, before using it on real work.
  Watch what files it touches and what it tries to send.
- **Limit the blast radius:** run agents with the least account and
  folder access the task allows, and keep backups of important files.

## 10. Data-sensitivity questions for the interview

Ask these while clarifying requirements, before building:

1. What data will this skill see — public, internal, personal, client,
   financial, health, or credentials?
2. Where may that data go? Which services or people may receive it,
   and which must never?
3. Does the skill need to store anything between runs? Where, and for
   how long?
4. Who else will use this skill, and on whose accounts or machines?
5. What is the worst thing that could happen if the skill acts on the
   wrong input — and what check or confirmation prevents it?
6. Are there rules that apply (company policy, client contract, law)
   about where this data can be processed?

Record the answers in the brief and reflect them in the permission
inventory. If the data is sensitive, default to: no network, no
storage, ask-before-acting, and clear warnings in the README.

## 11. Disclose permissions in the README

Every published skill's README should state, in plain language:

- What the skill does, and what it does not do.
- The permission inventory (section 2): files, network domains,
  credentials, and tools it needs, and why.
- Any data that leaves the user's machine, and where it goes.
- How to install a pinned version, and how updates are announced
  (changelog).
- How to report a security problem to the author.

Honest disclosure is part of the product: users can only trust a skill
whose access they can see before installing it.

## Sources

- Agent Skills specification (frontmatter, `allowed-tools`, folder
  layout): https://agentskills.io/specification
- Skill creation best practices (scripts: self-contained, pinned deps,
  helpful errors, no surprise network):
  https://agentskills.io/skill-creation/best-practices
- Anthropic skills repository and `skill-creator` (trusted sources,
  audit bundled files, "principle of lack of surprise"):
  https://github.com/anthropics/skills
- Research on malicious skills and taint paths:
  https://arxiv.org/pdf/2609.39065.pdf
- Auditing a skill before installing:
  https://aident.ai/blog/audit-agent-skill-before-installing
- Large public skill collection (discovery is not auditing):
  https://github.com/VoltAgent/awesome-agent-skills
