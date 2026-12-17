---
id: TASK-1
title: Add write-documentation skill with a central .werkbank.yaml
status: Done
assignee:
  - '@claude'
created_date: '2026-12-17 20:33'
updated_date: '2026-12-17 20:53'
labels: []
dependencies: []
type: feature
ordinal: 1000
---

## Description

<!-- SECTION:DESCRIPTION:BEGIN -->
Two nearly identical skills wrote user and project documentation. They drifted apart and carried project internals that must not reach this public repo. One configurable skill keeps every documentation to one standard (Diátaxis) while path, audience, language and special page forms stay with the project.
<!-- SECTION:DESCRIPTION:END -->

## Acceptance Criteria
<!-- AC:BEGIN -->
- [x] #1 The skill reads its documentations from .werkbank.yaml in the project root and asks which one is meant when the request does not say
- [x] #2 A missing config leads to a draft that is written only after consent; an invalid config stops the run without writing
- [x] #3 Pages follow the Diátaxis types and fit the configured audience and language
- [x] #4 SIEM use cases are written only where the siem feature is enabled, with ATT&CK in the metadata
- [x] #5 No internal names from the source skills appear in versioned files
- [x] #6 Test runs with skill-creator compare results with and without the skill
<!-- AC:END -->

## Implementation Plan

<!-- SECTION:PLAN:BEGIN -->
1. Write SKILL.md, references/diataxis.md, references/siem.md
2. Document skill and config in README, bump version to 0.2.0
3. Test with skill-creator on copies (synthetic project, grimoire), refine with user feedback
4. Measure description triggering once
5. Validate, finalize, commit locally
<!-- SECTION:PLAN:END -->

## Implementation Notes

<!-- SECTION:NOTES:BEGIN -->
Skill, references, README, version 0.2.0 and evals written. Test round 1 found a gap: a request asking for both reasons and limits got only the explanation; fixed and confirmed in round 2 (writing cases 1-4: 23/23 checks with skill, 16/23 without, one run each). Triggering with the real plugin: 30/30 runs as expected. skill-creator run_eval is misleading here: it counts any run that looks at the project first as a miss. Open: user review of the results in the viewer, then finalize and commit.

Round 3 after user review: effects the code does not show are marked on the page itself, and SIEM pages link to the response right below the metadata. Both cases rerun, 7/7 and 8/8 checks.
<!-- SECTION:NOTES:END -->

## Final Summary

<!-- SECTION:FINAL_SUMMARY:BEGIN -->
Added the write-documentation skill: one Diátaxis-based skill for several documentations, configured per project in .werkbank.yaml, with siem as the first feature. Replaces two separate skills; their project internals stay out of this repo. Verified with skill-creator in three rounds (one run per case and round) and 30/30 trigger runs with the real plugin. README documents skill and config, version 0.2.0. Limits: no schema validation script for the config, no migration of the old config files.
<!-- SECTION:FINAL_SUMMARY:END -->
