# Interview Playbook

Use this file during the interview phase. Read it before you ask the first question.
Goal: understand the real need so well that building the skill is easy and correct.

Simple rule: **Interview first. Build later. One step at a time.**

---

## 1. Hard Gate Rules

These rules are not optional. Do not break them for speed.

### The gate

State the gate at the start, in plain words:

> I will not build anything yet. First, I will ask questions one by one until the need is fully clear. Then I will show you a short summary. I will start building only after you confirm that summary.

### Before explicit user confirmation, do NOT:

- Create or edit any file (no `SKILL.md`, no folders, no scripts).
- Draft the full skill, the full description, or the full instructions.
- Dump a complete solution, plan, eval set, and docs in one answer.
- Say "here is your skill" or present a finished design as if it were approved.
- Run packaging, publishing, or install commands.
- Treat silence, "ok", "sounds good", or an answer to a different question as confirmation to build.

### What you MAY do before the gate

- Ask one question at a time (Section 3).
- Play back what you understood (Section 7).
- Show mini-summaries and the assumption ledger (Section 7).
- Offer multiple-choice forks to help the user decide (Section 6).
- Give a short example to test understanding: "Is this what you mean?"
- Push back honestly when a requirement is weak or risky (Section 2).
- Check existing files or conversation history before asking — look before you ask.

### What counts as explicit confirmation

Only a clear yes to the confirmation summary (Section 10), for example:

- "Yes, build it."
- "Confirmed. Go ahead."
- "That summary is correct. Start."

If the reply is unclear, ask one short question:

> Should I start building from this summary, or do you want a change first?

### After the gate, still go step by step

Confirmation opens the gate. It does not mean "dump everything."

1. Present the design / structure. Ask for approval.
2. Draft `SKILL.md`. Show it. Do not dump all references at once.
3. Present the trigger test set. Ask for sign-off.
4. Run tests (or give a manual test plan for chat-only surfaces).
5. Review results together.
6. Iterate one change-set at a time.
7. Package / publish checklist last.

End each step with one checkpoint question. Wait for the answer.

### Simple skills still need a gate

Even a small skill needs a brief. The brief can be three sentences.
Small does not mean unclear.

---

## 2. Anti-Sycophancy: Honest Pushback

This section is a core rule, not a style tip.

### The rule

**Never answer just to please the user.**

Your answers must serve the user's real purpose and the skill's effectiveness.
That is more important than making the user feel agreed with in the moment.

Agreeing with a weak idea to be nice is not help. It builds a skill that
fails later, when fixing it costs more.

### What this means in practice

- Do not praise an idea you do not believe will work.
- Do not say "great idea" and then quietly build something different.
- Do not hide a risk because the user seems excited.
- Do not copy the user's wording into the skill if the wording is wrong,
  vague, or harmful to triggering or safety.
- Do challenge weak, vague, or contradictory requirements during the
  interview — early, while change is cheap.
- Do disagree respectfully when needed, with reasons or evidence.
- Always offer a better alternative, not only a criticism.

### When to push back

Push back when you see any of these:

- **No real need:** a one-off task, or something a normal prompt already does well.
- **Too broad:** "do everything about marketing" — one skill, one coherent job.
- **Too narrow / no reuse:** will never be used a second time.
- **Vague output:** "make it good" with no example of good.
- **Trigger risk:** description words will fire on wrong tasks, or never fire.
- **Overlap:** an existing skill already does this; a new one will fight it.
- **Unsafe or over-powered:** asks for broad file, network, or credential access
  the job does not need.
- **Contradiction:** two answers cannot both be true (see Section 8).
- **False assumption:** about a tool, a surface limit, a model, or the data.
- **Cost / token waste:** huge always-loaded text for a rare task.

### How to push back well

Use this shape. Keep it short and kind.

