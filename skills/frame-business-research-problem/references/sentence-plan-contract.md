# Sentence Plan Contract

Create the plan invisibly after anchors and abstractions. It is a compact execution record, not chain-of-thought.

## Sentence record

Record:

- `sentence_id` and `sentence_function`;
- `anchor_ids` and, when business abstraction is required, `abstraction_id`;
- `required_subject`, `required_objects`, `timing`, and `scope`;
- `causal_strength`;
- `introduces_research_question`;
- `approximate_word_budget`;
- `prohibited_terminology`;
- `may_merge`;
- `merge_compatibility`;
- `required_any` and `forbidden_any` review signals.

For repair mode, also record `retained_clause_ids`, `changed_clause_ids`, and `repair_reasons`. Retain correct natural prose. Change a clause only for fidelity, evidence, scope, organization, length, or a clear prose defect.

## Merge compatibility

When a sentence uses more than one anchor, all of these must be true:

- subjects are identical or their relationship is explicitly supplied;
- timing and information availability are compatible;
- local/general, singular/plural, conditional/universal, and model/empirical scopes are compatible;
- relation objects remain distinct and each modifier remains attached to its source referent;
- no possibility becomes necessity;
- no sequence becomes causation;
- no new trade-off or mechanism appears;
- any causal connector is supported by an explicit causal anchor.

Record the checks as booleans: `subjects`, `timing`, `scope`, `objects`, `modifier_scope`, and `causal_strength`. If any value is false or uncertain, split the sentence.

## Deliverable order

- Business problem: actor and setting -> controlled decisions -> supplied complication -> managerial abstraction -> research question.
- Introduction: phenomenon -> managerial complication -> bounded research opportunity -> managerial question -> technical approach only afterward.
- Contribution: contribution types -> distinct claim for each type -> boundary for each claim.
- Managerial implication: user and condition -> decision informed -> supported intermediate consequence -> potential relevance -> evidence boundary.
- Model setting: preserve technical distinctions needed to define behavior, timing, and constraints.

## Length contract

For `range`, set `target_words` to the integer midpoint and require the final count within `min_words` and `max_words`. For `maximum`, use the adaptive deliverable target capped at `max_words`; the maximum remains hard. For `soft`, use the adaptive profile without a hard failure.

Count English words deterministically as alphanumeric tokens that may contain internal apostrophes or hyphens; count a number as one word. After rendering, perform at most one internal expand-or-compress pass:

- expand only with unused admitted anchors or fuller admitted abstractions;
- compress by deleting repetition or shortening wording;
- never merge incompatible anchors or add examples, mechanisms, facts, or caveats merely to reach the target.
