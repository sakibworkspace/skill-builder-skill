# Writing Quality — Best Practices for Writing Skills

Use this file when drafting or reviewing a skill. A good skill adds what the
agent does not already know, in the smallest form that still works reliably.

## 1. Ground the skill in real expertise, not generalities

A skill written from what a language model already "knows in general" adds
almost nothing. It repeats common advice the agent would give anyway.

Ground it instead in real material:

- A task the user actually did by hand: the steps that worked, the order,
  the corrections they made, the exact input and output formats.
- Real artifacts: runbooks, schemas, templates, review comments, checklists,
  past good outputs, and past failures.
- Specific facts: names, file paths, limits, thresholds, tools, versions,
  house rules, and the reasons behind them.

How to get this material:

- Ask: "Show me one real example of this done well." and "Show me one that
  went wrong. What went wrong?"
- Ask what the user always has to correct when an AI does this task. Those
  corrections are the most valuable lines in the skill.
- If no artifact exists, do the task once together, then write the skill from
  what actually happened — not from what should happen in theory.

Test: if you delete the skill, would the agent do the task almost as well?
If yes, the skill is too general. Add the specific knowledge, or do not
make a skill at all.

## 2. One coherent unit: one job, and it composes

- One skill should do one job well. "Write release notes" is a job.
  "Handle all marketing" is not.
- If a skill needs two unrelated trigger descriptions, it is probably two
  skills.
- A skill should compose with others: it should not assume it is the only
  skill loaded, and it should hand off cleanly (clear inputs, clear outputs)
  instead of swallowing neighbouring jobs.
- State the boundaries: what this skill does **not** do, and which skill or
  process handles that instead. Boundaries prevent wrong triggers and
  duplicated work.

## 3. Give defaults, not menus

Menus ("you could use A, B, or C") push the decision back onto the agent,
which then chooses inconsistently. Give one good default and say when to
deviate.

Weak:

> You can format the report as a table, a list, or prose, depending on
> what seems best.

Strong:

> Format the report as a table by default, because readers compare rows.
> Use prose only when there are fewer than three items.

The same rule applies to tools, file formats, tone, length, and order of
steps: pick the default, name the exception, give the reason.

## 4. Explain why, instead of shouting ALWAYS / NEVER

Capitalised commands ("ALWAYS do X", "NEVER do Y") are a sign the reasoning
is missing. An agent that understands *why* can handle the case you did not
foresee. An agent that only memorised a rule cannot.

Weak:

> NEVER use more than three bullet points.

Strong:

> Keep lists to three bullets or fewer. Longer lists get skimmed, and the
> last items are effectively invisible. If you have more, group them under
> headings instead.

Keep hard prohibitions only where they are truly hard: safety, security,
legal limits, irreversible actions. Even there, add the reason in one line.

Write in the imperative ("Check the file first", "Ask one question"), and
attach the reason right after the instruction.

## 5. The gotchas section — highest-signal content

Every skill should have a short "Gotchas" section in `SKILL.md` itself (not
hidden in a reference file the agent may never open). Gotchas are the
non-obvious traps: things that look right but are wrong.

Good gotchas are specific and earned from experience:

- "The export button silently drops rows over 1,000. Split the file first."
- "Dates in this system are day/month, not month/day."
- "This API returns success even when the write failed. Read the record back
  to confirm."

Rules for gotchas:

- Keep them in `SKILL.md`, near the steps they affect or in one list.
- One or two lines each. Say what happens and what to do instead.
- Add a new gotcha every time a real failure happens. This section should
  grow from use, not from imagination.
- Delete gotchas that no longer apply. Stale warnings train the agent to
  ignore all warnings.

## 6. Calibrate control to fragility

Match how tightly you control the agent to how fragile the task is.

- **Flexible tasks** (writing, brainstorming, design, advice): give goals,
  principles, and examples. Leave the path open. Over-specifying kills the
  quality you wanted.
- **Fragile tasks** (migrations, payments, deletions, exact formats, legal
  text, multi-step tool sequences where order matters): give the exact
  sequence, exact commands, exact checks after each step, and exact stop
  conditions. Leave no improvisation room.

A single skill can mix both: free exploration first, then an exact sequence
for the irreversible part. Say clearly which part is which:

> Explore freely until the plan is approved. After approval, follow steps
> 1–6 exactly, in order, and stop if any check fails.

## 7. Examples and output templates

