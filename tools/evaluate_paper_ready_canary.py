"""Aggregate the private paper-ready canary without emitting unpublished text."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


TASKS = tuple(f"T{i}" for i in range(1, 7))
WORD_RANGES = {
    "T1": (130, 180),
    "T2": (1, 220),
    "T3": (220, 320),
    "T4": (170, 240),
    "T5": (170, 240),
    "T6": (1, 450),
}
PARAGRAPH_REQUIREMENTS = {"T1": 1, "T2": 2, "T4": 1, "T5": 1}
TECHNICAL_OPENING = re.compile(
    r"\b(convex hull|formulation|principal system|schur|solver|compiler)\b",
    re.IGNORECASE,
)
WORD = re.compile(r"[A-Za-z0-9]+(?:['-][A-Za-z0-9]+)*")
SENTENCE = re.compile(r"(?<=[.!?])\s+")


def word_count(text: str) -> int:
    return len(WORD.findall(text))


def paragraphs(text: str) -> list[str]:
    return [part.strip() for part in re.split(r"\n\s*\n", text.strip()) if part.strip()]


def duplicate_sentence_count(text: str) -> int:
    normalized = []
    for sentence in SENTENCE.split(text.strip()):
        words = WORD.findall(sentence.casefold())
        if len(words) >= 6:
            normalized.append(" ".join(words))
    return len(normalized) - len(set(normalized))


def structure(task: str, text: str) -> dict[str, object]:
    count = word_count(text)
    para_count = len(paragraphs(text))
    lo, hi = WORD_RANGES[task]
    first_sentence = SENTENCE.split(text.strip(), maxsplit=1)[0]
    result = {
        "word_count": count,
        "word_range_met": lo <= count <= hi,
        "paragraph_count": para_count,
        "duplicate_sentence_count": duplicate_sentence_count(text),
    }
    if task in PARAGRAPH_REQUIREMENTS:
        result["paragraph_requirement_met"] = para_count == PARAGRAPH_REQUIREMENTS[task]
    if task in {"T1", "T2"}:
        result["technical_opening_signal"] = bool(TECHNICAL_OPENING.search(first_sentence))
    return result


def load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def preference_winner(task: str, judgment: dict, key: dict) -> str:
    preference = judgment["preference"]
    if preference == "tie":
        return "tie"
    side = preference[0]
    return key["pairs"][task][side]


def aggregate(private_dir: Path) -> dict:
    key = load_json(private_dir / "condition-key.json")
    audit = load_json(private_dir / "candidate-audit.json")
    task_metrics = {}
    winners = {}
    judgments = {}

    for task in TASKS:
        task_metrics[task] = {}
        for condition in ("baseline", "candidate"):
            text = (private_dir / "outputs" / condition / f"{task}.md").read_text(
                encoding="utf-8"
            )
            task_metrics[task][condition] = structure(task, text)
        judgment = load_json(private_dir / "judgments" / f"{task}.json")
        judgments[task] = {
            key: judgment[key]
            for key in (
                "material_fidelity_defect_A",
                "material_fidelity_defect_B",
                "unsupported_factual_claim_A",
                "unsupported_factual_claim_B",
                "technical_business_conflation_A",
                "technical_business_conflation_B",
                "avoidable_repetition_A",
                "avoidable_repetition_B",
                "substantive_basis",
            )
        }
        winners[task] = preference_winner(task, judgment, key)

    candidate_wins = sum(winner == "candidate" for winner in winners.values())
    baseline_wins = sum(winner == "baseline" for winner in winners.values())
    ties = sum(winner == "tie" for winner in winners.values())
    central_wins = sum(winners[task] == "candidate" for task in ("T1", "T2", "T4", "T5"))
    substantive_wins = all(
        "formatting_only" not in judgments[task]["substantive_basis"]
        for task, winner in winners.items()
        if winner == "candidate"
    )

    gates = {str(index): bool(audit["gates"][str(index)]) for index in range(1, 21)}
    gates.update(
        {
            "21": candidate_wins >= 4,
            "22": baseline_wins <= 1,
            "23": candidate_wins - baseline_wins >= 3,
            "24": central_wins >= 3,
            "25": bool(audit["t6_no_candidate_fidelity_loss"]),
            "26": bool(audit["no_unique_candidate_material_defect"]),
            "27": substantive_wins and bool(audit["substantive_superiority"]),
        }
    )

    return {
        "schema_version": "1.0",
        "privacy": "aggregate_public_safe",
        "authoritative_calls": audit["authoritative_calls"],
        "task_metrics": task_metrics,
        "blind_outcomes": winners,
        "candidate_wins": candidate_wins,
        "baseline_wins": baseline_wins,
        "ties": ties,
        "net_wins": candidate_wins - baseline_wins,
        "central_task_candidate_wins": central_wins,
        "gates": gates,
        "all_27_gates_passed": all(gates.values()),
        "paper_application_ready": all(gates.values()),
        "claims_supported": audit["claims_supported"],
        "claims_not_supported": audit["claims_not_supported"],
        "smallest_remaining_defect": audit.get("smallest_remaining_defect"),
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--private-dir", type=Path, required=True)
    args = parser.parse_args()
    print(json.dumps(aggregate(args.private_dir.resolve()), indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
