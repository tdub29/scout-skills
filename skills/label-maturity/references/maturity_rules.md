# Maturity Rules

Code and detail for the rules in SKILL.md. Tags: [V] verified against the
primary paper, abstract or official docs; [S] secondary summary only; [K]
background knowledge, a lead to verify before citing.

## 1. Resolution dates come from the target definition

Write the label window once, in the code that builds the label, and derive every
row's resolution date from it. A second, hand-typed embargo constant drifts from
the target the first time someone changes the window.

```python
import numpy as np
import pandas as pd

LABEL_WINDOW_SEASONS = 3          # the target: best season within seasons 1 to 3 after entry
SEASON_END = {s: pd.Timestamp(f"{s + 1}-02-15") for s in range(2000, 2040)}   # date the season's last game is final

def label_resolves_on(entry_season):
    """Date each row's label resolves: the end of its cohort's last window season."""
    return entry_season.map(lambda s: SEASON_END[s + LABEL_WINDOW_SEASONS - 1])
```

Replace `SEASON_END` with the real dates the outcome source finalizes (stat
corrections included), not the calendar end of the season.

## 2. The embargo assert

Every fit and every experiment script runs this before fitting, against the
decision time of the unit being scored:

```python
def assert_closed_windows(train, decision_time, col="label_resolves_on"):
    """Fail if any training label resolves after the scored unit's decision time."""
    late = train[train[col] > decision_time]
    if len(late):
        raise AssertionError(f"{len(late)} training labels resolve after {decision_time.date()}")
```

Name the file and line of this assert in the pre-fit record. A split helper that
takes an embargo argument derives it from `LABEL_WINDOW_SEASONS`; it never
defaults to 1.

## 3. The maturity table

```python
def maturity_table(rows, as_of, cohort="entry_season", col="label_resolves_on"):
    """Rows, resolved rows, share mature and last resolution date per cohort."""
    return (rows.assign(mature=rows[col] <= as_of)
                .groupby(cohort)
                .agg(rows=("mature", "size"), mature_rows=("mature", "sum"), last_resolves=(col, "max"))
                .assign(share_mature=lambda t: t["mature_rows"] / t["rows"]))
```

A cohort below 100% mature is excluded from training and scoring, or reported as
provisional with its share; it is never mixed silently with mature cohorts.

## 4. Fixed horizon or survival model

| Situation | Choose |
|---|---|
| The decision needs a fixed-window outcome and enough cohorts have matured | fixed-horizon target |
| Censoring is heavy and recent cohorts carry the signal | survival (time-to-event) model with open windows censored |
| The question is how long until an event | survival model |

Recent career outcomes are right-censored; analyses of finished careers only
distort career length, and fixed-horizon targets or survival models avoid it
(FiveThirtyEight's career-length-by-round piece counted only retired players
[S]). For survival work, a Kaplan-Meier curve describes the censored outcome and
a Cox or parametric survival model adds covariates [K]. Either way the decision
time, the entry date and the censoring date are columns, not assumptions.

## 5. Prospective items and the "no claim before" date

Each frozen prospective item records the date its label resolves. A replication
unit (a class, a season) resolves when its last item does. The claim date is the
date by which the power card's required number of units has resolved
(`statistical-modeling`, power card reference):

```python
def no_claim_before(items, units_required, unit="entry_season", col="label_resolves_on"):
    """Date by which units_required replication units have fully resolved, or None if never."""
    unit_dates = items.groupby(unit)[col].max().sort_values()
    return unit_dates.iloc[units_required - 1] if len(unit_dates) >= units_required else None
```

`None` means the list alone can never reach the required count: pool it with
later lists, redesign it, or mark it monitor-only before freezing it. Each item
is a resolvable question with a criterion and a date (`tetlock-superforecasting`,
keep score); an interim read is neither a win nor a loss (`experiment-log`, look
budget reference).

## 6. Event dating and exclusions

- Date each outcome at the moment it became known. A suspended or postponed game
  completed later carries the completion date; as-of joins and training cutoffs
  use that date.
- Cancelled, tied, forfeited and no-contest events follow a rule written before
  scoring (`leakage-audit` asks whether canceled, tied and incomplete events are
  handled).
- Exclusion rules are written before scoring and applied to every cohort, the
  holdout included:

```text
exclusion rule | written at (UTC, commit) | applies to (all cohorts) | rows excluded per cohort | reason
```

A rule written after outcomes were seen turns every earlier result on that
window exploratory, and the rerun gets a new experiment record linked to the
old one.

## 7. Money-call labels

```text
call_id | timestamp (UTC) | instrument | benchmark | horizon | resolves on | P(excess > 0) | expected excess (range) | action taken | source run
label at resolution: instrument total return minus benchmark total return, timestamp to resolution
```

Score the stated probability by Brier against the realized sign of the excess
(`calibration-check`) and the expected excess against the realized excess. A
call with no benchmark, horizon or stated probability has no label.

## 8. Overlapping label windows in time series

When labels span several periods (multi-day returns, rolling targets, calls with
horizons that overlap), consecutive rows share outcome days. Purge training rows
whose label windows overlap the test window and embargo the rows right after it
(Lopez de Prado, Advances in Financial Machine Learning, 2018 [K]). Purging
matters only when label windows overlap; it is not a generic requirement.
Overlapping calls are also not independent evidence: count independent calls by
non-overlapping horizons, or use intervals clustered on the overlap
(`statistical-modeling`, few-cluster interval reference).

## 9. Worked synthetic example

Cohorts 2015 to 2025, four rows each, label window three seasons, every season
final on February 15 of the next year (the code in sections 1 to 5, computed):

- Scoring cohort 2025 at its decision on 2025-04-24: cohort 2022's labels
  resolved on 2025-02-15 and cohort 2023's resolve on 2026-02-15, so the last
  trainable cohort is 2022 (2025 minus the three-season window). Training on
  cohorts through 2023 makes the assert fire: "4 training labels resolve after
  2025-04-24".
- The maturity table as of 2026-03-01 shows cohorts through 2023 fully mature
  and cohorts 2024 and 2025 at 0%.
- A prospective list of cohorts 2024 and 2025 reaches two resolved units on
  2028-02-15; a power card asking for five units returns None, so that list must
  be pooled or redesigned before it is frozen.
