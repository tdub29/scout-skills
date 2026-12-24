---
name: label-maturity
description: "Handle right-censored labels and outcomes that resolve after a decision"
metadata:
  version: "0.1.0"
---

# Label Maturity

## Overview

A label that resolves after the decision is right-censored until its window
closes. A rookie's best season within years 1 to 3 is unknown until year 3 ends;
a money call's excess return is unknown until its horizon passes. Training or
scoring on open windows does two kinds of damage: the labels lean toward
outcomes that show early, and the present leaks into the past, because a row
whose window was still open at decision time is scored with information nobody
had then (temporal leakage, type L3.1 in Kapoor and Narayanan, Patterns 2023 [V]).

This skill makes maturity a written rule, asserted in code, before the first fit.

Citation tags: **[V]** verified against the primary paper, abstract or official
docs; **[S]** checked only through a secondary summary; **[K]** background
knowledge, a lead to verify before citing it to others.

---

## When to Use

Use when the label resolves after the decision:

- careers and multi-season outcomes (prospects, draft classes, player development);
- season-long or multi-week targets scored at a decision inside the window;
- prospective lists frozen now and scored later (rankings, boards, picks);
- money calls scored as excess return at a horizon;
- any target defined over a window that ends after decision time T.

Do **not** use when:

| Need | Go instead |
|---|---|
| The label is known at the event (a game result, same-day settlement); plain forward splits suffice | `validation-design` |
| Defining the target, gray zones and the proxy argument | `provost-data-science-for-business` (target and label design) |
| Feature legality at T | `feature-rules`, `leakage-audit` |
| Fold geometry, grouping, nested tuning | `validation-design` |
| How many resolved units a claim needs | `statistical-modeling` (power card) |

---

## Rules

1. **Closed windows only.** A row enters training only when its label window
   closed on or before the decision time of the unit being scored, and a row is
   scored only after its own window has closed. Open rows are excluded, or
   reported as provisional with their maturity share; they are never filled.
2. **Embargo equal to the label window, derived from the target.** Compute each
   row's label resolution date in the code that builds the label, not from a
   separately typed constant, and assert that no training label resolves after
   the scored unit's decision time. When the decision precedes a cohort's first
   season and the window covers that season and the next W - 1, the last
   trainable cohort for cohort c is c - W; derive it from dates anyway. The
   embargo comes from the actual availability delay (`validation-design`).
3. **Fixed-horizon targets, or survival models when horizons vary.** "Career
   total so far" measures cohorts over different lengths. Fix the horizon (for
   example best season within years 1 to 3) so every cohort is measured the same
   way, or fit a survival (time-to-event) model that treats open windows as
   censored. Recent cohorts are right-censored, and samples of finished careers
   only distort the outcome (FiveThirtyEight's career-length-by-round analysis
   counted only players already retired [S]); fixed-horizon targets or survival
   models avoid it.
4. **A maturity table per cohort.** For each class, season or cohort: rows, rows
   with a resolved label, share mature, and the date the last label resolves. It
   goes into the pre-fit record and is rechecked before every scoring.
5. **A resolution date per prospective item, and a "no claim before" date.**
   Every frozen prospective item carries the date its label resolves. The list
   carries the date (a year is enough when units are seasons) by which enough
   replication units resolve to reach the power card's required count; before
   that date its status is "open", neither a win nor a loss. Write each item as
   a resolvable question with a criterion and a date
   (`tetlock-superforecasting`, keep score).
6. **Suspended, postponed or cancelled events are dated at completion.** An
   outcome is dated when it became known (a suspended game completed weeks later
   carries the completion date), so cutoffs and as-of joins use the date the
   outcome existed. Cancelled, tied and no-contest events follow a written rule
   (`leakage-audit`, target and time checks).
7. **A money call's label is excess return against a named benchmark at the
   registered horizon, with a resolution date.** It is the position's total
   return minus the benchmark's total return from the call's timestamp to the
   horizon. The call states its probability of beating the benchmark and its
   expected excess, so it can be scored by Brier (`calibration-check`) and by
   realized excess. A call with no benchmark or horizon has no label and cannot
   be scored.
8. **Exclusions only by a written rule, applied to every cohort before scoring.**
   Never edit a holdout cohort after its outcomes are known. A rule written after
   outcomes were seen makes every earlier result on that window exploratory; the
   rerun gets a new experiment record linked to the old one (`experiment-log`,
   invalidation).
9. **Label vintages.** Record each label's source and the date it was read. A
   later correction is appended with its date, never written over the old value.

Read [maturity_rules.md](references/maturity_rules.md) for the code (resolution
dates, the embargo assert, the maturity table, the "no claim before" date), the
survival option, overlapping windows in time series, the money-call label spec
and a worked synthetic example.

---

## Workflow

1. Write the label spec: entity, decision time T, window, positive, negative,
   gray-zone and exclusion rules, expected prevalence
   (`provost-data-science-for-business`, target and label design).
2. Derive each row's resolution date from that spec in code.
3. Build the maturity table per cohort; drop or flag open rows.
4. Put the embargo assert in every fit and every experiment script.
5. For prospective items, record resolution dates and the "no claim before"
   date from the power card.
6. Write the event-dating and exclusion rules before any score.
7. Copy the maturity rule, the assert's file and line, and the maturity table
   into the pre-fit record.

---

## Output Contract

- [ ] Label spec with its window and resolution-date rule
- [ ] Maturity table per cohort with share mature
- [ ] Embargo derived from the label window and asserted in code (file and line named)
- [ ] Fixed-horizon or survival target chosen, with the reason
- [ ] Resolution date per prospective item and a "no claim before" date
- [ ] Event-dating rule (completion date) and written exclusion rules
- [ ] For money calls: benchmark, horizon, resolution date, stated probability and expected excess

---

## Anti-Patterns

| Anti-pattern | Why it fails | Repair |
|---|---|---|
| Training on cohorts whose windows are still open | labels lean toward early outcomes; the future leaks into the past | closed windows only, asserted |
| An embargo typed by hand (1) while the label window is 3 | open labels slip into training | derive the embargo from the target definition |
| "Career so far" as the target | cohorts measured over different lengths | fixed horizon or survival model |
| Finished-only samples (retired players, closed accounts) | survivorship distorts the outcome | survival model with censored rows, or a fixed horizon |
| Dating a suspended game at its scheduled start | the outcome appears before it existed | date at completion |
| Excluding a player or event from a holdout after seeing outcomes | the test is edited to fit the result | written rule before scoring, applied to every cohort |
| Claiming a prospective list before it resolves | an interim mark reported as a result | status "open" until the resolution date |
| A money call with no benchmark or horizon | nothing to score | register benchmark, horizon and resolution date with the call |

---

## Related Skills

| Need | Skill |
|---|---|
| Target, gray zones, proxy argument | `provost-data-science-for-business` |
| Leakage audit | `leakage-audit` |
| Feature legality | `feature-rules` |
| Splits, embargo, nested tuning | `validation-design` |
| Power card and "no claim before" count | `statistical-modeling` |
| Scoring probability calls | `calibration-check` |
| Records and invalidation | `experiment-log` |
| Resolvable forecasts | `tetlock-superforecasting` |
