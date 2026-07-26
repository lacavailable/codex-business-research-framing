# Minimal Fidelity Editor Development Report

This report is public-safe. It contains no manuscript excerpt, raw prompt, raw output, judgment, condition key, private grounding, author identity, title-specific rule, or absolute private path.

1. **Branch URL.** [`codex/skill-v0.3-minimal-fidelity-editor`](https://github.com/lacavailable/codex-business-research-framing/tree/codex/skill-v0.3-minimal-fidelity-editor).
2. **PR URL.** The draft PR is linked in the final handoff and remains unmerged.
3. **Starting commit.** Frozen PR #11 head `17f82b6bf4092eb11ce5fc9d4dceec60ca98a1f6`.
4. **Candidate commit.** `1aae02e4a0125e69a2560dbff22e5808e7929c23`.
5. **Skill Git tree.** `c200b61ed5daf83c9c7e1aa496b0b255ff0c7059`; commit and Git tree are authoritative.
6. **Files changed.** `SKILL.md`, the manuscript kernel, output and proposition contracts, new `minimal-fidelity-edit.md`, the existing semantic auditor, and two focused test files; public canary metadata, results, and this report are separate result artifacts.
7. **Not ported from PR #12.** No managerial-abstraction reference, sentence-plan contract, manuscript-plan schema, controlled abstraction vocabulary, mandatory pathway, abstraction record, or six-pass workflow.
8. **Public sources consulted.** None. Repository evidence resolved the implementation questions, so the three-source allowance was not used.
9. **Natural-first authoring.** The route is `Natural Draft -> Protected Proposition Check -> Minimum Repair -> Final`; it drafts directly in the requested register and returns only final prose.
10. **Minimum repair.** Existing prose is preferred. Allowed changes are retain, delete, weaken, reorder, and source-grounded replacement for a bounded defect list.
11. **Protected propositions.** The lightweight record retains source ID, subject, relation, object, timing, scope, causal strength, provenance, and optional fragile modifier or forbidden substitution.
12. **New substantive nouns.** The reference forbids new actors, units, objects, decisions, policies, targets, constraints, processes, outcomes, and mechanisms unless supplied, transparently synonymous, or necessary.
13. **Deletion-based audit.** Explicit audits use the smallest faulty clause or a minimal error label and may not invent a more specific account of the error.
14. **Managerial stopping rule.** Interpretation stops at model-supported decision relevance, conditional process relevance, or supported potential operational relevance; no full pathway is required.
15. **Length.** A range targets its midpoint, permits one internal adjustment, expands only supplied propositions, and compresses by deletion without incompatible merges.
16. **Checker.** The simplified payload needs no plan JSON. It signals exact length, registered substitutions, scope shifts, numbers, causal connectors, technical business questions, watched substantive nouns, and computational overclaims, while stating that signals do not prove semantic equivalence.
17. **Local tests.** `98 passed` before calls; `99 passed` after the public-result consistency assertion.
18. **Official validation.** The source Skill and clean installed package passed the official Skill validator.
19. **Package checks.** Build, checksum verification, extraction, and clean-install validation passed.
20. **Python CI.** Python 3.11 and 3.12 passed for both push and pull-request runs on the result commit.
21. **Calls.** Planned and used exactly nine: three baseline generations/revisions, three candidate generations/revisions, and three blind judgments; all retry and extra-role counts are zero.
22. **E1.** Candidate won. It was fidelity-clean, within 170–210 words, managerially clear, natural, and manuscript-ready; the preference was substantive.
23. **E2.** Tie. Both outputs were fidelity-clean, natural, manuscript-ready, within 130–170 words, and not unnecessarily rewritten. The mandatory candidate-win gate failed.
24. **E3.** Candidate won and met 110–150 words, but the judge flagged candidate referent drift, a new unsupported substantive noun, an unsupported causal/mechanistic link, a plural/scope shift, and unnecessary rewriting.
25. **Candidate fidelity.** No candidate-only material fidelity defect was flagged. E1 and E2 were clean; E3 failed lower-level noncompensatory fidelity gates.
26. **Unsupported referents.** None in E1/E2; E3 was flagged.
27. **Unnecessary rewriting.** None in E1/E2; E3 was flagged for its redundant closing interpretation.
28. **Comparison.** Candidate 2 wins, baseline 0 wins, 1 tie; net wins `+2`.
29. **Owner review.** The ignored private `paper-owner development review` package contains the review form and blinded E1–E3 pairs; its condition key is separate.
30. **Privacy.** No manuscript text, raw prompt, output, judgment, key, grounding file, private path, author identity, or title-specific rule is tracked.
31. **History.** PRs #5–#12, historical branch heads, frozen artifacts, judgments, canary results, D1/D2/D2R, evaluator calibration, attestations, DFC-12, the six gates, BusinessBrief validation, and agent metadata remain unchanged.
32. **Validation and holdouts.** Official validation, automated holdout, and expert holdout remain unopened.
33. **Human experts.** None participated. The private owner form is development review, not expert validation.
34. **Supported claims.** On this bounded comparison, the candidate won E1 and E3, tied E2, lost no task, preserved natural prose in all three, and met every candidate length contract.
35. **Unsupported claims.** The result does not establish local application readiness, general superiority, expert validation, official validation, holdout success, external validity, release readiness, or safe use on untested manuscript workflows.
36. **Decision.** `local_application_ready=false`. Gates 2, 3, 4, 6, 7, 11, 13, and 18 failed.
37. **Next step.** Keep the PR draft and do not apply this Skill to rewrite the manuscript. Do not add model calls. Any separately authorized future work should remove the E3 plural/referent elaboration and redundant closing sentence while preserving the successful natural-first E1 behavior.

## Frozen protocol deviation

The E3 judge prompt summarized the task evidence but accidentally omitted the task-supplied purchase-or-exit endpoint. The frozen judgment was preserved without retry, adjudication, or correction. Its endpoint-related unsupported flag may therefore be a false positive; the other E3 flags and the mandatory E2-win failure independently keep `local_application_ready=false`.
