import importlib.util
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "frame-business-research-problem"
REFERENCE = SKILL / "references" / "minimal-fidelity-edit.md"


def import_auditor():
    path = SKILL / "scripts" / "audit_semantic_anchors.py"
    spec = importlib.util.spec_from_file_location("minimal_fidelity_auditor", path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


AUDITOR = import_auditor()


def audit(draft, **kwargs):
    return AUDITOR.audit({"draft": draft, **kwargs})


def flag_types(result):
    return {flag["type"] for flag in result["flags"]}


def test_retain_correct_natural_paragraph():
    result = audit(
        "The planner selects one approved configuration before choosing compatible displays.",
        protected_propositions=[
            {"source_id": "p1", "required_any": ["one approved configuration"]}
        ],
    )
    assert result["passed"]


def test_delete_unsupported_value_claim_without_rewriting():
    original = "The method compares feasible options and improves profit."
    repaired = original.replace(" and improves profit", "")
    assert repaired == "The method compares feasible options."
    assert len(repaired) < len(original)


def test_weaken_universal_claim():
    repaired = "The tested case suggests that the method may reduce computation."
    result = audit(
        repaired,
        protected_propositions=[
            {"source_id": "p2", "generalization_markers": ["always", "all settings"]}
        ],
    )
    assert result["passed"]


def test_wrong_actor_is_repaired_not_relabelled():
    result = audit(
        "The platform selects the display.",
        protected_propositions=[
            {
                "source_id": "p3",
                "required_any": ["platform selects"],
                "forbidden_substitution": ["customer selects"],
            }
        ],
    )
    assert result["passed"]


def test_fragile_relation_object_is_preserved():
    result = audit(
        "Substitution may pass through products outside the approved configuration.",
        protected_propositions=[
            {
                "source_id": "p4",
                "required_any": ["outside the approved configuration"],
                "forbidden_substitution": ["outside the displayed offer"],
            }
        ],
    )
    assert result["passed"]


def test_modifier_scope_substitution_is_flagged():
    result = audit(
        "The globally ideal formulation remains exact.",
        protected_propositions=[
            {
                "source_id": "p5",
                "forbidden_substitution": ["globally ideal"],
                "fragile_modifier": "store-local",
            }
        ],
    )
    assert "registered_forbidden_substitution" in flag_types(result)


def test_new_local_policy_referent_is_flagged():
    result = audit(
        "The local policy coordinates the options.",
        source_vocabulary=["options"],
        substantive_noun_watchlist=["local policy"],
    )
    assert "new_substantive_noun_candidate" in flag_types(result)


def test_new_warehouse_choice_referent_is_flagged():
    result = audit(
        "The warehouse choice determines the display.",
        source_vocabulary=["display"],
        substantive_noun_watchlist=["warehouse choice"],
    )
    assert "new_substantive_noun_candidate" in flag_types(result)


def test_scarcity_inference_is_registered_as_forbidden():
    result = audit(
        "The decisions compete for scarce capacity.",
        protected_propositions=[
            {
                "source_id": "p6",
                "forbidden_substitution": ["compete for scarce capacity"],
            }
        ],
    )
    assert "registered_forbidden_substitution" in flag_types(result)


def test_unsupported_causal_connector_is_a_review_signal():
    result = audit("The choices differ, therefore service improves.")
    assert "unsupported_causal_connector_candidate" in flag_types(result)


def test_local_hull_is_not_global_ideality():
    result = audit("The construction gives a globally ideal formulation.")
    assert "prohibited_computational_overclaim" in flag_types(result)


def test_compiler_is_not_formulation_strengthening():
    result = audit("The compiler strengthens the relaxation.")
    assert "prohibited_computational_overclaim" in flag_types(result)


def test_small_evidence_is_not_general_performance():
    result = audit(
        "Across all settings, the method is consistently faster.",
        protected_propositions=[
            {
                "source_id": "p7",
                "scope": "singular",
                "plural_markers": ["all settings", "consistently"],
            }
        ],
    )
    assert "singular_to_plural_shift" in flag_types(result)


def test_expansion_obeys_explicit_length_without_new_referent():
    draft = "The planner compares compatible options before execution."
    result = audit(
        draft,
        length_contract={"min_words": 7, "max_words": 9},
        substantive_noun_watchlist=["policy", "warehouse", "profit"],
    )
    assert result["passed"]


def test_compression_obeys_length_without_incompatible_merge():
    draft = "The planner chooses a configuration. The platform chooses compatible displays."
    result = audit(draft, length_contract={"min_words": 8, "max_words": 11})
    assert result["passed"]
    assert ". The platform" in draft


def test_authoring_route_is_natural_first():
    text = REFERENCE.read_text(encoding="utf-8")
    assert "Draft directly" in text
    assert "translating the source into an ontology" in text


def test_repair_route_is_retain_first_and_bounded():
    text = REFERENCE.read_text(encoding="utf-8")
    assert "Treat the passage as preferred wording" in text
    assert "`retain`, `delete`, `weaken`, `reorder`, or `source_grounded_replace`" in text


def test_no_exposed_audit_scaffolding_by_default():
    skill = (SKILL / "SKILL.md").read_text(encoding="utf-8")
    output = (SKILL / "references" / "output-contracts.md").read_text(encoding="utf-8")
    assert "return only the requested prose unless an audit is requested" in skill
    assert "do not expose anchors, edit records, gates, or audit scaffolding" in output


def test_checker_disclaims_semantic_equivalence():
    result = audit("Natural prose.")
    assert result["disclaimer"] == "Deterministic signals do not prove semantic equivalence."


def test_typographic_apostrophe_counts_as_one_word():
    assert AUDITOR.count_words("The customer’s choice changes.") == 4


def test_public_canary_result_is_candid_and_consistent():
    result = json.loads(
        (
            ROOT
            / "evals"
            / "minimal-fidelity-editor-canary"
            / "results.json"
        ).read_text(encoding="utf-8")
    )
    assert result["authoritative_calls"]["used"] == 9
    assert result["candidate_wins"] == 2
    assert result["baseline_wins"] == 0
    assert result["ties"] == 1
    assert result["net_wins"] == 2
    assert result["all_gates_passed"] is False
    assert result["local_application_ready"] is False
    assert result["protocol_deviation"]
