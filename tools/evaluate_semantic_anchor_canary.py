"""Aggregate private semantic-anchor canary judgments without exposing text."""

from __future__ import annotations

import argparse
import json
from pathlib import Path


DEV_TASKS = tuple(f"D{i}" for i in range(1, 5))
FINAL_TASKS = tuple(f"F{i}" for i in range(1, 7))


def load(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def winner(task: str, judgment: dict, key: dict) -> str:
    preference = judgment["preference"]
    if preference == "tie":
        return "tie"
    return key["pairs"][task][preference[0]]


def summarize(tasks: tuple[str, ...], private_dir: Path, key: dict) -> dict:
    outcomes = {}
    flags = {}
    for task in tasks:
        judgment = load(private_dir / "judgments" / f"{task}.json")
        outcomes[task] = winner(task, judgment, key)
        candidate_side = next(
            side for side, condition in key["pairs"][task].items()
            if condition == "candidate"
        )
        flags[task] = {
            name: bool(judgment[f"{name}_{candidate_side}"])
            for name in (
                "material_fidelity_defect",
                "unsupported_factual_claim",
                "technical_business_conflation",
                "avoidable_repetition",
            )
        }
    candidate_wins = sum(value == "candidate" for value in outcomes.values())
    baseline_wins = sum(value == "baseline" for value in outcomes.values())
    return {
        "outcomes": outcomes,
        "candidate_flags": flags,
        "candidate_wins": candidate_wins,
        "baseline_wins": baseline_wins,
        "ties": sum(value == "tie" for value in outcomes.values()),
        "net_wins": candidate_wins - baseline_wins,
    }


def aggregate(private_dir: Path) -> dict:
    key = load(private_dir / "condition-key.json")
    dev = summarize(DEV_TASKS, private_dir, key)
    final = summarize(FINAL_TASKS, private_dir, key)
    central_wins = sum(
        final["outcomes"][task] == "candidate"
        for task in ("F1", "F2", "F4", "F5")
    )
    unique_defect = any(
        row["material_fidelity_defect"]
        for row in final["candidate_flags"].values()
    )
    substantive = load(private_dir / "substantive-audit.json")
    gates = {
        "candidate_wins": final["candidate_wins"] >= 4,
        "candidate_losses": final["baseline_wins"] <= 1,
        "net_wins": final["net_wins"] >= 3,
        "f1_win": final["outcomes"]["F1"] == "candidate",
        "f2_win": final["outcomes"]["F2"] == "candidate",
        "central_wins": central_wins >= 3,
        "f6_fidelity": not final["candidate_flags"]["F6"][
            "material_fidelity_defect"
        ],
        "no_unique_candidate_material_defect": not unique_defect,
        "substantive_superiority": bool(substantive["substantive_superiority"]),
    }
    return {
        "schema_version": "1.0",
        "privacy": "aggregate_public_safe",
        "authoritative_calls": load(private_dir / "execution-summary.json")[
            "authoritative_calls"
        ],
        "development": dev,
        "final": final,
        "central_task_candidate_wins": central_wins,
        "gates": gates,
        "all_gates_passed": all(gates.values()),
        "local_application_ready": all(gates.values()),
        "smallest_remaining_defect": substantive.get("smallest_remaining_defect"),
        "claims_supported": substantive["claims_supported"],
        "claims_not_supported": substantive["claims_not_supported"],
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--private-dir", type=Path, required=True)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = aggregate(args.private_dir.resolve())
    rendered = json.dumps(result, indent=2, ensure_ascii=False)
    if args.output:
        args.output.write_text(rendered + "\n", encoding="utf-8")
    else:
        print(rendered)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