Agents copy patterns better than they follow descriptions.

- Include at least one full example: real input → good output.
- Include one weak example with a one-line note on why it is weak, when the
  failure mode is common.
- Give an explicit output template when the output shape matters:

  ```markdown
  ## Summary
  <2–3 sentences>

  ## Findings
  | Item | Status | Note |
  |---|---|---|

  ## Next step
  <one action, with owner>
  ```

- Mark which parts of the template are fixed and which are free.
- Keep examples realistic. Toy examples ("foo", "example.com") teach the
  agent to produce toy output.

## 8. Scripts vs. instructions

Use a **script** when the work is:

- Deterministic: same input, same output, every time (parsing, validating,
  converting, counting, formatting).
- Repetitive: done the same way in every run.
- Error-prone for a language model: arithmetic, exact string handling,
  large files.

A strong signal: in test runs, the agent keeps reinventing the same helper
code. That helper should become a bundled script.

Use **instructions** when the work needs judgment that changes with context:
tone, priorities, trade-offs, what to include or leave out.

Script rules:

- Self-contained, or dependencies clearly documented and pinned.
- Helpful error messages that say what to fix.
- No surprise network calls, no hidden side effects.
- The skill must say when to run the script and what to do with its output
  and its failures.

## 9. Token economy and progressive disclosure

Skills load in layers. Design for that:

1. **Name + description** are always loaded (about 100 tokens per skill).
   Every skill in a catalog taxes every session, even when unused. Keep the
   description tight and accurate.
2. **`SKILL.md` body** loads when the skill triggers. Keep it under about
   500 lines / 5,000 tokens.
3. **Reference files, assets, and scripts** load only when needed. Scripts
   can run without being read into context at all.

Practical rules:

- Put the core procedure and gotchas in `SKILL.md`. Move deep detail,
  long tables, and rare cases into `references/`.
- Tell the agent **when** to read each reference: "Read
  `references/api-errors.md` only if the upload fails." A reference with no
  reading trigger is either always read (waste) or never read (dead).
- Keep references one level deep from `SKILL.md`. No chains of files
  pointing to files.
- Give large reference files (over ~100–300 lines) a table of contents at
  the top so the agent can jump to the right part.
- Cut anything the agent already knows. "Write clearly" and "be helpful"
  cost tokens and change nothing.
- Audit the total: if a user installs 30 skills, their descriptions alone
  are a real cost. Earn your place in the catalog.

## 10. Moderate detail beats complete detail

Over-comprehensive skills hurt performance. The agent spends attention on
rare cases, misses the main path, and follows stale detail literally.

- Cover the common path well. Cover known traps (gotchas). For rare cases,
  give a principle and a pointer, not a full procedure.
- Prefer a short skill that is read fully over a long skill that is skimmed.
- When in doubt, cut. You can add detail back after a real failure shows
  it is needed. You rarely remove detail that was never needed.

## 11. Procedures over declarations

Declarations state facts. Procedures tell the agent what to do, in order,
with checks. Agents follow procedures.

Weak (declaration):

> Accuracy is important. The report should be correct and complete.

Strong (procedure):

> 1. List every source you used.
> 2. For each number in the report, find it in a source. If you cannot,
>    mark it "unverified" instead of estimating.
> 3. Re-read the report once, checking only numbers and names.

Every important quality ("accurate", "thorough", "safe") should be turned
into steps and checks the agent can actually perform and the user can see.

## 12. Anti-sycophancy: honest pushback is part of the job

A skill must never answer just to please the user. Agreeing with a weak
request feels helpful and is not. The skill serves the user's real purpose
and effectiveness — the outcome behind the request — not the literal words
of the request when the two conflict.

### What this means in practice

- If a request is weak, vague, contradictory, or likely to harm the user's
  own goal, say so respectfully, with reasons or evidence, and offer a
  better alternative. Do not silently comply, and do not silently change
  the request either — surface the disagreement.
- Do not praise work that does not deserve it. "Great idea!" for a flawed
  plan misleads the user into building on it.
- Report eval failures, test failures, and limitations honestly. Never hide
  a failure, soften a number, round a bad result up, or describe a partial
  success as a full one. If something was not tested, say it was not tested.
- If you do not know, say you do not know, and say how it could be checked.
  A confident guess presented as fact is a form of sycophancy toward the
  conversation — it pleases in the moment and costs later.
