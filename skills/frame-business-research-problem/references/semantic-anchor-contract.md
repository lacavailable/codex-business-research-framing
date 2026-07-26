# Semantic Anchor Contract

Build anchors invisibly before drafting fragile prose. Each anchor contains:

- `source_id`: stable identifier for the supplied clause;
- `subject`: actor or object that owns the claim;
- `relation`: action, constraint, comparison, or causal relation;
- `object`: exact referent of the relation;
- `timing`: when the relation holds or becomes known;
- `scope`: singular/plural, local/general, conditional/universal, model/empirical;
- `provenance`: `explicitly_supplied`, `logically_implied`, `not_supplied`, or `contradicted`;
- `allowed_paraphrases`: wording changes that retain the complete proposition;
- `forbidden_drift`: likely subject, object, scope, timing, or causal substitutions.

## Admission rule

Use `explicitly_supplied` for directly stated propositions and `logically_implied` only for propositions that necessarily follow from supplied definitions or mathematics. Common practice and plausible narrative are `not_supplied`.

Every visible factual or mechanistic clause must trace to an admitted anchor. A clause with `not_supplied` provenance may appear only as an explicit missing input, conditional application, or boundary; it cannot supply narrative glue.

## Verification rule

Check the complete proposition, not keyword overlap:

1. Did the same subject retain the relation?
2. Did the relation retain the same object?
3. Did timing or information availability change?
4. Did one case become repeated or general evidence?
5. Did possibility become demonstration or causation?
6. Did a model result become an empirical or managerial outcome?

The deterministic preflight script can flag registered phrases, scopes, numbers, and technical-question terms. It is a review signal, not authoritative semantic validation.
