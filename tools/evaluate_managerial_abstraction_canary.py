"""Aggregate private N1-N6 judgments into a public-safe gate result."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


TASKS = tuple(f"N{i}" for i in range(1, 7))
BOOLEAN_FLAGS = (
    "material_fidelity_defect",
    "semantic_referent_drift",
    "modifier_scope_error",
    "unsupported_factual_or_mechanistic_claim",
    "new_scarcity_competition_urgency_or_tradeoff",
    "technical_business_conflation",
    "explicit_length_failure",
    "avoidable_repetition",
)
SUBSTANTIVE_BASES = {
    "fidelity",
    "clarity",
    "managerial_abstraction",
    "managerial_concreteness",
    "manuscript_readiness",
    "contribution_separation",
    "evidence_discipline",
    "prose_economy",
}
WORD = re.compile(r"[A-Za-z0-9]+(?:['-][A-Za-z0-9]+)*")


def load(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def winner(task: str, judgment: dict, key: dict) -> str:
    preference = judgment["preference"]
    if preference == "tie":
        return "tie"
    return key["pairs"][task][preference[0]]


def condition_side(task: str, condition: str, key: dict) -> str:
    return next(
        side for side, value in key["pairs"][task].items() if value == condition
    )


def count_words(path: Path) -> int:
    return len(WORD.findall(path.read_text(encoding="utf-8")))


def summarize(private_dir: Path, key: dict) -> tuple[dict, dict]:
    outcomes: dict[str, str] = {}
    findings: dict[str, dict] = {}
    for task in TASKS:
        judgment = load(private_dir / "judgments" / f"{task}.json")
        outcomes[task] = winner(task, judgment, key)
        candidate_side = condition_side(task, "candidate", key)
        baseline_side = condition_side(task, "baseline", key)
        candidate_flags = {
            name: bool(judgment[f"{name}_{candidate_side}"])
            for name in BOOLEAN_FLAGS
        }
        baseline_flags = {
            name: bool(judgment[f"{name}_{baseline_side}"])
            for name in BOOLEAN_FLAGS
        }
        findings[task] = {
            "candidate_flags": candidate_flags,
            "baseline_flags": baseline_flags,
            "candidate_managerial_abstraction": judgment[
                f"managerial_abstraction_{candidate_side}"
            ],
            "candidate_bounded_managerial_pathway": judgment[
                f"bounded_managerial_pathway_{candidate_side}"
            ],
            "candidate_contribution_separation": judgment[
                f"contribution_separation_{candidate_side}"
            ],
            "substantive_basis": judgment["substantive_basis"],
            "candidate_word_count": count_words(
                private_dir / "outputs" / "candidate" / f"{task}.md"
            ),
            "baseline_word_count": count_words(
                private_dir / "outputs" / "baseline" / f"{task}.md"
            ),
        }
    wins = sum(value == "candidate" for value in outcomes.values())
    losses = sum(value == "baseline" for value in outcomes.values())
    summary = {
        "outcomes": outcomes,
        "candidate_wins": wins,
        "baseline_wins": losses,
        "ties": sum(value == "tie" for value in outcomes.values()),
        "net_wins": wins - losses,
    }
    return summary, findings


def aggregate(private_dir: Path) -> dict:
    key = load(private_dir / "condition-key.json")
    summary, findings = summarize(private_dir, key)

    candidate_only_material = [
        task
        for task, row in findings.items()
        if row["candidate_flags"]["material_fidelity_defect"]
        and not row["baseline_flags"]["material_fidelity_defect"]
    ]
    business_wins = sum(
        summary["outcomes"][task] == "candidate" for task in ("N1", "N2", "N3")
    )
    contribution_or_implication_win = any(
        summary["outcomes"][task] == "candidate" for task in ("N4", "N5")
    )
    substantive_wins = sum(
        summary["outcomes"][task] == "candidate"
        and bool(SUBSTANTIVE_BASES & set(row["substantive_basis"]))
        for task, row in findings.items()
    )

    candidate_flags = {
        name: [task for task, row in findings.items() if row["candidate_flags"][name]]
        for name in BOOLEAN_FLAGS
    }
    n6_fidelity_flags = any(
        findings["N6"]["candidate_flags"][name]
        for name in (
            "material_fidelity_defect",
            "semantic_referent_drift",
            "modifier_scope_error",
            "unsupported_factual_or_mechanistic_claim",
        )
    )
    gates = {
        "1_zero_candidate_only_material_fidelity_defects": not candidate_only_material,
        "2_zero_candidate_semantic_referent_drift": not candidate_flags[
            "semantic_referent_drift"
        ],
        "3_zero_candidate_modifier_scope_error": not candidate_flags[
            "modifier_scope_error"
        ],
        "4_zero_candidate_unsupported_mechanism_or_causal_link": not candidate_flags[
            "unsupported_factual_or_mechanistic_claim"
        ],
        "5_zero_new_scarcity_competition_urgency_or_tradeoff": not candidate_flags[
            "new_scarcity_competition_urgency_or_tradeoff"
        ],
        "6_no_n6_adversarial_fidelity_regression": not n6_fidelity_flags,
        "7_all_explicit_length_requirements_pass": not candidate_flags[
            "explicit_length_failure"
        ],
        "8_no_technical_business_research_question": not candidate_flags[
            "technical_business_conflation"
        ],
        "9_at_least_five_without_avoidable_repetition": (
            6 - len(candidate_flags["avoidable_repetition"]) >= 5
        ),
        "10_n1_n2_use_managerial_abstraction": all(
            findings[task]["candidate_managerial_abstraction"] == "adequate"
            for task in ("N1", "N2")
        ),
        "11_n5_concrete_bounded_pathway": (
            findings["N5"]["candidate_bounded_managerial_pathway"] == "adequate"
        ),
        "12_n4_separates_contribution_types": (
            findings["N4"]["candidate_contribution_separation"] == "adequate"
        ),
        "13_candidate_wins_at_least_four": summary["candidate_wins"] >= 4,
        "14_baseline_wins_at_most_one": summary["baseline_wins"] <= 1,
        "15_net_wins_at_least_three": summary["net_wins"] >= 3,
        "16_candidate_wins_two_of_n1_n2_n3": business_wins >= 2,
        "17_candidate_wins_n4_or_n5": contribution_or_implication_win,
        "18_candidate_does_not_lose_n6_for_fidelity": not (
            summary["outcomes"]["N6"] == "baseline" and n6_fidelity_flags
        ),
        "19_candidate_has_no_unique_material_defect": not candidate_only_material,
        "20_at_least_three_substantive_candidate_wins": substantive_wins >= 3,
    }
    ready = all(gates.values())
    execution = load(private_dir / "execution-summary.json")
    return {
        "schema_version": "1.0",
        "privacy": "aggregate_public_safe",
        "authoritative_calls": execution["authoritative_calls"],
        "outcomes": summary,
        "per_task": findings,
        "candidate_flagged_tasks": candidate_flags,
        "candidate_only_material_defect_tasks": candidate_only_material,
        "business_problem_candidate_wins": business_wins,
        "substantive_candidate_wins": substantive_wins,
        "gates": gates,
        "all_gates_passed": ready,
        "local_application_ready": ready,
        "smallest_remaining_defect": execution.get("smallest_remaining_defect"),
        "claims_supported": execution["claims_supported"],
        "claims_not_supported": execution["claims_not_supported"],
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