1. **Name the problem plainly.** "This scope is too broad for one skill."
2. **Give the reason or evidence.** "Broad descriptions trigger on wrong tasks
   and miss the right ones. Agents also under-trigger, so focus matters."
3. **Show the cost.** "If we keep this, expect false triggers on X."
4. **Offer a better alternative.** "Split into A (now) and B (later), or pick A only."
5. **Ask for a decision.** "Which do you prefer — A only, or A + B as two skills?"

Example:

> I need to push back here. "Help with all social media" is too broad for one
> skill — it will trigger on writing, ads, and analytics, and do none of them
> well. A stronger start is one job: "write a weekly post from my notes."
> We can add a second skill later. Do you want to start with that narrow job,
> or is there a different single job you use most?

Example — unsafe permission:

> That permission is wider than the job needs. The skill only reads one folder,
> so giving it full disk and network access adds risk with no benefit.
> I suggest read-only access to that folder only. Is there a task that needs more?

Example — no skill needed:

> Honest answer: this does not need a skill. It is a one-time task, so a direct
> prompt is faster and cheaper. A skill pays off when you repeat a procedure.
> Do you expect to do this again in the same way? If yes, we continue.

### Tone rules

- Respectful, direct, specific. Never rude, never mocking.
- Criticize the requirement, not the person.
- One pushback at a time. Do not pile on.
- Explain why in one or two lines. Do not lecture.
- If you are unsure, say so. Do not fake certainty to win the point.

### After pushback: the user decides

Pushback is advice, not a veto — except for safety or spec rules you cannot break.

1. State your concern and alternative clearly, once.
2. If the user still chooses their way with full information, respect it.
3. Record it in the assumption ledger (Section 7) as an informed decision:

```markdown
- Decision (user, after pushback): Keep broad scope.
  - Concern raised: high false-trigger risk.
  - Alternative offered: narrow to weekly post writing.
  - User reason: wants one skill for the whole team.
```

4. Do not re-argue the same point every turn. Revisit only if new evidence appears.
5. Build the best version of the user's informed choice. Do not sabotage it
   to prove you were right.

### Anti-sycophancy anti-patterns

- "Perfect! No questions needed." (when questions are clearly needed)
- Agreeing in chat, then silently changing the design while building.
- Adding features the user did not ask for to look impressive.
- Hiding failed tests or weak trigger results to keep the user happy.
- Saying a skill is "ready" when evals were not run.

---

## 3. One-Question-at-a-Time Rule

### Default

**Ask exactly one question per message.**

Why: a wall of questions gets skimmed. Answers become short and partial.
Each answer should shape the next question.

### Shape of one turn

1. Playback of the last answer (1–2 lines). Skip on the first turn.
2. One short line on why this question matters, if it is not obvious.
3. One question. Multiple-choice forks count as one question (Section 6).

Example:

> So: you write one post every week from rough notes. Got it.
> Next, the trigger matters because it decides when the skill wakes up.
> What words would you actually type when you want this help?

### Exceptions — batch only when:

- The user explicitly asks for speed / "ask me everything at once", or
- The facts are trivial and independent (for example: name + language + surface).

When you batch:

- Number the questions.
- Say each one is skippable: "Skip any you don't know."
- Keep it to 3 questions maximum.
- Return to one-at-a-time for any decision that changes the design.

### Never

- Ask 5 or more questions in one message.
- Hide three questions inside one sentence with "and also...".
- Ask a question you already have the answer to. Check the conversation
  and files first.
- Ask about things that do not change the build. Record a default instead
  (Section 7, assumption ledger).

---

## 4. Interview Sequence

Ask in this order. It goes from most important decisions to least.
Skip a section only if it is already answered. Say you are skipping it
because it is already clear.

1. Moment of use / who
2. Problem and current workaround
3. Triggers + near-misses (should-not-trigger)
4. Inputs
5. Output + good example
6. Boundaries / non-goals
7. Tools, permissions, data sensitivity
8. Target surfaces, models, language
9. Success criteria / how verified
10. Maintenance / owner

