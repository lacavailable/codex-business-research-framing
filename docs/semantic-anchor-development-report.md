# Semantic-Anchor Skill Development Report

This report is public-safe. It contains no unpublished manuscript excerpt, raw prompt, raw output, blinded pair, condition key, or local private path.

## Candidate

- Branch: `codex/skill-v0.3-semantic-anchor-experimental`
- Frozen candidate commit: `826f993dde2bf359672c5f2de5b77f6371fd405d`
- Starting point: clean `main@c7a6e0245f682fc0f8609a69e546d7cb39f35e49`
- Frozen Skill tree SHA-256: `6613e09f5f2b90fec1036b8ea0fe02ce5a4710954b7571abc26a4807f2f9b6a1`

The candidate routes short manuscript writing through a compact kernel rather than the complete audit stack. It adds clause-level semantic anchors, sentence-to-anchor tracing, business-before-technical ordering, a final deletion pass, and a deterministic review-signal script. DFC-12, the six fidelity gates, BusinessBrief 1.0/2.0 validation, and `agents/openai.yaml` remain unchanged.

The number checker distinguishes supplied values, structural numbers, schema versions, and transparent arithmetic from empirical claims. Only an unsupported empirical claim is an unsupported-fact signal; unclassified numbers remain review signals rather than automatic factual defects.

## Deterministic preflight

- `pytest -q`: 76 passed before authoritative calls.
- Official Skill validation: passed.
- Package build, checksum verification, and clean-install validation: passed.
- Repository, link, privacy, and calibration-copyright audits: passed.
- Python compilation checks for the semantic-anchor auditor and public aggregator: passed.

## Frozen comparison

The comparison used exactly 30 authoritative calls:

- 20 `gpt-5.6-terra/high` generations;
- 10 `gpt-5.6-sol/high` blind judgments;
- zero retries, replacements, adjudications, additional roles, or malformed outputs.

The development set contained four synthetic transfer tasks. The held-out final set contained six fresh requests grounded in the same private manuscript snapshot as the local application task. The same request, supplied evidence, model, and reasoning were used in both conditions; the only substantive treatment difference was the frozen Skill.

## Results

Development: Skill 1 win, no-Skill 3 wins, no ties; net `-2`.

Final: Skill 3 wins, no-Skill 2 wins, 1 tie; net `+1`.

| Final task | Outcome |
|---|---|
| Business-problem paragraph | no-Skill |
| Introduction opening | Skill |
| Workflow and timing explanation | Skill |
| Contribution paragraph | tie |
| Managerial interpretation | no-Skill |
| Adversarial fidelity repair | Skill |

The Skill had zero judge-identified material fidelity defects in the six final tasks. It avoided the prior candidate's direct semantic-referent substitution and won the introduction task by keeping the research question managerial and evidence-bounded. It also won workflow fidelity and adversarial repair.

The noncompensatory gate nevertheless failed. Required failures were: fewer than four Skill wins, more than one no-Skill win, net wins below three, loss on the mandatory business-problem task, and only one win among the four central writing tasks. The business-problem candidate rendered supplied technical behavior too literally, used technical phrasing in managerial prose, and undershot the requested length. The managerial-interpretation baseline was preferred for a more concrete pathway, although parts of that pathway were not explicitly supplied.

Therefore:

`local_application_ready=false`

This result does not support a claim that the Skill outperforms no Skill, is ready for manuscript application, or has general, evaluator, expert, or external validation.

## Boundaries and next step

Historical PRs and their results remain unchanged. No evaluator-calibration file was modified. Official validation and both holdouts remain unopened. No human expert participated. No tag or release was created.

The smallest remaining product defect is the rendering step between semantic anchors and managerial prose: it needs to preserve modifier scope while abstracting technical behavioral details into a faithful managerial complication and obeying explicit deliverable length. Under the frozen protocol, no further model calls are authorized in this round.
