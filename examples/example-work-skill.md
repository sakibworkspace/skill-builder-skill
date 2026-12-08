# Example: Building a Weekly Report Skill (experienced user, English)

> **Illustrative example** — condensed transcript. The user arrives with a
> fairly clear request, so the interview is shorter — but the gate still
> applies, and gap-only questions are asked. Nothing is built before the
> confirmation summary is approved.

---

**User:** I want a skill that writes my weekly work report. I paste my
task list, it produces the report my manager wants.

**Builder:** Happy to build that. I'll ask one question at a time until
the requirement is fully clear, then show you a summary to confirm before
I build anything. First: who reads this report, and what do they do with it?

**User:** My manager. She scans it in two minutes to see progress and blockers.

**Builder:** So it must be scannable: progress and blockers up front.
Next: what exactly do you paste in — raw task titles, times, notes?

**User:** Task titles with Done/Doing status, sometimes rough notes.
No times.

**Builder:** Got it. Do you have one past report you liked, that I can
use as the format example?

**User:** Yes — [pastes last week's report]. Keep that structure:
Done / Doing / Blocker, short lines with numbers.

**Builder:** Perfect, that's our output template. One more: what should
the skill do when a task has no clear status or the notes are vague?

**User:** Ask me, don't guess. And never invent numbers I didn't give.

**Builder:** Noted as a hard rule. Last one: where will you use this —
a coding agent with files, or paste into a chat AI?

**User:** Chat AI mostly. Maybe Claude Code later.

### Ledger
| Item | Status |
|---|---|
| Reader: manager, 2-minute scan, progress + blockers | Confirmed |
| Input: task titles + Done/Doing + rough notes, no times | Confirmed |
| Output: Done / Doing / Blocker, short lines, numbers, past report as template | Confirmed |
| Vague input → ask, never guess or invent numbers | Confirmed |
| Surface: paste-in chat first, SKILL.md folder too | Confirmed |
| Report language: English (matches past report) | Assumed default |
| Name: `weekly-report-writer` | Assumed default |

### Confirmation gate
**Builder:** Summary: **weekly-report-writer** — you paste tasks and
notes; it returns a Done / Doing / Blocker report in your manager's
format, short lines with your numbers only, and asks instead of guessing
when something is unclear. Delivered as a paste-in prompt plus a skill
folder for later. **Confirm and I'll build it — or what should change?**

**User:** Confirm.

### Build (only after the gate)
**Builder:** Built. Now testing with three cases: a normal week, a week
with a blocker, and a deliberately vague list. Case 3 is the important
one — the skill asked two clarifying questions instead of inventing
progress. One fix needed: it merged two tasks into one line; added a
"one task per line" rule and re-ran — pass. Validation script: all
checks pass.

**Result:** `weekly-report-writer/` + `PROMPT.md`, eval cases recorded
with the failure and fix, ready to paste into any chat AI.
