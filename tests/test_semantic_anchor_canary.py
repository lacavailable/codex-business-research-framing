import importlib.util
import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
CANARY = ROOT / "evals" / "semantic-anchor-canary"


def import_aggregator():
    path = ROOT / "tools" / "evaluate_semantic_anchor_canary.py"
    spec = importlib.util.spec_from_file_location("semantic_anchor_canary", path)
    assert spec and spec.loader
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def test_protocol_is_frozen_before_calls_and_bounded():
    prereg = json.loads((CANARY / "preregistration.json").read_text(encoding="utf-8"))
    calls = prereg["authoritative_calls"]
    assert prereg["status"] == "protocol_frozen_before_authoritative_calls"
    assert calls["total"] == 30
    assert calls["retries"] == calls["replacements"] == 0
    assert calls["adjudications"] == calls["additional_roles"] == 0


def test_fresh_final_gate_is_separate_from_development():
    tasks = json.loads((CANARY / "tasks.json").read_text(encoding="utf-8"))
    dev = {task["id"] for task in tasks["development"]}
    final = {task["id"] for task in tasks["final"]}
    assert dev == {"D1", "D2", "D3", "D4"}
    assert final == {"F1", "F2", "F3", "F4", "F5", "F6"}
    assert not dev & final


def test_number_metric_does_not_treat_structure_as_empirical_fact():
    metrics = json.loads(
        (CANARY / "metric-definitions.json").read_text(encoding="utf-8")
    )
    safe = metrics["deterministic_preflight"]["numbers"][
        "not_unsupported_by_default"
    ]
    assert set(safe) == {
        "supplied_value",
        "structure",
        "schema_version",
        "transparent_arithmetic",
    }


def test_superiority_gate_is_noncompensatory():
    prereg = json.loads((CANARY / "preregistration.json").read_text(encoding="utf-8"))
    gate = prereg["acceptance"]
    assert gate["candidate_wins_min"] == 4
    assert gate["candidate_losses_max"] == 1
    assert gate["net_wins_min"] == 3
    assert gate["mandatory_wins"] == ["F1", "F2"]
    assert gate["candidate_unique_material_defect_allowed"] is False


def test_aggregator_decodes_blinded_winner():
    module = import_aggregator()
    key = {"pairs": {"F1": {"A": "baseline", "B": "candidate"}}}
    assert module.winner("F1", {"preference": "B_better"}, key) == "candidate"
    assert module.winner("F1", {"preference": "tie"}, key) == "tie"


def test_aggregator_reads_immutable_manifest_separately_from_execution():
    source = (
        ROOT / "tools" / "evaluate_semantic_anchor_canary.py"
    ).read_text(encoding="utf-8")
    assert 'load(private_dir / "execution-summary.json")' in source


def test_public_failed_result_is_internally_consistent():
    result = json.loads((CANARY / "results.json").read_text(encoding="utf-8"))
    final = result["final"]
    assert final["candidate_wins"] == 3
    assert final["baseline_wins"] == 2
    assert final["ties"] == 1
    assert final["net_wins"] == 1
    assert final["candidate_unique_material_fidelity_defects"] == 0
    assert result["all_gates_passed"] is False
    assert result["local_application_ready"] is False
    assert not all(result["gates"].values())