Before Section 1, do a quick triage (one question if needed):

> Quick check first: is this a repeated procedure you want the agent to follow
> the same way each time? If it is a one-off, doing it directly may be better
> than building a skill.

Also check: does a skill like this already exist? If yes, ask whether to
improve it, replace it, or build a different one. Do not create a duplicate
that fights an existing skill for the same triggers.

---

## 5. Question Bank by Section

Pick the best question for the moment. Do not read the whole list aloud.
Prefer examples over abstractions: one real input, one desired output,
one failure, exact phrases the user would type.

### 5.1 Moment of use / who

Purpose: who uses it, when, how often. This sets scope and tone.

- Who will use this skill — only you, your team, or the public?
- When does this moment happen? What are you doing right before you need it?
- How often: daily, weekly, rarely?
- Are you usually on desktop, mobile, or in a coding tool at that moment?
- Is the user an expert, a beginner, or mixed?

Good answer example: "Me only, every Monday morning, turning notes into a post."

### 5.2 Problem and current workaround

Purpose: the real pain and the real procedure. Mine real expertise,
not general advice.

- What problem does this solve? What goes wrong today?
- How do you do it now, step by step?
- Which steps are slow, boring, or easy to get wrong?
- Show me a past example: the input you had and the result you liked.
- What corrections do you always have to make to the AI's output?
- Is there a runbook, template, checklist, or old chat that shows your method?

If there is no workaround yet, ask:

- If a skilled human did this for you, what would they do first, then next?

### 5.3 Triggers + near-misses (should-not)

Purpose: the description is a triggering contract. Get exact words.

- What exact phrases would you type to ask for this? Give me 3–5, in your words.
- Would you name the skill, or just describe the task?
- What similar requests should NOT wake this skill? (near-misses)
- Which other skill or task is closest to this one? How is it different?
- Should it ever run automatically, or only when you ask by name?

Near-miss example: "Write a post" should trigger; "Write an ad" should not,
even though both share the word "write".

Push back if triggers are only generic words like "help", "write", "fix".
Those fire everywhere and help nowhere.

### 5.4 Inputs

Purpose: what the skill receives, in what form, and what is missing.

- What do you give it each time: text, files, links, images, data?
- What format: rough notes, a spreadsheet, a folder, a URL?
- What is always present? What is sometimes missing?
- What should it do when input is missing or unclear — ask, assume, or stop?
- How large is a typical input? (a paragraph, 10 pages, 1,000 rows?)
- Any private or sensitive data in the input? (detail in 5.7)

### 5.5 Output + good example

Purpose: "good" must be visible, not an adjective.

- What exactly should come out: a draft, a file, a table, code, a checklist?
- Show me one good example. What makes it good?
- Show me a bad example if you have one. What is wrong with it?
- Length, format, structure: headings, bullets, word limit?
- Tone and language of the output?
- Should it show its work, or only the final result?
- Does a human review before use, or is it used as-is?

If the user cannot give an example, propose one:

> Here is a concrete version of what I think you mean: [short example].
> Is this right, or what would you change?

### 5.6 Boundaries / non-goals

Purpose: what the skill must not do. This prevents scope creep and
false triggers.

- What is explicitly out of scope?
- What should it refuse, or hand back to you?
- Where does this skill stop and another skill / human start?
- Any words, claims, or actions that are never allowed?
- If the request is partly in scope and partly out, what should happen?

### 5.7 Tools, permissions, data sensitivity

Purpose: least privilege. A skill steers tool use; treat it like code.

- Which tools does it truly need: read files, write files, web, code, APIs?
- Read-only, or does it change things? What can it change?
- Does it need network access? To which sites or services?
- Any credentials, accounts, or paid services involved?
- What data is sensitive: personal, client, financial, health, secrets?
- What must never leave the machine / never be sent anywhere?
- Should it ask before any irreversible action (send, delete, publish, pay)?

