# Skill catalog

Browse by the task you want to do. Each bundle has one primary category for navigation; categories make no authorship or licensing claim.

839 skill bundles across 15 categories. Descriptions come from SKILL.md frontmatter and are shortened for browsing.

| Category | Bundles |
| --- | ---: |
| [Sports and fantasy](sports-and-fantasy.md) | 23 |
| [Finance and trading](finance-and-trading.md) | 65 |
| [Careers and job search](careers-and-job-search.md) | 26 |
| [Security and compliance](security-and-compliance.md) | 43 |
| [Animation and web effects](animation-and-web-effects.md) | 51 |
| [Images, video and audio](images-video-and-audio.md) | 44 |
| [Design and interfaces](design-and-interfaces.md) | 97 |
| [Data and analytics](data-and-analytics.md) | 65 |
| [Marketing and growth](marketing-and-growth.md) | 82 |
| [Agents, skills and workflows](agents-skills-and-workflows.md) | 74 |
| [Software engineering](software-engineering.md) | 83 |
| [Business, product and operations](business-product-and-operations.md) | 50 |
| [Writing and documents](writing-and-documents.md) | 37 |
| [Personal health and productivity](personal-health-and-productivity.md) | 14 |
| [Research and decisions](research-and-decisions.md) | 85 |

## Recorded origins

| Label | Bundles |
| --- | ---: |
| Imported; modification history unverified | 543 |
| Adapted from recorded sources | 120 |
| Local creation claim; unverified | 128 |
| Origin unresolved | 48 |

These labels describe recorded provenance, not license clearance or certified original authorship. Each category lists recorded upstream source links and revisions where available. See [provenance](../../PROVENANCE.md), [third-party notices](../../THIRD_PARTY_NOTICES.md), and [how to review and update skills](../UPDATING.md).

## Search or rebuild

For overlapping topics, use the local ranker from the repository root:

```sh
python scripts/find-local-skill.py "your task" --top 8
python scripts/build-catalog.py
python scripts/build-catalog.py --check
```

The generator uses skill frontmatter, provenance records and ordered lexical category rules. Results are deterministic; categories guide browsing rather than replacing a read of the skill itself.
