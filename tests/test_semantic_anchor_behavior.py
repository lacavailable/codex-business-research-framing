import importlib.util
from pathlib import Path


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


def audit(draft, *, deliverable="business_problem", anchors=None, numbers=None):
    return AUDITOR.audit(
        {
            "draft": draft,
            "deliverable": deliverable,
            "anchors": anchors or [],
            "numbers": numbers or [],
        }
    )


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
    assert "missing_protected_proposition" in types(result)
    assert "registered_forbidden_substitution" in types(result)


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
    assert "registered_forbidden_substitution" in types(result)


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
    assert "singular_to_plural_shift" in types(result)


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
    )
    assert types(result) == {"unsupported_empirical_number"}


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


def test_public_kernel_contains_old_failure_constraints_without_private_terms():
    text = (SKILL / "references" / "minimal-fidelity-edit.md").read_text(
        encoding="utf-8"
    )
    assert "outside a physical configuration is not a path outside a displayed offer" in text
    assert "integer-validity" in text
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
