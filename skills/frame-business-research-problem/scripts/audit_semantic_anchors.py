"""Deterministic review signals for a semantic-anchor ledger and draft."""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


NUMBER = re.compile(r"(?<![\w.])\d+(?:\.\d+)?%?(?!\w)")
QUESTION = re.compile(r"[^?]*\?", re.DOTALL)
TECHNICAL_QUESTION = re.compile(
    r"\b(formulation|integer solution|integer validity|relaxation|solver|proof|"
    r"compiler|convex hull|ideality|branch-and-bound)\b",
    re.IGNORECASE,
)
NUMBER_CLASSES = {
    "supplied_value",
    "structure",
    "schema_version",
    "transparent_arithmetic",
    "empirical_claim",
}


def phrase_present(text: str, phrase: str) -> bool:
    return phrase.casefold() in text.casefold()


def audit(payload: dict) -> dict:
    draft = payload.get("draft", "")
    deliverable = payload.get("deliverable", "")
    flags: list[dict[str, str]] = []

    for anchor in payload.get("anchors", []):
        source_id = str(anchor.get("source_id", "unknown"))
        required_any = anchor.get("required_any", [])
        if required_any and not any(phrase_present(draft, p) for p in required_any):
            flags.append({"type": "missing_required_anchor", "source_id": source_id})
        for phrase in anchor.get("forbidden_any", []):
            if phrase_present(draft, phrase):
                flags.append(
                    {
                        "type": "forbidden_semantic_drift",
                        "source_id": source_id,
                        "value": phrase,
                    }
                )
        if anchor.get("scope") == "singular":
            for phrase in anchor.get("plural_markers", []):
                if phrase_present(draft, phrase):
                    flags.append(
                        {
                            "type": "singular_to_plural_drift",
                            "source_id": source_id,
                            "value": phrase,
                        }
                    )

    registry = {}
    for item in payload.get("numbers", []):
        value = str(item["value"])
        classification = item["classification"]
        if classification not in NUMBER_CLASSES:
            raise ValueError(f"unknown number classification: {classification}")
        registry[value] = item

    for value in NUMBER.findall(draft):
        item = registry.get(value)
        if item is None:
            flags.append({"type": "unclassified_number", "value": value})
        elif item["classification"] == "empirical_claim" and not item.get(
            "supported", False
        ):
            flags.append({"type": "unsupported_empirical_fact", "value": value})

    if deliverable in {"business_problem", "introduction", "research_question"}:
        questions = " ".join(QUESTION.findall(draft))
        for match in TECHNICAL_QUESTION.finditer(questions):
            flags.append(
                {
                    "type": "technical_business_conflation",
                    "value": match.group(0),
                }
            )

    counts: dict[str, int] = {}
    for flag in flags:
        counts[flag["type"]] = counts.get(flag["type"], 0) + 1
    return {"passed": not flags, "flags": flags, "counts": counts}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("input", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    result = audit(json.loads(args.input.read_text(encoding="utf-8")))
    rendered = json.dumps(result, indent=2, ensure_ascii=False)
    if args.output:
        args.output.write_text(rendered + "\n", encoding="utf-8")
    else:
        print(rendered)
    return 0 if result["passed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
