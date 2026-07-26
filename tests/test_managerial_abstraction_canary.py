import importlib.util
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CANARY = ROOT / "evals" / "managerial-abstraction-canary"


def import_aggregator():
    path = ROOT / "tools" / "evaluate_managerial_abstraction_canary.py"
    spec = importlib.util.spec_from_file_location("managerial_abstraction_canary", path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


AGGREGATOR = import_aggregator()


def test_protocol_has_exactly_18_calls_and_no_escape_hatches():
    prereg = json.loads((CANARY / "preregistration.json").read_text(encoding="utf-8"))
    calls = prereg["authoritative_calls"]
    assert calls["baseline_generation"] == 6
    assert calls["candidate_generation"] == 6
    assert calls["blind_judgment"] == 6
    assert calls["total"] == 18
    assert all(
        calls[key] == 0
        for key in (
            "retries",
            "replacements",
            "adjudications",
            "second_judges",
            "additional_roles",
        )
    )


def test_tasks_are_fresh_and_have_required_composition():
    data = json.loads((CANARY / "tasks.json").read_text(encoding="utf-8"))
    tasks = data["tasks"]
    assert {task["id"] for task in tasks} == {f"N{i}" for i in range(1, 7)}
    assert sum(
        task["family"]
        in {"direct_business_problem_authoring", "business_problem_repair"}
        for task in tasks
    ) >= 3
    assert {task["family"] for task in tasks} >= {
        "contribution",
        "managerial_interpretation",
        "adversarial_fidelity",
    }


def test_all_twenty_noncompensatory_gates_are_preregistered():
    prereg = json.loads((CANARY / "preregistration.json").read_text(encoding="utf-8"))
    gates = prereg["acceptance_gates"]
    assert [gate["id"] for gate in gates] == list(range(1, 21))
    assert prereg["all_gates_noncompensatory"] is True


def test_condition_decoding_uses_private_key_shape():
    key = {"pairs": {"N1": {"A": "candidate", "B": "baseline"}}}
    assert AGGREGATOR.winner("N1", {"preference": "A_better"}, key) == "candidate"
    assert AGGREGATOR.winner("N1", {"preference": "tie"}, key) == "tie"


def test_aggregator_contains_all_twenty_gate_implementations():
    source = (
        ROOT / "tools" / "evaluate_managerial_abstraction_canary.py"
    ).read_text(encoding="utf-8")
    assert all(f'"{i}_' in source for i in range(1, 21))
    assert 'load(private_dir / "execution-summary.json")' in source


def test_public_metadata_contains_no_private_manuscript_terms_or_paths():
    text = "\n".join(
        path.read_text(encoding="utf-8")
        for path in CANARY.iterdir()
        if path.is_file()
    ).casefold()
    forbidden = (
        "quick-commerce",
        "qc-a3",
        "exact-sku",
        "paper_query_conditioned",
        "d:\\",
        "c:\\users",
    )
    assert not [term for term in forbidden if term in text]


def test_public_failed_result_is_candid_and_internally_consistent():
    result = json.loads((CANARY / "results.json").read_text(encoding="utf-8"))
    assert result["authoritative_calls"]["used"] == 18
    assert result["candidate_wins"] == 1
    assert result["baseline_wins"] == 4
    assert result["ties"] == 1
    assert result["net_wins"] == -3
    assert result["candidate_flagged_tasks"]["material_fidelity_defect"] == ["N6"]
    assert result["all_gates_passed"] is False
    assert result["local_application_ready"] is False
    assert not all(result["gates"].values())
