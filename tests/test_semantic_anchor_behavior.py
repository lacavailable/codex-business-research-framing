import importlib.util
import json
from pathlib import Path

import jsonschema


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "frame-business-research-problem"


def import_auditor():
    path = SKILL / "scripts" / "audit_semantic_anchors.py"
    spec = importlib.util.spec_from_file_location("semantic_anchor_auditor", path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


AUDITOR = import_auditor()


def audit(draft, *, deliverable="business_problem", anchors=None, numbers=None, **extra):
    payload = {
        "draft": draft,
        "deliverable": deliverable,
        "anchors": anchors or [],
        "numbers": numbers or [],
    }
    payload.update(extra)
    return AUDITOR.audit(payload)


def types(result):
    return {flag["type"] for flag in result["flags"]}


def test_relation_object_substitution_is_flagged():
    result = audit(
        "Requests may pass through items outside the displayed panel.",
        anchors=[
            {
                "source_id": "S1",
                "required_any": ["outside the approved menu"],
                "forbidden_any": ["outside the displayed panel"],
            }
        ],
    )
    assert "missing_required_anchor" in types(result)
    assert "forbidden_semantic_drift" in types(result)


def test_plausible_narrative_glue_is_flagged_when_registered():
    result = audit(
        "A locally attractive display can conflict with the physical plan.",
        anchors=[
            {
                "source_id": "S2",
                "forbidden_any": ["locally attractive", "conflict with the physical plan"],
            }
        ],
    )
    assert "forbidden_semantic_drift" in types(result)


def test_singular_result_cannot_become_repeated_evidence():
    result = audit(
        "The tested instances consistently finished in 20 seconds.",
        anchors=[
            {
                "source_id": "S3",
                "scope": "singular",
                "plural_markers": ["tested instances", "consistently"],
            }
        ],
        numbers=[
            {"value": "20", "classification": "supplied_value", "supported": True}
        ],
    )
    assert "singular_to_plural_drift" in types(result)


def test_technical_representation_does_not_become_business_question():
    result = audit(
        "How can the operator coordinate its choices so every integer solution is valid?"
    )
    assert "technical_business_conflation" in types(result)


def test_technical_terms_are_allowed_in_contribution_paragraph():
    result = audit(
        "The contribution is an equivalent formulation with a stronger relaxation.",
        deliverable="contribution",
    )
    assert "technical_business_conflation" not in types(result)


def test_structural_and_supplied_numbers_are_not_empirical_flags():
    result = audit(
        "BusinessBrief 2.0 has 12 fields and the supplied deadline is 30 minutes.",
        deliverable="audit",
        numbers=[
            {"value": "2.0", "classification": "schema_version", "supported": True},
            {"value": "12", "classification": "structure", "supported": True},
            {"value": "30", "classification": "supplied_value", "supported": True},
        ],
    )
    assert result["passed"]


def test_unsupported_empirical_number_is_distinguished():
    result = audit(
        "The intervention raises conversion by 18%.",
        deliverable="managerial_implication",
        numbers=[
            {"value": "18%", "classification": "empirical_claim", "supported": False}
        ],
        managerial_pathway={
            "user": "operator",
            "conditions": "stated conditions",
            "decision": "intervention choice",
            "intermediate_consequence": "conversion estimate",
            "unestablished_final_outcome": "realized conversion",
            "links": [{"support": "requires_empirical_evidence"}],
        },
    )
    assert types(result) == {"unsupported_empirical_fact"}


def test_transparent_arithmetic_is_not_an_empirical_fact():
    result = audit(
        "Two groups with 4 cases each give 8 cases.",
        deliverable="audit",
        numbers=[
            {"value": "4", "classification": "structure", "supported": True},
            {
                "value": "8",
                "classification": "transparent_arithmetic",
                "supported": True,
            },
        ],
    )
    assert result["passed"]


def test_om_is_or_transfer_scenarios_pass_without_extra_story():
    cases = [
        "The planner coordinates capacity assignments across two supplied stages.",
        "The platform sets the disclosure rule before users observe the signal.",
        "The solver returned one feasible incumbent before the stated deadline.",
    ]
    registries = [
        [{"value": "2", "classification": "structure", "supported": True}],
        [],
        [],
    ]
    for draft, numbers in zip(cases, registries):
        assert audit(draft, deliverable="model_setting", numbers=numbers)["passed"]


def test_manuscript_plan_schema_accepts_a_complete_synthetic_plan():
    schema = json.loads(
        (SKILL / "assets" / "manuscript-plan.schema.json").read_text(encoding="utf-8")
    )
    payload = {
        "mode": "authoring",
        "deliverable": "business_problem",
        "length_contract": {
            "kind": "range",
            "min_words": 8,
            "max_words": 20,
            "target_words": 14,
        },
        "anchors": [
            {
                "source_id": "A1",
                "subject": "planner",
                "relation": "chooses",
                "object": "a common schedule",
                "timing": "before demand",
                "scope": "local",
                "provenance": "explicitly_supplied",
                "allowed_paraphrases": [],
                "forbidden_drift": [],
            }
        ],
        "abstractions": [
            {
                "abstraction_id": "M1",
                "anchor_ids": ["A1"],
                "business_function": "anticipation",
                "managerial_subject": "planner",
                "managerial_decision": "choose a schedule",
                "managerial_complication": "demand is not yet known",
                "allowed_consequence": "plan before demand",
                "causal_strength": "descriptive",
                "scope": "local",
                "provenance": "explicitly_supplied",
                "forbidden_implications": [],
                "technical_terms_to_suppress": [],
                "technical_terms_that_must_remain": [],
            }
        ],
        "sentence_plan": [
            {
                "sentence_id": "S1",
                "sentence_function": "managerial_complication",
                "anchor_ids": ["A1"],
                "abstraction_id": "M1",
                "required_subject": "planner",
                "required_objects": ["schedule"],
                "timing": "before demand",
                "scope": "local",
                "causal_strength": "descriptive",
                "introduces_research_question": False,
                "approximate_word_budget": 14,
                "prohibited_terminology": [],
                "may_merge": False,
            }
        ],
        "numbers": [],
        "draft": "The planner chooses a common schedule before demand becomes known.",
    }
    jsonschema.validate(payload, schema)
    assert audit(**{
        "draft": payload["draft"],
        "deliverable": payload["deliverable"],
        "anchors": payload["anchors"],
        "numbers": [],
        "mode": payload["mode"],
        "length_contract": payload["length_contract"],
        "abstractions": payload["abstractions"],
        "sentence_plan": payload["sentence_plan"],
    })["passed"]


def test_business_sentence_requires_admitted_abstraction():
    result = audit(
        "The planner chooses a schedule.",
        anchors=[{"source_id": "A1", "provenance": "explicitly_supplied"}],
        sentence_plan=[
            {
                "sentence_id": "S1",
                "anchor_ids": ["A1"],
                "causal_strength": "descriptive",
                "may_merge": False,
            }
        ],
    )
    assert "missing_managerial_abstraction" in types(result)


def test_not_supplied_content_cannot_be_narrative_glue():
    result = audit(
        "The policy prevents shortages.",
        anchors=[{"source_id": "A1", "provenance": "not_supplied"}],
        sentence_plan=[
            {
                "sentence_id": "S1",
                "sentence_function": "managerial_complication",
                "anchor_ids": ["A1"],
                "abstraction_id": "M1",
                "causal_strength": "descriptive",
                "may_merge": False,
            }
        ],
        abstractions=[
            {
                "abstraction_id": "M1",
                "anchor_ids": ["A1"],
                "provenance": "not_supplied",
            }
        ],
    )
    assert {"inadmissible_abstraction", "not_supplied_narrative_glue"} <= types(result)


def test_incompatible_multi_anchor_merge_is_flagged():
    result = audit(
        "The operator chooses and analysts observe.",
        deliverable="model_setting",
        anchors=[
            {"source_id": "A1", "provenance": "explicitly_supplied"},
            {"source_id": "A2", "provenance": "explicitly_supplied"},
        ],
        sentence_plan=[
            {
                "sentence_id": "S1",
                "anchor_ids": ["A1", "A2"],
                "causal_strength": "descriptive",
                "may_merge": True,
                "merge_compatibility": {
                    "subjects": False,
                    "timing": True,
                    "scope": True,
                    "objects": True,
                    "modifier_scope": True,
                    "causal_strength": True,
                },
            }
        ],
    )
    assert "incompatible_anchor_merge" in types(result)


def test_modifier_scope_and_unsupported_causal_connector_are_flagged():
    result = audit(
        "Items outside the panel are excluded, therefore demand falls.",
        anchors=[
            {
                "source_id": "A1",
                "provenance": "explicitly_supplied",
            }
        ],
        abstractions=[
            {
                "abstraction_id": "M1",
                "anchor_ids": ["A1"],
                "provenance": "explicitly_supplied",
            }
        ],
        sentence_plan=[
            {
                "sentence_id": "S1",
                "anchor_ids": ["A1"],
                "abstraction_id": "M1",
                "causal_strength": "descriptive",
                "may_merge": False,
                "forbidden_any": ["outside the panel"],
            }
        ],
    )
    assert {
        "modifier_scope_or_object_drift",
        "unsupported_causal_connector",
    } <= types(result)


def test_explicit_range_and_maximum_are_hard_contracts():
    assert "explicit_length_failure" in types(
        audit(
            "Too short.",
            deliverable="audit",
            length_contract={"kind": "range", "min_words": 5, "max_words": 8},
        )
    )
    assert "explicit_length_failure" in types(
        audit(
            "One two three four five.",
            deliverable="audit",
            length_contract={"kind": "maximum", "max_words": 4},
        )
    )
    assert AUDITOR.word_count("evidence-aware plan has 12 steps") == 5


def test_neutral_allocation_does_not_create_scarcity_or_tradeoff():
    result = audit(
        "Shared resource allocation creates scarcity and a cost-service trade-off.",
        deliverable="managerial_implication",
        managerial_pathway={
            "user": "planner",
            "conditions": "stated constraints",
            "decision": "allocation",
            "intermediate_consequence": "feasible coordination",
            "unestablished_final_outcome": "profit",
            "links": [{"support": "model_implied"}],
        },
    )
    assert "neutral_allocation_to_tradeoff" in types(result)


def test_computational_claim_conversions_are_separate_signals():
    result = audit(
        "The compiler makes a stronger model with faster runtime and higher profit; "
        "a local hull makes the formulation globally ideal.",
        deliverable="contribution",
    )
    assert {
        "runtime_to_profit_conversion",
        "compiler_to_strengthening_conversion",
        "local_hull_to_global_ideality",
    } <= types(result)


def test_repair_mode_requires_a_reason_for_changed_clauses():
    result = audit(
        "The manager chooses the rule.",
        deliverable="model_setting",
        mode="repair",
        anchors=[{"source_id": "A1", "provenance": "explicitly_supplied"}],
        sentence_plan=[
            {
                "sentence_id": "S1",
                "anchor_ids": ["A1"],
                "causal_strength": "descriptive",
                "may_merge": False,
                "changed_clause_ids": ["C1"],
            }
        ],
    )
    assert "unexplained_repair" in types(result)


def test_managerial_implication_requires_bounded_pathway():
    result = audit("The result may inform planning.", deliverable="managerial_implication")
    assert "incomplete_managerial_pathway" in types(result)


def test_public_kernel_contains_old_failure_constraints_without_private_terms():
    text = (SKILL / "references" / "manuscript-writing-kernel.md").read_text(
        encoding="utf-8"
    )
    assert "outside a template is not a path outside a displayed slate" in text
    assert "integer-solution validity" in text
    forbidden = ("exact-sku", "qc-a3", "mccm", "quick-commerce")
    assert not [term for term in forbidden if term in text.casefold()]


def test_businessbrief_and_agent_metadata_are_unchanged_from_main():
    # These hashes are regression guards for the files the optimization must not edit.
    import hashlib

    expected = {
        SKILL / "scripts" / "validate_brief.py": (
            "e238906e3a1861a75327348194f52898482ec0d59d3d311daa6f7f3b356eaecc"
        ),
        SKILL / "agents" / "openai.yaml": (
            "3d747031fadb49b13236da80f16b6de40f1b342d61116b8fbaac443b113ef213"
        ),
        SKILL / "references" / "framework.md": (
            "63d079950578a58c8dfbc3adf1c1e1cd36d4dac44fd03b382be1749580f3b2ae"
        ),
    }
    actual = {
        path: hashlib.sha256(path.read_bytes().replace(b"\r\n", b"\n")).hexdigest()
        for path in expected
    }
    assert actual == expected
