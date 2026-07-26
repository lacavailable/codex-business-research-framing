---
name: frame-business-research-problem
description: Frame, diagnose, compare, map, audit, or rewrite Operations Management, Information Systems, and Operations Research models as concrete business-research problems without changing their mathematical meaning. Use for model-to-business settings, research questions, introductions, assumption audits, scenario rankings, evidence-aware managerial narratives, or managerial implications in OM, IS, OR, and cross-domain analytical research.
---

# Frame Business Research Problem

Preserve research meaning before improving narrative appeal. Treat every plausible story as a candidate, not proof of fit.

## Route first

Choose the requested deliverable before choosing depth.

- For a manuscript paragraph, introduction opening, business-problem statement, research question, contribution paragraph, or concise implication, use the lightweight path in [manuscript-writing-kernel.md](references/manuscript-writing-kernel.md). Do not load the full framework merely to write short prose.
- For diagnosis, scenario comparison, model mapping, assumption audit, full manuscript audit, or a requested structured record, use the deep-audit path below.
- Use `full-audit` only when explicitly requested. Otherwise return the smallest complete deliverable and put usable prose first.

## Lightweight writing path

1. Build the invisible clause-level anchors defined in [semantic-anchor-contract.md](references/semantic-anchor-contract.md).
2. For business-facing prose, map admitted anchors through [managerial-abstraction.md](references/managerial-abstraction.md). Use no abstraction stronger than its anchors.
3. Build the compact [sentence-plan contract](references/sentence-plan-contract.md), then render from the plan.
4. Preserve each anchor's subject, relation, object, timing, scope, provenance, modifier attachment, and causal strength.
5. Establish the business problem before any technical contribution.
6. Trace every visible factual or mechanistic clause to its anchors and abstraction, then delete unsupported glue, avoidable technical detail, and repeated conclusions.

Never use `not_supplied` material to make a story more vivid. Do not turn a formulation property, integer-solution validity, solver result, proof, or compiler into the managerial research question.

Choose `authoring` for new prose and `repair` for an existing draft. In repair mode, preserve correct natural wording and make only necessary fidelity, evidence, scope, organization, length, or clear prose repairs. When a user gives an exact range or maximum, treat it as hard and run the deterministic word-count check after one internal expand-or-compress pass.

## Deep-audit path

1. Select one mode: `create`, `diagnose`, `rewrite`, `compare-scenarios`, `map-model-to-business`, `audit-assumptions`, `draft-introduction`, or `draft-managerial-implications`.
2. Classify readiness with [input-readiness.md](references/input-readiness.md). Record missing information; never invent it.
3. Freeze objective, decisions, states, parameters, uncertainty, observations, constraints, timing, mechanism, outcomes, and derived quantities.
4. Complete the unchanged DFC-12 and all six gates using [framework.md](references/framework.md). Set `ineligible` if any gate fails and `not_assessed` if a material gate is unknown.
5. Map the model with [model-to-reality-mapping.md](references/model-to-reality-mapping.md), then apply [literature-grounded-framing.md](references/literature-grounded-framing.md) and [scholarly-positioning.md](references/scholarly-positioning.md) only after fidelity is eligible and the requested deliverable needs them.
6. For setting development, classify candidates with [setting-construction.md](references/setting-construction.md). Show only the strongest eligible interpretation unless comparison is requested.
7. Route contribution type with [contribution-types.md](references/contribution-types.md). Apply [om-framing.md](references/om-framing.md), [is-framing.md](references/is-framing.md), or [or-framing.md](references/or-framing.md) as needed.
8. Label claims with [evidence-and-attribution.md](references/evidence-and-attribution.md). For managerial or social value, require the chain in [managerial-value-pathway.md](references/managerial-value-pathway.md).
9. Render the selected [output contract](references/output-contracts.md), check [anti-patterns.md](references/anti-patterns.md), and state the primary remaining weakness.

## Specialized routes

- Load [introduction-architecture.md](references/introduction-architecture.md) only for introduction-focused work.
- Load [managerial-implications.md](references/managerial-implications.md) only for implication-focused work.
- Load [or-computational-contribution.md](references/or-computational-contribution.md) for formulations, algorithms, bounds, certificates, compilers, or solver results.
- Consult [managerial-abstraction-examples.md](references/managerial-abstraction-examples.md) only when a fragile abstraction, anchor merge, repair, or length decision needs an example.
- Consult [rule-registry.yaml](references/rule-registry.yaml) only when applying a literature-derived rule; use [source-to-rule-matrix.md](references/source-to-rule-matrix.md) only when traceability is requested.
- Use [evaluation-rubric.md](references/evaluation-rubric.md) only to evaluate an output.

## Noncompensation and validation

Managerial appeal, novelty, evidence volume, and polished prose never compensate for a fidelity failure. Rank only eligible settings, in this order: model fit, managerial significance, structural tension, evidence plausibility, contribution potential, boundary transparency.

Produce a complete [BusinessBrief 1.0 or 2.0](references/business-brief-schema.md) record only when machine-readable or full structured output is explicitly requested. Preserve the schemas and run `python scripts/validate_brief.py BRIEF.json`.

Keep examples synthetic unless the user supplies verifiable evidence. Preserve timing, feasible set, mechanism, information, objective, singular/plural scope, and relation referents. State what the analysis does not establish.