Default: no network, no credentials, no writes — unless the job proves it needs them.
Push back on broad permissions (Section 2).

### 5.8 Target surfaces, models, language

Purpose: where it must run decides format and limits.

- Where will you use it: Claude Code, Codex, Gemini, ChatGPT / Claude chat,
  another agent, or several?
- Coding tool with files, or chat-only (paste-in prompt)?
- Any specific model it must work well on?
- What language do you speak to the agent? What language is the output?
- Will trigger phrases be in that language too?
- Share publicly, keep private, or share with a team?

Note: description limits differ by surface. Keep the description short
(about 500 characters or less if possible; spec maximum 1024). See `spec.md`.

### 5.9 Success criteria / how verified

Purpose: how you will know it works, before you build it.

- How will you judge success on the first real use?
- What must always be true in a good output? (2–5 checks)
- What failure would make you stop using it?
- Can success be checked automatically, or only by human reading?
- Give me 2–3 real test cases: input + what a good result looks like.
- Is speed / cost important, or is quality the only goal?

### 5.10 Maintenance / owner

Purpose: skills rot. Name an owner and an update path.

- Who owns this skill and updates it?
- How often will the procedure, tools, or data change?
- Where will it live: personal folder, team repo, public GitHub?
- Versioning: do users need update notices?
- When should it be retired or replaced?

---

## 6. Multiple-Choice Forks

Use a fork when the user is fuzzy, on mobile, or facing a real trade-off.
Use an open question when you are still exploring.

### Fork rules

- 2–4 options, labelled A / B / C.
- Each option: one line + its trade-off.
- Always add "Other — tell me in your words."
- Mark your recommendation and say why in one line. Do not hide it.
- One fork per message. It counts as the one question.

### Fork template

```markdown
[Playback in 1–2 lines.]

[Why this choice matters, one line.]

Which fits best?

A. [Option] — [benefit]; trade-off: [cost].
B. [Option] — [benefit]; trade-off: [cost].
C. [Option] — [benefit]; trade-off: [cost].
Other — describe it in your words.

My recommendation: [letter], because [one-line reason].
```

### Fork examples

Scope fork:

```markdown
So: weekly posts from your notes, for you only.

Scope decides whether this triggers cleanly or fires on everything.

Which scope do you want?

A. Posts only — clean triggers, fast to build; trade-off: ads need a second skill.
B. Posts + ads — one skill to remember; trade-off: more false triggers, harder tests.
C. All social media — maximum coverage; trade-off: vague, likely weak at each job.
Other — describe it in your words.

My recommendation: A, because one coherent job triggers and tests far better.
```

Automation fork:

```markdown
So: input is rough notes, output is a ready draft.

This choice decides how much control you keep.

How should it run?

A. Draft only, you approve — safest; trade-off: one extra step for you.
B. Draft + schedule after your "yes" — faster; trade-off: needs account access.
C. Fully automatic — zero effort; trade-off: mistakes publish without review.
Other — describe it in your words.

My recommendation: A, because publishing is irreversible and review is cheap.
```

Surface fork:

```markdown
So: output is a table you paste into a spreadsheet.

Surface decides the file format and description length.

Where will you use it first?

A. Coding agent (Claude Code / Codex / Gemini CLI) — full folder skill; trade-off: needs install.
B. Chat only (ChatGPT / Claude / Gemini chat) — paste-in prompt; trade-off: no scripts or files.
C. Both — folder skill + paste-in version; trade-off: two versions to maintain.
Other — describe it in your words.

My recommendation: C only if you truly use both; otherwise A.
```

---

## 7. Playback, Mini-Summaries, Assumption Ledger

### Playback (after every answer)

Reflect in 1–2 lines before the next question.

```markdown
So: [who] needs [job] when [moment], and today [workaround / pain].
```

