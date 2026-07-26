# Managerial-Abstraction Skill Development Report

This report is public-safe. It contains no unpublished manuscript excerpt, raw prompt, raw output, blind judgment, condition key, private adapter, or absolute local path.

1. **Branch URL.** [`codex/skill-v0.3-managerial-abstraction-experimental`](https://github.com/lacavailable/codex-business-research-framing/tree/codex/skill-v0.3-managerial-abstraction-experimental).

2. **PR URL.** Draft PR [#12, Managerial-abstraction manuscript Skill experiment](https://github.com/lacavailable/codex-business-research-framing/pull/12). It remains draft and unmerged because the canary failed.

3. **Starting commit.** PR #11 head `17f82b6bf4092eb11ce5fc9d4dceec60ca98a1f6`.

4. **Final candidate commit.** Frozen Skill candidate `5ad1ef51ba04075ca5dc435c39f9377a8a3309d2`; preregistered Skill-tree SHA-256 `b6efac9afcdf483b096090114dd0d0aa53f65ccbdb2989a66543795794fe30b5`. The Skill-path Git diff from that commit is empty, so the candidate did not change after freezing. A post-run audit could not reproduce the preregistered tree digest from its stated algorithm: the CRLF Windows checkout produced `7128e4399be88aab7970e8b6feb315d5aef8a527ad2d262173e55fd46cf39527`, while canonical Git blobs produced `120c7c167132c92432fd18499be0133b4b77d5bb648321363e08b0afb6068508`. The immutable commit therefore remains the authoritative candidate identity; the digest inconsistency is a candid freeze-metadata reproducibility defect and does not rescue any failed gate.

5. **External work reviewed.** Anthropic Skill Creator, Microsoft Skills, SkillOpt, DSPy, Guardrails, Outlines, Gardent and Perez-Beltrachini's microplanning work, Plan-And-Write, RARR, and FActScore. Full URLs and decisions are in [the design scan](external-design-scan-managerial-abstraction.md).

6. **Ideas adopted.** Progressive disclosure, executable scenarios, bounded edits, explicit intermediate interfaces, schema/validator separation, planning before realization, merge-aware microplanning, minimal repair, and atomic clause support.

7. **Ideas rejected.** Iterative prompt optimization, retrieval, extra critics, re-asking, token-level decoding constraints, copied domain lexicons, additional model roles, and paper-specific public rules.

8. **Licensing.** Only general patterns were used. No third-party code, prompt, example, or dependency was incorporated. Relevant repositories are MIT or Apache-2.0 as recorded in the design scan; papers receive URL attribution.

9. **Architecture.** One internal response uses `Anchor -> Abstract -> Plan -> Render -> Trace -> Delete`. It does not make six external calls or expose chain-of-thought.

10. **Deviation from the prompt.** The optional private manuscript adapter was not used, eliminating a possible information asymmetry. The recommended architecture otherwise remained bounded and was implemented.

11. **Exact Skill files changed.** `SKILL.md`; `assets/manuscript-plan.schema.json`; `references/managerial-abstraction.md`; `managerial-abstraction-examples.md`; `manuscript-writing-kernel.md`; `output-contracts.md`; `semantic-anchor-contract.md`; `sentence-plan-contract.md`; and `scripts/audit_semantic_anchors.py`.

12. **Historical PRs.** PRs #5-#11, their branches, sealed outputs, judgments, reports, and conclusions remain unchanged.

13. **Evaluator artifacts.** No evaluator-calibration schema, prompt, label, freeze, validation record, D1/D2/D2R item, or official holdout artifact was modified.

14. **Managerial abstraction.** Admitted anchors map to one narrow controlled business function with explicit subject, decision, complication, consequence, causal strength, scope, provenance, forbidden implications, and technical-term policy.

15. **Anchor merge.** Multi-anchor sentences require compatible subjects, timing, information, scope, objects, modifier attachment, and causal strength. Uncertain compatibility requires separate sentences.

16. **Modifier scope.** Sentence records retain required objects and registered forbidden substitutions; deterministic signals cover referent drift, while blind semantic judgment remains authoritative.

17. **Authoring mode.** New prose prioritizes managerial abstraction, business-before-technical order, natural rendering, and the hard length contract.

18. **Repair mode.** Correct natural clauses are retained; changed clauses require a fidelity, evidence, scope, organization, length, or prose reason. N3 demonstrated the intended minimum-repair advantage.

19. **Bounded managerial concreteness.** The pathway records user, conditions, decision, supported intermediate process consequence, potential relevance, and an unestablished final outcome with link-level support classes.

20. **Length control.** Explicit ranges and maxima are hard. N1, N3-N6 passed both deterministic/human-readable ranges and the blind flags. N2 has 180 words when its typographic apostrophe is normalized as one internal-apostrophe word; the ASCII-only audit signal reports 181. The blind judge flagged no length failure. This punctuation discrepancy does not change the failed overall decision.

21. **Deterministic tests.** `94 passed` before calls and `95 passed` after adding the public-result consistency assertion. Tests cover schema integrity, abstraction admission, not-supplied glue, anchor merging, modifier drift, causal connectors, ranges, repair routing, bounded pathways, OM/IS/OR transfer, number classes, and OR claim conversions.

22. **Official Skill validation.** Passed for the source Skill and clean installation.

23. **Package and clean install.** The `v0.2.0-beta` package built reproducibly, checksum verification passed, extraction succeeded, and the installed Skill validated.

24. **Python CI.** Python 3.11 and 3.12 deterministic validation passed on the frozen candidate/protocol branch and pull-request runs before result publication. The final result-only commit is rechecked before handoff.

25. **Calls planned and used.** Planned 18; used exactly 18: 12 `gpt-5.6-terra/high` generations and six `gpt-5.6-sol/high` blind judgments. Retries, replacements, adjudications, second judges, additional roles, and malformed outputs were all zero.

26. **Per-task outcomes.** N1 baseline; N2 baseline; N3 Skill; N4 tie; N5 baseline; N6 baseline.

27. **Per-task fidelity.** N1-N4 candidate: no flagged fidelity defect. N5: unsupported candidate-only `local policy` referent, not marked material. N6: candidate-only material fidelity defect, semantic-referent drift, unsupported characterization, and technical-business conflation in the audit list; its replacement paragraph itself was otherwise judged faithful.

28. **Per-task abstraction.** N1, N2, N3, N5, and N6 candidate abstractions were judged adequate; N4 was not applicable. Adequacy did not yield a prose advantage on N1 or N2.

29. **Per-task length.** Candidate normalized counts: N1 151, N2 180, N3 167, N4 198, N5 163, N6 253. No blind explicit-length flag was recorded.

30. **Pairwise totals.** Skill wins: 1. No-Skill wins: 4. Ties: 1.

31. **Net margin.** `1 - 4 = -3`.

32. **N1-N3 business-problem results.** Skill won only N3 repair. No-Skill won both direct authoring tasks because it was judged more natural, economical, and manuscript-ready despite both conditions being faithful and adequately managerial.

33. **N4-N5 results.** N4 tied with both outputs separating contribution types. N5 went to no-Skill; the Skill pathway was bounded but introduced an unsupported `local policy` referent and was less aligned with the joint decision.

34. **N6 result.** No-Skill won. The Skill audit over-described the false account as making a warehouse-choice claim, producing a candidate-only material referent defect. Therefore the adversarial-fidelity regression gate failed.

35. **Product-owner package.** A private `paper-owner development review` form and six blinded pairs are stored under ignored `research-private/managerial-abstraction-final/paper-owner-review/`; the condition key is separate.

36. **Manuscript privacy.** No manuscript text, excerpt, raw prompt, output, judgment, condition key, title-specific rule, author name, private adapter, or absolute private path was committed.

37. **Holdouts.** Official validation, automated holdout, and expert holdout remain unopened.

38. **Human experts.** None participated. The private form is product-owner development review, not expert validation.

39. **Supported claims.** The Skill is structurally valid; N1/N2 abstractions were adequate; N3 repair won; N4 contribution separation held; N5 produced a bounded pathway; modifier-scope, repetition, and scarcity/trade-off gates passed.

40. **Unsupported claims.** This result does not show that the Skill outperforms no Skill, preserves PR #11's zero-material-defect record, is ready for manuscript application, is generally superior, has expert validation, passes a holdout, or is release-ready.

41. **Decision.** `local_application_ready=false`. Gates 1, 2, 4, 6, 8, 13-20 except none of the listed superiority gates passed; gates 3, 5, 7, and 9-12 passed.

42. **Smallest remaining defect.** The Skill can construct an admissible managerial abstraction but does not reliably render it more naturally or economically than no Skill, and its audit/implication prose can add a new descriptive referent while trying to make the pathway or mismatch more concrete.

43. **Exact next step.** Keep PR #12 draft and unmerged. Do not use this Skill to rewrite the manuscript, do not spend additional model calls, and do not begin another broad architecture or evaluator cycle. If future work is separately authorized, limit it to deletion-based audit phrasing and referent-preserving managerial concreteness before designing a new evaluation.
