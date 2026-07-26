import importlib.util
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills" / "frame-business-research-problem"
REFS = SKILL / "references"


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def corpus() -> str:
    return "\n".join(
        read(path)
        for path in [SKILL / "SKILL.md", *sorted(REFS.glob("*.md"))]
    )


def import_file(name: str, path: Path):
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_public_skill_has_no_manuscript_hardcoding() -> None:
    text = corpus().casefold()
    forbidden = (
        "qc-a3",
        "qc-oth",
        "mccm",
        "exact-sku",
        "paper_query_conditioned",
        "paper_operational_template",
        "wei&li",
        "nested first-hit compilation",
    )
    assert not [term for term in forbidden if term in text]


def test_supplied_semantics_has_exactly_four_source_statuses() -> None:
    text = read(REFS / "supplied-semantics.md")
    statuses = {
        "`explicitly_supplied`",
        "`logically_implied`",
        "`not_supplied`",
        "`contradicted`",
    }
    assert all(status in text for status in statuses)
    assert "exactly one source status" in text
    assert "Common domain practice is not logical implication" in text


def test_no_scarcity_or_capacity_inference_from_labels_alone() -> None:
    semantics = read(REFS / "supplied-semantics.md")
    examples = read(REFS / "original-examples.md")
    assert "do not by themselves imply scarcity, capacity, competition, targets" in semantics
    assert "Approved menu does not imply capacity" in examples
    assert "does not imply warehouse scarcity" in examples


def test_missing_semantic_has_one_visible_home() -> None:
    adaptive = read(REFS / "adaptive-output.md")
    semantics = read(REFS / "supplied-semantics.md")
    skill = read(SKILL / "SKILL.md")
    assert "one visible home" in adaptive
    assert "State it once" in semantics
    assert "missing semantic" in skill


def test_full_audit_is_selective_and_has_deletion_pass() -> None:
    profiles = read(REFS / "response-profiles.md")
    required = (
        "complete with respect to the requested question",
        "Expand failed gates",
        "Summarize clearly passed gates",
        "Suppress unrelated managerial or scholarly layers",
        "State each `not_supplied` semantic once",
        "final deletion pass",
    )
    assert all(item in profiles for item in required)


def test_business_problem_precedes_contribution_stack() -> None:
    constructor = read(REFS / "managerial-problem-constructor.md")
    problem_position = constructor.index("operational setting")
    contribution_position = constructor.index("Only then introduce the contribution stack")
    assert problem_position < contribution_position
    assert "not the opening managerial problem" in constructor


def test_layered_setting_preserves_context_and_behavior_scope() -> None:
    layered = read(REFS / "layered-decision-framing.md")
    examples = read(REFS / "original-examples.md")
    assert "modeling assumption unless prevalence is empirically established" in layered
    assert "Different context types may impose different compatibility rules" in layered
    assert "may return an empty panel" in examples
    assert "does not claim that all users search this way" in examples
    assert "Full network response is not one-step substitution" in examples
    assert "multi-step and outside-list paths" in examples


def test_computational_claim_distinctions_are_noncompensatory() -> None:
    computational = read(REFS / "or-computational-contribution.md")
    required = (
        "A local hull does not imply global ideality",
        "A coefficient compiler is not a stronger formulation",
        "Cold compilation time is not master solve time",
        "One time limit is one case",
        "A slower reported median cannot be described as a speedup",
        "Small synthetic development checks are not large-scale performance",
        "Runtime, node count, root gap, model size, solved count, or certificate status is not profit",
    )
    assert all(item in computational for item in required)


def test_managerial_value_requires_a_complete_pathway() -> None:
    pathway = read(REFS / "managerial-value-pathway.md")
    computational = read(REFS / "or-computational-contribution.md")
    assert "model result → decision-process effect → operational intermediate outcome" in pathway
    assert "requires empirical evidence" in pathway
    assert "Any computational value claim needs an explicit operational pathway" in computational


def test_adaptive_profile_routing_is_deliverable_first() -> None:
    adaptive = read(REFS / "adaptive-output.md")
    profiles = read(REFS / "response-profiles.md")
    skill = read(SKILL / "SKILL.md")
    assert "Select the deliverable first" in adaptive
    assert "smallest profile" in adaptive
    assert "Use `full-audit` only when explicitly requested" in skill
    assert "soft maximum 220" in profiles


def test_ci_retains_official_validation_packaging_and_audits() -> None:
    workflow = read(ROOT / ".github" / "workflows" / "ci.yml")
    required = (
        'python-version: ["3.11", "3.12"]',
        "quick_validate.py skills/frame-business-research-problem",
        "python tools/package_skill.py --verify",
        "quick_validate.py .clean-install/frame-business-research-problem",
        "python tools/audit_repository.py --tracked",
        "python tools/check_links.py",
        "python tools/audit_calibration_copyright.py",
    )
    assert all(item in workflow for item in required)


def test_public_canary_contains_only_sanitized_metadata() -> None:
    canary = ROOT / "evals" / "paper-ready-final-canary"
    files = sorted(canary.glob("*"))
    assert {path.name for path in files} == {
        "README.md",
        "metric-definitions.json",
        "preregistration.json",
        "results.json",
        "tasks.json",
    }
    text = "\n".join(read(path) for path in files).casefold()
    forbidden = (
        "d:\\",
        "c:\\users\\",
        "quick-commerce assortment decisions connect",
        "qc-a3",
        "qc-oth",
        "mccm",
        "condition-key.json",
    )
    assert not [term for term in forbidden if term in text]
    preregistration = json.loads(read(canary / "preregistration.json"))
    assert preregistration["authoritative_calls"]["total"] == 18
    assert preregistration["authoritative_calls"]["retries"] == 0
    assert len(json.loads(read(canary / "tasks.json"))["tasks"]) == 6


def test_public_aggregator_has_frozen_deterministic_metrics() -> None:
    module = import_file(
        "paper_ready_canary",
        ROOT / "tools" / "evaluate_paper_ready_canary.py",
    )
    text = "One complete sentence for testing today. One complete sentence for testing today."
    assert module.word_count(text) == 12
    assert module.duplicate_sentence_count(text) == 1
    assert module.structure("T1", text)["paragraph_count"] == 1