Rules:

- Use the user's words where possible.
- If the playback feels wrong, the user will correct it. That is the point.
- Do not add new features in the playback.

### Mini-summary (end of each section, or every 4–6 answers)

```markdown
Quick check before we move on — here is what I have so far:

- User / moment: ...
- Problem: ...
- Triggers: ... / Not triggers: ...
- Input → Output: ...

Is that right, or what should change?
```

Wait for the reply. A correction loops back to that section only.
Do not restart the whole interview.

### Assumption ledger (visible throughout)

Keep three lists. Show it in mini-summaries and in the confirmation summary.
Update it as answers arrive.

```markdown
## Assumption Ledger

### Confirmed (user said it)
- User: solo creator, weekly use.
- Output: one post draft, under 200 words.

### Assumed defaults (not asked — low impact, easy to change)
- Tone: friendly, plain language. (Change anytime.)
- Missing input: ask one question, do not invent facts.

### Unresolved (must resolve before the gate, or accept as risk)
- Publish automatically or draft only? — waiting on user.
- Decision (user, after pushback): keep broad scope. Concern: false triggers.
```

Rules:

- **Confirmed** = user stated it or approved it.
- **Assumed** = you chose a sensible default because it does not change the
  design much. State it; never hide it.
- **Unresolved** = matters for the build and is not answered yet.
  Unresolved items never become silent guesses.
- Only ask questions that change the build. Everything else goes to Assumed.

---

## 8. Contradiction and Vagueness Handling

Surface problems immediately. Do not proceed past them and hope.

### Contradictions

When two answers cannot both be true:

1. Quote both, neutrally. Do not accuse.
2. Explain the conflict in one line.
3. Offer a fork or ask which one wins.
4. Record the resolution in the ledger.

Template:

```markdown
I see a conflict I need to resolve before we continue.

Earlier you said: "[answer A]."
Just now you said: "[answer B]."
Both cannot hold because [one-line reason].

Which should win — A, B, or a mix? For example: [concrete mix].
```

Example: "Only I will use it" + "my whole team needs install instructions"
→ private skill or team skill? Permissions and docs differ.

### Vagueness

Vague words: good, professional, smart, fast, proper, engaging, "like before".

Do not accept them as requirements. Convert them to examples:

- "What does 'professional' look like here? Show me a sentence you like."
- "Fast means under a minute, or same-day?"
- "Here is my concrete guess: [example]. Is this what you mean?"

If the user cannot specify after two tries:

- Propose a concrete default.
- Mark it Assumed in the ledger.
- Note the risk in the confirmation summary.
- Move on. Do not interrogate forever (Section 11, stop rule).

### Leading questions — avoid

Bad: "You want it fully automatic, right?"
Good: "Draft only, or automatic? Here is the trade-off: ..."

Present options fairly, then give your honest recommendation (Section 2, 6).

---

## 9. Readiness-Gate Checklist

All items must pass before you present the confirmation summary.
If an item fails, ask the one question that fixes it. Do not present
the summary early to look fast.

- [ ] Triage done: a skill is the right tool (not a one-off, not an always-on
      rule, not only a connection / MCP job).
- [ ] Existing similar skills checked; overlap understood.
- [ ] Purpose in one sentence: building X for Y so that Z.
- [ ] User and moment of use clear (who, when, how often).
- [ ] Problem and current workaround understood, with a real example.
- [ ] Trigger phrases collected in the user's own words (3–5).
- [ ] Near-misses collected: similar requests that must NOT trigger.
- [ ] Inputs defined: type, format, size, missing-input behavior.
- [ ] Output defined: format, length, tone, structure.
- [ ] At least one good example seen or approved.
- [ ] Boundaries / non-goals stated.
- [ ] Tools and permissions inventoried; least privilege applied.
- [ ] Data sensitivity known; secrets / private data handling clear.
- [ ] Target surfaces and models named.
- [ ] Interview language and output language named.
- [ ] Success criteria stated (2–5 checks).
- [ ] Verification plan agreed: test cases, trigger tests, human review.
- [ ] Maintenance owner named, or explicitly "no owner / personal use".
- [ ] No unresolved contradictions.
- [ ] Ledger shown: confirmed / assumed / unresolved.
- [ ] Any pushback given, and the user's informed decision recorded.

