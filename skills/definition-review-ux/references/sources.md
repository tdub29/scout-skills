# Sources for definition-review-ux

Every source cited in `SKILL.md`. All read 2026-10-20.

**Tiers:** 1 = design system or platform documentation. 2 = paper with data. 3 = repository. 4 = practitioner write-up.

## Tier 1

| Source | URL | Depth | Settles |
|---|---|---|---|
| GOV.UK Design System, Tag | https://design-system.service.gov.uk/components/tag/ | full page | few statuses, adjectives, not interactive, color not alone, users clicked tags as buttons (1.1, 1.2, 1.3, 1.6) |
| GOV.UK Design System, Task list | https://design-system.service.gov.uk/components/task-list/ | full page | whole row linked, sentence case, completed shown as plain text (1.3, 1.4) |
| GOV.UK Design System, Complete multiple tasks | https://design-system.service.gov.uk/patterns/complete-multiple-tasks/ | full page | status set and styling, red for errors only, cannot start yet (1.2, 1.4, 1.5, 1.7) |
| GOV.UK Design System, Summary list | https://design-system.service.gov.uk/components/summary-list/ | full page | key facts, summary cards, missing values, hidden link text, confirm serious actions (2.1 to 2.4, 3.3, 4.6) |
| GOV.UK Design System, Check answers | https://design-system.service.gov.uk/patterns/check-answers/ | full page | check step before submit, change links, return to check page, named submit (2.3, 3.1 to 3.3) |
| GitHub Docs, About pull request reviews | https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/reviewing-changes-in-pull-requests/about-pull-request-reviews | full page | Comment, Approve, Request changes; required reviews; CODEOWNERS requests (4.2, 4.3) |
| GitHub Docs, Approving a pull request with required reviews | https://docs.github.com/en/pull-requests/collaborating-with-pull-requests/reviewing-changes-in-pull-requests/approving-a-pull-request-with-required-reviews | full page (read by the fresh-lens verifier) | authors cannot approve their own pull requests (4.3) |
| GitHub Docs, About protected branches | https://docs.github.com/en/repositories/configuring-branches-and-merges-in-your-repository/managing-protected-branches/about-protected-branches | full page (read by the fresh-lens verifier) | optional dismissal of stale approvals (4.4) |

GOV.UK research notes are summaries on the component pages, not published studies; the GDS team states several assumptions are untested (task list page).

## Tier 2

| Id | Source | Depth | Settles |
|---|---|---|---|
| DOI 10.1109/ICSE.2013.6606617 | Bacchelli and Bird 2013, Expectations, Outcomes, and Challenges of Modern Code Review, ICSE (Microsoft; observation, interviews, survey, hundreds of classified comments) | abstract | understanding is the key need; defects a smaller share than expected (4.1) |
| DOI 10.1145/3183519.3183525 | Sadowski et al. 2018, Modern Code Review: A Case Study at Google, ICSE-SEIP (12 interviews, 44 survey responses, 9 million reviewed changes) | abstract | read as context; the abstract carries no numbers usable as a rule, so it is not cited in a rule |

Paper search: OpenAlex lookup by DOI for both; abstracts read through OpenAlex `abstract_inverted_index`. Read 2, cited 1.

## Local skills cited

`interface-design` SKILL.md (states), `anti-slop-design` SKILL.md, `semantic-layer-governance` section 5.2.

## Registry skills screened for this gap

The scout's registry search (2026-10-20) found review-workflow and form-UX candidates with fewer than 25 installs; none was read as fitting. No tier 3 or 4 source is cited.
