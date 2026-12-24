---
name: education-data-compliance
description: "US K-12 student data and EdTech privacy: FERPA, COPPA, SOPPA"
---

# education-data-compliance

US **K-12** student-data and AI-in-education compliance, distilled into a routing hub for builders. Route to **one** reference per task, read it fully, then produce its artifact (a decision, a checklist verdict, contract clauses, or a redesign). Verified against authoritative sources (FERPA/PTAC, FTC COPPA, US Dept of Ed) as of mid-2026; COPPA and ADA Title II dates re-checked 2026-10-08. Re-check time-sensitive items (ADA Title II interim rule status, federal AI EO status, NDPA version).

> **Not legal advice.** This guides engineering and product decisions. Anything touching identifiable student PII goes past counsel and a signed district Data Privacy Agreement before it ships.

## The mental model (read this first, every time)

1. **Whose data?** Staff-only or **de-identified/aggregated** student data â†’ light load. **Identifiable** student data â†’ the full regime. **Under-13** student data â†’ COPPA on top.
2. **The spine is FERPA.** EdTech vendors operate under the **"school official exception"**: we're a contractor doing the school's job, on its leash, using data only for the contracted purpose, with **no secondary use and no redisclosure**. Everything else layers on this.
3. **The governing rule for AI:** student PII may **not** be used to train models, build profiles, or for advertising without explicit written authorization. A third-party LLM call is a *disclosure* â€” it must be inside the contracted purpose, in the DPA, and flowed down to the LLM vendor (no-training / zero-retention terms).
4. **The cheat code:** legal load scales with student-PII exposure. **De-identify, aggregate, or keep it teacher-authored** and most rules relax. Ship the no-PII workflows first.

## Quick routing

| User cue / task | Reference |
|---|---|
| "Is this compliant?", general EdTech feature review, education records, the school-official exception, directory info, redisclosure, HIPAA-vs-FERPA for school health records | `references/ferpa-school-official-exception.md` |
| Under-13 students entering data, parental consent, verifiable parental consent, the school-authorization mechanism, the 2025 amended COPPA Rule (in force since April 22, 2026), no ads/profiling/training on kids' data, retention limits | `references/coppa-children-under-13.md` |
| Student surveys, SEL/wellness/climate screeners, protected categories, marketing use of student data | `references/ppra-surveys.md` |
| IEP / 504 / special-education records, the highest-sensitivity tier, hardened-build requirements, disability non-discrimination | `references/idea-special-education.md` |
| State laws (SOPIPA, NY 2-d, IL SOPPA, etc.), signing DPAs, the SDPC National Data Privacy Agreement (NDPA), breach-notification timelines, how to satisfy a specific district | `references/state-laws-and-dpas.md` |
| Using AI on/about students, US Dept of Ed developer guidance, bias/civil-rights (Title VI/IX/504), human-in-the-loop, de-identifying before LLM calls, transparency, federal AI EO posture | `references/ai-in-education.md` |
| Accessibility, WCAG 2.2 AA, Section 504/ADA Title II/Section 508, VPAT, procurement gate, deadlines | `references/accessibility-wcag.md` |
| "Can we ship this?", pre-launch sign-off, what to check before a pilot | `references/product-compliance-gate.md` |

## How to apply

1. Match the request to a routing row.
2. Read that reference in full.
3. Produce its artifact: a **compliance verdict + the specific gate(s) the feature must pass**, a **redesign** to a lower-PII shape if it can't pass, or the **contract clauses / consent flow** required.
4. If the task spans regimes (e.g., an under-13 AI tutor), read the relevant references and combine â€” COPPA + FERPA + the AI overlay commonly travel together.
5. Default to the **PII-minimizing** option. When in doubt, recommend de-identification/aggregation over building consent machinery.

## Common failure modes this skill prevents

- Treating school authorization as a blanket COPPA waiver (it covers *educational use only* â€” not ads, profiling, or AI training).
- Sending raw student work to an LLM that trains on inputs (a redisclosure + secondary-use violation).
- Assuming school health/counseling records are HIPAA (they're usually FERPA education records).
- Shipping an inaccessible product into a district (WCAG/VPAT is a procurement gate).
- Building IEP/504 or discipline-prediction features as an MVP (highest-sensitivity + civil-rights exposure â€” harden first, or don't).
- Forgetting the operational reality: you sign **DPAs district-by-district** (use the SDPC NDPA).