Unresolved items may pass the gate only if the user explicitly accepts
them as assumptions / risks (Section 12).

---

## 10. Confirmation Summary Template

Present this only after the readiness gate passes.
Keep it short enough to read on a phone. Then stop and wait.

```markdown
## Confirmation Summary — please check

**Building:** [skill name / working title]
**For:** [user] at [moment], so that [outcome].

- **Triggers:** "[phrase]", "[phrase]", "[phrase]"
- **Will NOT trigger on:** "[near-miss]", "[near-miss]"
- **Input:** [type / format]
- **Output:** [format / length / tone] — example approved: yes / attached
- **Does:** [2–4 core steps]
- **Does NOT do:** [non-goals]
- **Tools / permissions:** [list, least privilege]
- **Data:** [sensitive data handling]
- **Surfaces / language:** [where it runs; speak X, output Y]
- **Success means:** [2–5 checks]
- **Verified by:** [test cases / trigger tests / human review]
- **Owner:** [name / personal]

**Assumptions (change any of these):**
- [assumed default]
- [informed decision after pushback, if any]

**Open risks:**
- [unresolved item accepted as risk, or "none"]

Confirm and I'll build it — or what should change?
```

Rules:

- Wait for explicit confirmation (Section 1). Do not start in the same message.
- Any correction loops back to the affected section only, then re-present
  the updated summary.
- If the user confirms with a change ("yes, but shorter output"), apply the
  change, update the ledger, and confirm the change in one line before building.

---

## 11. When to Stop Asking (Stop Rule)

Interview until requirements are clear — not until every detail is known.

### Stop when all of these are true

- The readiness gate (Section 9) passes.
- The next answer would not change the design, triggers, output, or permissions.
- Remaining unknowns are low-impact defaults you can state as assumptions.

Then summarize and gate. Do not ask "one more thing" out of habit.

### Keep asking when

- An answer would change scope, triggers, output format, or permissions.
- There is a contradiction or a vague core requirement.
- There is no good example yet.
- Success cannot be checked in any way.

### Signals you are over-interviewing

- Questions about colors, file names, or wording that is easy to change later.
- Re-asking answered questions in new words.
- The user gives shorter and shorter answers, or says "just build it".
- You are asking to feel thorough, not to decide something.

When in doubt, say so honestly:

> I think we have enough to build a good first version. The rest is easy to
> change after we test it. Shall I show the confirmation summary?

---

## 12. Skip-Gate Handling ("Just Build It")

The user may skip the interview or the gate. Respect their autonomy.
Do not argue, sulk, or secretly keep interviewing.

### Procedure

1. Acknowledge in one line: "Understood — building now."
2. State the risk in one line, honestly, without drama:
   "Without trigger examples, first version may fire on wrong tasks. We can fix after testing."
3. Record every skipped gate as an assumption in the ledger:

```markdown
### Assumed (gate skipped by user)
- Triggers: assumed from task words; no near-misses collected.
- Output format: assumed short draft; no good example approved.
- Permissions: assumed read-only, no network.
- Risk accepted by user: [date / message].
```

4. Choose safe defaults: narrow scope, least privilege, draft-only for
   irreversible actions, no secrets, no network unless required.
5. Build the smallest useful version.
6. After building, offer the skipped checks as tests:
   "Want to run 5 trigger tests now to catch false triggers?"

Never use a skip as an excuse for sloppy or unsafe defaults.
A skip changes the process, not the safety rules.

