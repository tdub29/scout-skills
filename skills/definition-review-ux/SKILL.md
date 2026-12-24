---
name: definition-review-ux
description: "Design the propose, review and approve flow for governed definitions"
---

# Definition review UX

For an internal tool where people propose a change to a governed definition and someone else approves it. Layout craft (spacing, depth, color world) comes from `interface-design`; correctness rules (no dead controls, contrast) from `anti-slop-design`; what a metric spec must contain from `semantic-layer-governance`. This skill covers the review flow itself.

**Evidence tags.** `[Doc]` design-system or platform documentation. `[Paper]` empirical study. **Own judgement** marks a rule built on the cited facts but not stated by them. Sources with dates are in `references/sources.md`.

## 1. Statuses

| # | Rule | Source |
|---|---|---|
| 1.1 | Start with the fewest statuses that might work: "The more you add, the harder it is for users to remember them." Own judgement: four cover a definition's life (Draft, In review, Certified, Deprecated). | [Doc] GOV.UK tag |
| 1.2 | Status words are adjectives, sentence case, short. Never verbs, so nobody thinks the tag does something. | [Doc] GOV.UK tag; complete multiple tasks |
| 1.3 | Tags are never links or buttons. Users clicked dark tags thinking they were buttons; GOV.UK moved to a light background and dark text. Make the whole row the link instead. | [Doc] GOV.UK tag; task list |
| 1.4 | GOV.UK styles "Completed" as plain black text "to draw more attention to tasks that require action". Own judgement: by the same logic show Certified quietly and Draft or In review in color. | [Doc] GOV.UK complete multiple tasks |
| 1.5 | Red only for errors: "Do not use the red background colour for any status text except errors." | [Doc] GOV.UK complete multiple tasks |
| 1.6 | Never color alone; the word carries the meaning. Keep one color per status everywhere it appears. | [Doc] GOV.UK tag |
| 1.7 | A blocked item says so ("Cannot start yet": grey text, row not linked) rather than hiding. | [Doc] GOV.UK complete multiple tasks |

## 2. Showing a definition

| # | Rule | Source |
|---|---|---|
| 2.1 | A definition is key facts, so use a summary list: key, value, optional Change action. Tabular data goes in a table, not a summary list. | [Doc] GOV.UK summary list |
| 2.2 | Many definitions of the same kind: one summary card each, with a unique short title and at most 2 to 3 header actions. Do not use cards for a small amount of information. | [Doc] GOV.UK summary list |
| 2.3 | A missing required value shows as a link to the field that fills it; a skipped optional value shows "Not provided". | [Doc] GOV.UK summary list; check answers |
| 2.4 | Change links carry visually hidden text naming the field, so screen reader users do not hear "Change" out of context. | [Doc] GOV.UK summary list |
| 2.5 | Put the fields a reviewer needs to judge (definition, binding, caveats, owner) before the fields they skim (synonyms, tags). | Own judgement |

## 3. Proposing a change

| # | Rule | Source |
|---|---|---|
| 3.1 | End every edit on a check-answers step: everything entered, a Change link per section, and a submit button named for its action ("Send for review"). It gives a second chance to catch errors before submitting. | [Doc] GOV.UK check answers |
| 3.2 | Make clear nothing is final until confirmed, and return the user to the check step after any change instead of replaying the form. | [Doc] GOV.UK check answers |
| 3.3 | Pre-populate what the person already entered when they come back to change it. | [Doc] GOV.UK check answers; summary list |
| 3.4 | Keep the change small. One definition per change request reviews faster and merges cleanly. | Own judgement |
| 3.5 | Run the machine checks on save, not on submit: missing required fields, unresolved references, failed tests. Show them inline next to the field. | Own judgement |

## 4. Reviewing

| # | Rule | Source |
|---|---|---|
| 4.1 | In Microsoft's study, finding defects remained the main motivation for review, but reviews were less about defects than expected, with knowledge transfer, team awareness and alternative solutions as added benefits; understanding the change was the key need and was "not met by current tools". Own judgement: so show before and after per field, not two full documents. | [Paper] Bacchelli and Bird 2013, DOI 10.1109/ICSE.2013.6606617 |
| 4.2 | Three outcomes, as in GitHub: Comment (feedback, no decision), Approve ("ready to merge"), Request changes (feedback "the author should address before merging"). | [Doc] GitHub pull request reviews |
| 4.3 | The author cannot approve their own change: "Pull request authors cannot approve their own pull requests." Name reviewers per area, the way CODEOWNERS requests owners automatically when their files change. | [Doc] GitHub approving with required reviews; pull request reviews |
| 4.4 | A new edit after approval resets the approval. GitHub offers this as an optional protected-branch setting: "dismiss stale pull request approvals when commits are pushed that affect the diff". Own judgement: make it the default for governed definitions. | [Doc] GitHub protected branches |
| 4.5 | Every decision records who, when and why, and the history is visible on the item. | Own judgement |
| 4.6 | A destructive action (deprecate, delete) gets a warning or a confirmation step. | [Doc] GOV.UK summary list ("consider adding a warning or asking the user for confirmation") |

## 5. States every screen needs

Loading, empty and error states for every data view (`interface-design` SKILL.md). Own judgement: also a "nothing changed" state for a review with no diff, and an empty queue that says what fills it ("No changes waiting for review").

## 6. Anti-patterns

- A status tag styled as a button, or a button styled as a status.
- More statuses than people can remember; a status per edge case.
- Red used for "Draft" or "Deprecated".
- An approve button available to the author.
- A review screen showing the whole document twice instead of the changed fields.
- Submitting straight from the form with no check step.

## 7. Checklist

1. Four or fewer statuses, adjectives, sentence case, word plus color.
2. Tags not clickable; rows are.
3. Each definition is a summary card; missing required values link to their field.
4. Edits end on a check step with a named submit button.
5. Review shows field-level before and after.
6. Comment, Approve, Request changes; author cannot approve.
7. Approval resets on any new edit.
8. History of decisions on the item.
9. Loading, empty and error states designed.
