# Eval Cases — <skill-name>

> Two kinds of evals: does it **trigger** at the right time, and does it
> produce **good output**? Get user sign-off on cases before running.
> Honest results only: record failures, never cherry-pick.

## A. Trigger evals (~20 queries)
Run each query 3 times in fresh sessions; count it as triggering if it
fires in at least 2 of 3. Split 60/40 train/validation; judge changes by
the validation set. Near-misses must share keywords with real triggers —
obviously-irrelevant negatives test nothing.

| # | Query (as a real user would type it) | Should trigger? | Set | Result (x/3) |
|---|--------------------------------------|-----------------|-----|--------------|
| 1 | <direct request> | Yes | Train | |
| 2 | <indirect / vague phrasing> | Yes | Train | |
| 3 | <different language, if relevant> | Yes | Validation | |
| 4 | <near-miss: similar words, different job> | No | Train | |
| 5 | <near-miss: one-step question> | No | Validation | |
| ... | <expand to ~10 yes + ~10 no> | | | |

**Trigger score:** <passed>/<total> · **Date/model:** <...>

## B. Output evals (start with 2–3, expand from real failures)
Run each case with the skill and without it (or vs the previous version),
in clean contexts. Assertions must be objectively checkable where possible.

### Case 1: <name>
- **Prompt:** <realistic request + any input files>
- **Expected output:** <what good looks like>
- **Assertions:**
  - [ ] <checkable claim, e.g. "asks one question, not a list">
  - [ ] <checkable claim, e.g. "output contains section X">
  - [ ] <checkable claim, e.g. "invents no numbers">
- **With skill:** pass/fail + notes
- **Without skill (baseline):** pass/fail + notes

### Case 2: <name>
- **Prompt:** ...
- **Expected output:** ...
- **Assertions:** ...

## C. Results log
| Date | Model/surface | Skill version | Trigger score | Output cases passed | Notes |
|------|---------------|---------------|---------------|---------------------|-------|
| | | | | | |

Remove assertions that pass both with and without the skill — they test
nothing. Add a new case for every real failure you see in the wild.
