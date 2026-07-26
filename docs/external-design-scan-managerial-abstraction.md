# External Design Scan: Managerial Abstraction

This public-safe scan informed the managerial-abstraction experiment. It contains no manuscript text. The implementation extracts general design patterns; it copies no third-party code, prompts, or examples and adds no third-party dependency.

| Source | URL | Type | Relevant design idea | Applicability | Limitation | Decision | License / attribution implication |
|---|---|---|---|---|---|---|---|
| Anthropic Skill Creator | https://github.com/anthropics/claude-plugins-official/blob/main/plugins/skill-creator/skills/skill-creator/SKILL.md | Official Skill guidance | Progressive disclosure and one-hop references | Keep routing short while loading writing contracts only when needed | Structural guidance does not solve semantic abstraction | Adopt | Pattern only; URL attribution, no copied code |
| Microsoft Skills | https://github.com/microsoft/skills | Original repository | Executable scenarios and explicit acceptance criteria | Replace string-presence checks with behavioral contracts | Most examples target software SDK tasks | Adapt | MIT; pattern only |
| SkillOpt | https://github.com/microsoft/SkillOpt | Original repository and research artifact | Bounded edits, frozen target, validation-gated promotion | Preserve working safeguards and admit only one bounded candidate | Its optimizer consumes trajectories and additional model calls | Adapt bounded-edit/freeze discipline; reject optimizer loop | MIT; no code incorporated |
| DSPy | https://github.com/stanfordnlp/dspy | Original repository | Declarative intermediate signatures separate intent from execution | Represent anchors, abstractions, and sentence plans explicitly | Optimizers and demonstrations would violate this round's call budget | Adapt interfaces; reject optimization and bootstrapping | MIT; no code incorporated |
| Guardrails | https://github.com/guardrails-ai/guardrails | Original repository | Separate structured contracts from validators | Keep the prose workflow distinct from deterministic review signals | Re-asking can hide malformed outputs and spend extra calls | Adapt schema/validator separation; reject re-ask | Apache-2.0; no code incorporated |
| Outlines | https://github.com/dottxt-ai/outlines | Original repository | Typed structured generation and schema-constrained intermediate records | A lightweight JSON Schema can make the private plan inspectable | Token-level constrained decoding is not available or suitable for natural manuscript prose here | Adapt typed contract; reject decoding dependency | Apache-2.0; no code incorporated |
| Gardent and Perez-Beltrachini (2017) | https://aclanthology.org/J17-1001/ | Peer-reviewed NLG paper | Microplanning jointly manages aggregation, segmentation, and realization | Anchor merging must be checked before surface realization | The paper's grammar/statistical system is not an LLM writing Skill | Adapt merge compatibility and sentence planning | Scholarly citation only |
| Plan-And-Write | https://arxiv.org/abs/1811.05701 | Original preprint | Separate planning from surface realization | Supports plan-before-render rather than direct anchor paraphrase | Evaluated on story generation, not research prose | Adapt architecture only | Scholarly citation only |
| RARR | https://arxiv.org/abs/2210.08726 | Original preprint | Revise unsupported content while preserving the original as much as possible | Repair mode should make minimum necessary changes | Its retrieval and additional model stages exceed this round's scope | Adapt minimal repair; reject retrieval and extra calls | Scholarly citation only |
| FActScore | https://arxiv.org/abs/2305.14251 | Original preprint | Decompose text into atomic claims before support checking | Clause-level traces are safer than sentence-level keyword overlap | Automated factuality estimation needs retrieval and another model and does not prove nuanced entailment | Adapt atomic trace; reject model estimator | Scholarly citation only |

## Selected architecture

Use a single-generation, six-pass writing kernel:

`Anchor -> Abstract -> Plan -> Render -> Trace -> Delete`

The new layer is deliberately narrow:

- managerial abstractions may weaken wording only to the supplied or logically implied level;
- a sentence plan controls function, referents, timing, scope, causal strength, merge compatibility, and word budget;
- authoring and repair share the same fidelity contracts but use different rendering policies;
- deterministic checks validate declared structure and flag review risks, not semantic equivalence.

Rejected expansions include iterative prompt optimization, retrieval, additional critics, re-asking, token-level grammars, copied domain lexicons, and paper-specific public rules.
