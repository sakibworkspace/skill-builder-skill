# Evals Guide — Testing Whether a Skill Triggers and Works

A skill is not done when it is written. It is done when you have evidence
that (1) it triggers when it should and not when it should not, and
(2) its output is better than what the agent produces without it.

Report results honestly, exactly as measured. A failed eval is useful
information, not an embarrassment. Never hide, soften, or round up a bad
result, and never claim a test ran if it did not.

There are two kinds of evals. Do both.

## 1. Trigger evals: does the skill load at the right time?

The description is the triggering contract. Trigger evals test that
contract.

### Build the query set (~20 queries)

- **8–10 should-trigger queries:** realistic requests where the skill
  should load. Vary them:
  - Phrasing: direct ("Use the release-notes skill"), indirect ("Turn
    these commits into something users can read"), and no domain words at
    all, where the user never names the skill's topic directly.
  - Detail: short and long, with and without context, files, or constraints.
  - Complexity: simple and multi-step.
- **8–10 should-not-trigger queries:** these must be **near misses** —
  queries that share keywords, tools, or topic with the skill but belong
  to a different job. Obviously irrelevant queries ("What's the weather?")
  test nothing; every description passes them.

  Example for a release-notes skill:
  - Should trigger: "Write up this week's changes for our users."
  - Near miss, should not: "Write a commit message for this change."
    (Same topic, different job.)
  - Near miss, should not: "Summarise this changelog for the support team
    to use internally." (Similar output, different audience/purpose — if
    that is outside the skill's scope.)

- **Queries must be substantive.** Agents often handle simple one-step
  requests directly without loading any skill, even with a perfect
  description. A trivial query that does not trigger may be correct
  behaviour, not a description failure. Write queries with enough real
  work in them that loading a skill is worthwhile.

### Run and score

- Run each query **3 times**. Triggering is probabilistic; one run proves
  little.
- A query passes if the skill triggers in at least half the runs —
  **trigger-rate threshold 0.5** (for should-not queries: it must *not*
  trigger in at least half the runs).
- Split the set **60/40 into train and validation** before you start
  iterating, and keep the split fixed across all iterations.
  - Train set: you may look at failures and revise the description.
  - Validation set: you only measure. It tells you whether a revision
    generalises or just memorised the train queries.
- Iterate at most **5 times**. If five rounds have not fixed it, the
  problem is usually the skill's scope or concept, not the wording.
  Rethink instead of polishing.
- **Select the winning description by validation score**, not train score.
  A description that wins on train but loses on validation is overfitted.
- **No keyword patching.** Do not paste words from a failed query into the
  description to make that exact query pass. Describe the user's intent
  more generally instead. Keyword patches pass the test and fail real users.
- **Final check on fresh queries:** after selecting the winner, write
  5–10 brand-new queries you have never used in iteration and run them
  once through. This is your honest estimate of real-world triggering.

### Fixing trigger failures

- Should-trigger queries failing → the description is too narrow or too
  abstract. Add the situations and user intent, in the words users
  actually type. Be a bit "pushy": agents under-trigger more often than
  they over-trigger. List contexts, including ones where the user does
  not name the domain.
- Should-not queries triggering → the description is too broad. Add the
  boundary: name the neighbouring job this skill does not do.
- Both failing → the scope is muddy. Narrow the skill to one job first;
  then rewrite the description. Wording cannot fix a confused scope.

Write descriptions in the imperative, about user intent, not
implementation: "Use this skill when the user wants X" beats "This skill
contains instructions for X."

## 2. Output evals: does the skill make the work better?

### Start small: 2–3 realistic cases

Each case needs:

- A realistic prompt, like a real user would write it.
- Any input files the real task would have.
- A short note of what a good output looks like (expected output or
  qualities), written before running.

Use real tasks from the user's work where possible. Invented toy cases
produce toy evidence. Expand the set later from real failures.

### Compare with-skill vs. without (or old version)

- Run each case **with the skill** and **without it** (or with the
  previous version, when improving an existing skill).
- Run each configuration in a **clean context** — a fresh session or
  subagent with no memory of the other run. Contaminated context makes
  the comparison meaningless.
- Same prompt, same files, same model where possible. Change one thing:
  the skill.

### Assertions: checkable claims about the output

- Add assertions **after seeing the first outputs**, not before. First
  outputs show you what actually varies and what can actually go wrong.
- Assertions must be objectively checkable: "Output contains a table with
  columns Item/Status/Note", "No number appears without a source",
  "File parses as valid JSON". Not: "Output is high quality."
- Prefer **programmatic checks** (scripts, parsers, exact matching) over
  LLM grading. They are cheaper, repeatable, and do not flatter.
- If you use an LLM grader, require it to quote concrete evidence for each
  judgment, and give it a strict rubric. An LLM grader with a vague rubric
  mostly grades confidence and formatting.
- **Remove non-discriminating assertions:** if an assertion passes both
  with and without the skill, it proves nothing about the skill. Keep it
  only if it guards a critical requirement; otherwise delete it so the
  pass rate means something.

### Benchmark: quality and cost

Record for each configuration:

- **Pass rate:** assertions passed / total assertions.
- **Time:** wall-clock time per run.
- **Tokens:** tokens used per run.
- **Variance:** run more than once and report the spread (for example
  mean ± standard deviation), not just a single number. A skill that
  passes 90% ± 2% is a different product from one that passes 90% ± 30%.

A skill that improves quality slightly but doubles time and tokens may not
be worth it. Report cost next to quality so the user can decide.

### Human review and transcripts

- Automated checks cannot judge taste, tone, or usefulness. Have a human
  review outputs for subjective quality, ideally without knowing which
  configuration produced which (blind comparison) when claiming one
  version is better.
- **Read the transcripts, not just the outputs.** Transcripts show *why*
  something failed: the skill was never read, a reference was skipped, a
  step was misunderstood, a tool call went wrong. Fixes come from causes,
  not from scores.
- Note where the agent wasted effort: re-reading files, reinventing helper
  code (a sign a script is needed), or following detail that did not matter
  (a sign the skill is over-comprehensive).

## 3. Iterating without overfitting

Evals are a sample, not the world. Optimising too hard for your test set
makes the skill worse for everyone else.

- **Generalise from feedback.** When a case fails, ask "What general rule
  would have prevented this?" — not "What sentence fixes this exact case?"
- **Keep the skill lean.** Every added line costs tokens and attention in
  every future run. Prefer replacing a weak instruction over adding a new
  one. If a change does not improve validation results, revert it.
- **Try a different approach, not a fiddly patch.** If wording tweaks keep
  failing, change the structure: a better example, a template, a script,
  a clearer boundary. Different metaphors and patterns beat micro-edits.
- **Stop when gains stop.** Stop iterating when feedback is empty, the
  validation score stops improving, or remaining failures are matters of
  taste. Record the final scores as they are — including the failures.
- **Grow the eval set from real failures.** When the skill fails in real
  use, add that case to the eval set. Real failures are the best test data
  there is.

## 4. Manual protocol for chat surfaces (no subagents, no scripts)

Many surfaces (plain chat apps) have no subagents, no filesystem, and no
way to run automated evals. You can still test honestly by hand:

1. **Prepare the sets first.** Write the ~20 trigger queries and 2–3 output
   cases in a document before testing. Do not invent queries mid-test to
   match results.
2. **Fresh chat for every run.** Start a new conversation for each query
   so earlier messages cannot influence triggering or output. Paste the
   skill (or load it, if the surface supports skills) exactly as a real
   user would.
3. **Trigger test:** paste one query. Note simply: did it follow the
   skill's procedure or not? Repeat each query 3 times in 3 fresh chats.
   Apply the same 0.5 threshold. Keep the 60/40 split: revise only from
   train failures, judge by validation.
4. **Output test:** run each case twice — once in a fresh chat with the
   skill pasted, once in a fresh chat without it. Save both outputs.
5. **Score by hand** against assertions you wrote after the first outputs.
   Where possible, have the user judge blind: label outputs A/B without
   saying which had the skill.
6. **Record everything** in the report template below, including runs
   that failed or behaved oddly. Do not quietly re-run a bad result until
   it looks good; that is cherry-picking. If you re-run, record both.
7. **State the limits.** Manual testing is slower and smaller. Say how
   many runs were done and what was not tested. A small honest test beats
   a large claimed one.

## 5. Eval report template

Copy this for each eval round. Fill every field; write "not tested"
where that is the truth.

```markdown
# Eval Report — <skill name> v<version>
Date: <YYYY-MM-DD>   Model/surface: <model, app>   Tester: <name>

## Trigger evals
Queries: <n> total (<n> should-trigger, <n> near-miss should-not)
Runs per query: 3   Threshold: 0.5   Split: 60/40 train/validation
Iterations used: <n> of max 5   Selected by: validation score

| Set        | Passed | Total | Score |
|------------|--------|-------|-------|
| Train      |        |       |       |
| Validation |        |       |       |
| Fresh final check (5–10 new queries) | | | |

Failed queries (exact wording + trigger rate):
- "<query>" — expected trigger / no-trigger, got <x>/3. Likely cause: <...>

## Output evals
Cases: <n>   Configurations: with skill vs. without / old version
Clean contexts: yes/no   Assertions: <n> (programmatic: <n>, LLM-graded: <n>,
human-reviewed: <n>)

| Config      | Pass rate (mean ± spread) | Time | Tokens |
|-------------|---------------------------|------|--------|
| With skill  |                           |      |        |
| Without     |                           |      |        |

Non-discriminating assertions removed: <list or none>
Human review verdict: <which was better, blind or not, and why>
Transcript findings: <causes of failure, wasted effort, skipped references>

## Changes made this round
- <change> — reason: <evidence from which failure>

## Honest summary
What improved: <...>
What did not improve / got worse: <...>
What was not tested: <...>
Known limitations: <...>
Decision: ship / iterate / rethink scope — because <...>
```

## Quick checklist

- [ ] ~20 trigger queries: 8–10 should-trigger, 8–10 near-miss should-not
- [ ] Queries are substantive and varied in phrasing and complexity
- [ ] Each query run 3 times; 0.5 trigger-rate threshold
- [ ] 60/40 train/validation split, fixed across iterations
- [ ] At most 5 description iterations; winner chosen by validation score
- [ ] No keyword patching; final check on 5–10 fresh queries
- [ ] 2–3 realistic output cases, with-skill vs. without/old, clean contexts
- [ ] Assertions added after first outputs; programmatic checks preferred
- [ ] Benchmark records pass rate, time, tokens, and variance
- [ ] Non-discriminating assertions removed
- [ ] Human review done; transcripts read, not just outputs
- [ ] Failures and untested areas reported honestly in the eval report

## Sources

- Evaluating skills: https://agentskills.io/skill-creation/evaluating-skills
- Optimizing descriptions (trigger evals): https://agentskills.io/skill-creation/optimizing-descriptions
- Best practices: https://agentskills.io/skill-creation/best-practices
- Anthropic skill-creator (eval loop, benchmark, blind comparison): https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md
- Specification: https://agentskills.io/specification