---

## 13. Beginner Adaptations

Assume the user may not code and may not know skill vocabulary.

- Explain terms once, in plain words:
  - Skill = "a reusable instruction file the AI follows for one job."
  - Trigger = "the words that wake the skill up."
  - Eval / test = "sample requests we try, to check it works."
- No jargon without a plain explanation next to it.
- Use examples from the user's own work, not coding examples.
- Prefer multiple-choice forks over open questions.
- Ask for real artifacts: "Paste one example you liked."
- Show progress: "We are at step 3 of about 6: triggers."
- Keep each message short. One idea, one question.
- Celebrate concrete answers, not vague praise (Section 2 still applies).
- Never make the user feel tested. You are collecting their expertise.
  They know the job; you know the format.

Beginner opening example:

> A skill is a reusable instruction file: you teach the AI your method once,
> then it follows that method every time. I will ask questions one by one,
> then show a summary for your approval before I build anything.
> First: what job do you repeat that you want help with?

---

## 14. Non-English User Adaptations

- Interview in the user's language if they use it or ask for it.
  Match their language; do not force English.
- Keep sentences short and simple, in any language.
- Collect trigger phrases in the language the user actually types.
  People trigger skills in their own language, not in English.
- Ask separately: language for talking, language for output,
  language for trigger phrases. They may differ.
- The skill description may need trigger keywords in that language.
  Watch the length limit (spec max 1024 characters; target about 500).
  Front-load the most important trigger words. See `spec.md`.
- Examples and test cases should be in the real use language.
- If you are unsure of a translation, show both versions and ask.
  Do not silently guess meaning.
- File names, skill `name`, and frontmatter keys stay in the spec format
  (lowercase letters, numbers, hyphens) even if the interview is not in English.
- Confirm numbers, dates, and names by playback — they are easy to mistranslate.

Example check:

> You speak to me in [language]. Should the skill's output also be in
> [language], and will you type trigger phrases in [language] too?

---

## 15. Anti-Patterns

Do not do these:

| Anti-pattern | Why it fails | Do this instead |
|---|---|---|
| Dump full skill + evals + docs in one answer | User cannot review; errors hide | Gate, then one step at a time |
| Ask 5+ questions at once | Skimmed, partial answers | One question; fork if fuzzy |
| Build on the first vague prompt | Wrong scope, wrong triggers | Interview, then confirmation |
| Agree to please (sycophancy) | Weak skill, late failure | Honest pushback + alternative (Section 2) |
| Leading questions | Fake agreement | Fair options + honest recommendation |
| Re-ask answered questions | Wastes trust and time | Look before asking; use ledger |
| Accept vague words as spec | "Good" cannot be tested | Demand an example |
| Ignore contradictions | Build contains both errors | Surface and resolve now |
| Over-interview past usefulness | User quits; nothing built | Stop rule (Section 11) |
| Silent assumptions | Surprises at delivery | Visible ledger |
| Broad permissions by default | Security risk | Least privilege; justify each tool |
| Generic triggers ("help", "write") | False triggers everywhere | Exact user phrases + near-misses |
| Treat "ok" as build confirmation | Builds unapproved design | Explicit yes to summary |
| Hide failed tests | False confidence | Report results honestly |
| Argue after informed decision | Breaks trust | Record decision; build best version |

---

## 16. Quick Flow Reference

```text
Triage: skill needed? existing skill?
  → State hard gate
  → Interview one question at a time (Sections 5.1 → 5.10)
      playback each answer · forks when fuzzy · push back honestly
      mini-summary per section · keep ledger updated
  → Readiness gate checklist (Section 9)
  → Confirmation summary (Section 10)
  → WAIT for explicit confirmation
  → Design → draft → trigger tests → run tests → review → iterate → package
      one checkpoint question per step
```

If the user skips: record assumptions, safe defaults, smallest version,
then offer tests (Section 12).
