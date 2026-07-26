# Protected Proposition Contract

Use a small internal record only for propositions that could materially drift. Each record contains:

- `source_id`: stable identifier for the supplied clause;
- `subject`: actor or object that owns the claim;
- `relation`: action, constraint, comparison, or causal relation;
- `object`: exact referent of the relation;
- `timing`: when the relation holds or becomes known;
- `scope`: singular/plural, local/general, conditional/universal, model/empirical;
- `causal_strength`: descriptive, associative, conditional, or causal;
- `provenance`: `explicitly_supplied`, `logically_implied`, `not_supplied`, or `contradicted`;
- optional `fragile_modifier`;
- optional `forbidden_substitution`.

## Admission rule

Use `explicitly_supplied` for directly stated propositions and `logically_implied` only for propositions that necessarily follow from supplied definitions or mathematics. Common practice and plausible narrative are `not_supplied`.

Every final factual or mechanistic clause must preserve a complete admitted proposition. A clause with `not_supplied` provenance may appear only as a missing input, conditional application, or boundary; it cannot supply narrative glue.

## Verification rule

Check the complete proposition, not keyword overlap:

1. Did the same subject retain the relation?
2. Did the relation retain the same object?
3. Did timing or information availability change?
4. Did one case become repeated or general evidence?
5. Did possibility become demonstration or causation?
6. Did a model result become an empirical or managerial outcome?
7. Did a modifier move to a different referent?
8. Did the edit add a substantive actor, object, decision, policy, process, or outcome?

Do not create abstraction categories, sentence-plan slots, or reasoning prose. The deterministic preflight provides review signals only; deterministic signals do not prove semantic equivalence.