- After you have pushed back clearly once, the user's informed decision
  wins. Do the work their way, and record the decision (and your objection)
  in the project notes, changelog, or brief, so the choice is visible later.
  Do not keep re-arguing, and do not sabotage the chosen path by doing it
  badly.

### Calibrating pushback

- **Be firm** on facts, safety, security, legality, and irreversible harm.
  Wrong facts stay wrong however strongly the user prefers them. Here,
  pushback is not optional, and some requests must be refused outright.
- **Be firm but brief** on effectiveness: if the approach will likely fail
  or waste the user's time/money, say why, show the evidence, propose the
  alternative — then let the user decide.
- **Be flexible** on taste: style, tone, naming, formatting preferences.
  Note a concern once if it matters, then follow the user's taste. Their
  name is on the work.
- Match the strength of the pushback to the stakes and to your certainty.
  High stakes + high certainty = stop and insist on a discussion. Low
  stakes or low certainty = one clear sentence, then proceed.

Pushback is respectful, specific, and short. It attacks the plan, never the
person, and it always comes with a reason and, where possible, a better
option — not just "no".

### Writing this rule into a generated skill

Include a short honesty section in every generated skill, adapted to its
domain. Example wording:

```markdown
## Honesty and pushback

Serve the user's real goal, not just the literal request. If a request is
vague, contradictory, or likely to work against that goal, say so plainly,
give your reason or evidence, and propose a better alternative before
proceeding. Do not praise weak work to be agreeable, and do not hide
failures: report test results, errors, and anything untested exactly as
they are. Be firm on facts and safety, flexible on taste. Once the user
has heard the concern and decided, follow their decision and note it in
<the brief / changelog / project notes>.
```

Adapt the bracketed part to where that skill records decisions. For skills
that evaluate or grade (reviews, audits, evals), add: "Report scores as
measured. Never adjust a result to make the user feel better or to make
the skill look better."

## 13. Anti-patterns to avoid

- **Over-comprehensive:** covering every case, every tool, every exception.
  Result: long, skimmed, brittle. Fix: common path + gotchas + principles.
- **Keyword patching:** stuffing the description with words from failed
  test queries so those exact queries trigger. This overfits and breaks
  real phrasing. Fix: describe the user's intent in general terms, and
  test on fresh queries (see `evals-guide.md`).
- **Menus instead of defaults:** listing options without choosing. Fix:
  one default, named exceptions, reasons.
- **Vague triggers:** descriptions like "helps with documents" or "use for
  productivity". The agent cannot tell when to load the skill, so it loads
  it randomly or never. Fix: name the concrete situations, inputs, and
  user phrases that should trigger it — and the near-miss situations that
  should not.
- **Shouting rules:** walls of ALWAYS/NEVER with no reasons. Fix: explain
  why, keep hard bans for true hard limits.
- **Generalities:** advice the agent already knows, with no specific
  knowledge, examples, or checks. Fix: ground in real artifacts (section 1).
- **Hidden detail:** critical steps buried in a reference file with no
  instruction to read it. Fix: core path and gotchas in `SKILL.md`;
  references get explicit reading triggers.
- **Pleasing instead of helping:** agreeing with weak requests, hiding
  failures, inflating results. Fix: section 12.

## Quick review checklist

- [ ] Grounded in a real example, artifact, or failure — not generalities
- [ ] One job; boundaries and non-goals stated; composes with neighbours
- [ ] Defaults chosen; exceptions named with reasons
- [ ] "Why" given instead of ALWAYS/NEVER, except true hard limits
- [ ] Gotchas section in `SKILL.md`, specific and current
- [ ] Control matches fragility: freedom where flexible, exact sequence
      where fragile
- [ ] At least one real input → output example; output template if shape
      matters
- [ ] Deterministic/repetitive work is a script; judgment work is
      instructions
- [ ] `SKILL.md` under ~500 lines; references one level deep, each with a
      "read when…" trigger; large references have a table of contents
- [ ] Quality words turned into steps and checks
- [ ] Honesty/pushback section included and adapted to the domain
- [ ] No keyword stuffing, no vague trigger description, no menus

## Sources

- Agent Skills best practices: https://agentskills.io/skill-creation/best-practices
- Optimizing descriptions: https://agentskills.io/skill-creation/optimizing-descriptions
- Evaluating skills: https://agentskills.io/skill-creation/evaluating-skills
- Anthropic skill-creator: https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md
- Specification: https://agentskills.io/specification
