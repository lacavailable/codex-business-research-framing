"""Deterministic review signals for minimal fidelity editing.

Deterministic signals do not prove semantic equivalence.
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path


WORD = re.compile(r"[A-Za-z0-9]+(?:['’][A-Za-z0-9]+)*")
NUMBER = re.compile(r"(?<![\w.])\d+(?:\.\d+)?%?(?!\w)")
QUESTION = re.compile(r"[^?]*\?", re.DOTALL)
TECHNICAL_QUESTION = re.compile(
    r"\b(formulation|integer solution|integer validity|relaxation|solver|proof|"
    r"compiler|convex hull|ideality|branch-and-bound)\b",
    re.IGNORECASE,
)
CAUSAL_CONNECTOR = re.compile(
    r"\b(because|therefore|thus|forcing|leading to|results? in|causes?|drives?)\b",
    re.IGNORECASE,
)
COMPUTATIONAL_OVERCLAIMS = (
    (
        "runtime_to_value",
        re.compile(
            r"\b(faster|speedup|runtime|solve time)\b.{0,80}"
            r"\b(profit|revenue growth|service improvement|customer satisfaction)\b",
            re.IGNORECASE,
        ),
    ),
    (
        "compiler_to_strengthening",
        re.compile(
            r"\bcompiler\b.{0,80}\b(stronger|strengthens|tightens)\b|\b"
            r"(stronger|strengthens|tightens)\b.{0,80}\bcompiler\b",
            re.IGNORECASE,
        ),
    ),
    (
        "local_hull_to_global_ideality",
        re.compile(
            r"\b(global(?:ly)? ideal|ideal global|global convex hull)\b",
            re.IGNORECASE,
        ),
    ),
)
NUMBER_CLASSES = {
    "supplied_value",
    "structure",
    "schema_version",
    "transparent_arithmetic",
    "empirical_claim",
}
PROPOSITION_FIELDS = {
    "source_id",
    "subject",
    "relation",
    "object",
    "timing",
    "scope",
    "causal_strength",
    "provenance",
}


def phrase_present(text: str, phrase: str) -> bool:
    return phrase.casefold() in text.casefold()


def count_words(text: str) -> int:
    return len(WORD.findall(text))


def audit(payload: dict) -> dict:
    draft = str(payload.get("draft", ""))
    deliverable = str(payload.get("deliverable", ""))
    flags: list[dict[str, object]] = []

    for proposition in payload.get("protected_propositions", payload.get("anchors", [])):
        source_id = str(proposition.get("source_id", "unknown"))
        if payload.get("require_complete_propositions", False):
            missing = sorted(PROPOSITION_FIELDS - set(proposition))
            if missing:
                flags.append(
                    {
                        "type": "incomplete_protected_proposition",
                        "source_id": source_id,
                        "fields": missing,
                    }
                )
        required_any = proposition.get("required_any", [])
        if required_any and not any(phrase_present(draft, p) for p in required_any):
            flags.append({"type": "missing_protected_proposition", "source_id": source_id})
        forbidden = proposition.get(
            "forbidden_substitution", proposition.get("forbidden_any", [])
        )
        if isinstance(forbidden, str):
            forbidden = [forbidden]
        for phrase in forbidden:
            if phrase_present(draft, phrase):
                flags.append(
                    {
                        "type": "registered_forbidden_substitution",
                        "source_id": source_id,
                        "value": phrase,
                    }
                )
        if proposition.get("scope") == "singular":
            for phrase in proposition.get("plural_markers", []):
                if phrase_present(draft, phrase):
                    flags.append(
                        {
                            "type": "singular_to_plural_shift",
                            "source_id": source_id,
                            "value": phrase,
                        }
                    )
        for phrase in proposition.get("generalization_markers", []):
            if phrase_present(draft, phrase):
                flags.append(
                    {
                        "type": "local_to_general_shift",
                        "source_id": source_id,
                        "value": phrase,
                    }
                )

    source_vocabulary = {
        str(item).casefold() for item in payload.get("source_vocabulary", [])
    }
    synonyms = {
        str(item).casefold() for item in payload.get("allowed_transparent_synonyms", [])
    }
    for phrase in payload.get("substantive_noun_watchlist", []):
        normalized = str(phrase).casefold()
        if (
            phrase_present(draft, str(phrase))
            and normalized not in source_vocabulary
            and normalized not in synonyms
        ):
            flags.append(
                {"type": "new_substantive_noun_candidate", "value": str(phrase)}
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
            flags.append({"type": "unsupported_empirical_number", "value": value})

    allowed_causal = {
        str(item).casefold() for item in payload.get("allowed_causal_connectors", [])
    }
    for match in CAUSAL_CONNECTOR.finditer(draft):
        connector = match.group(0)
        if connector.casefold() not in allowed_causal:
            flags.append(
                {"type": "unsupported_causal_connector_candidate", "value": connector}
            )

    if deliverable in {"business_problem", "introduction", "research_question"}:
        questions = " ".join(QUESTION.findall(draft))
        for match in TECHNICAL_QUESTION.finditer(questions):
            flags.append(
                {"type": "technical_business_conflation", "value": match.group(0)}
            )

    for label, pattern in COMPUTATIONAL_OVERCLAIMS:
        if pattern.search(draft):
            flags.append({"type": "prohibited_computational_overclaim", "value": label})

    length = payload.get("length_contract")
    word_count = count_words(draft)
    if length:
        minimum = length.get("min_words")
        maximum = length.get("max_words")
        if minimum is not None and word_count < int(minimum):
            flags.append(
                {
                    "type": "explicit_length_failure",
                    "value": "below_minimum",
                    "word_count": word_count,
                }
            )
        if maximum is not None and word_count > int(maximum):
            flags.append(
                {
                    "type": "explicit_length_failure",
                    "value": "above_maximum",
                    "word_count": word_count,
                }
            )

    counts: dict[str, int] = {}
    for flag in flags:
        label = str(flag["type"])
        counts[label] = counts.get(label, 0) + 1
    return {
        "passed": not flags,
        "word_count": word_count,
        "flags": flags,
        "counts": counts,
        "disclaimer": "Deterministic signals do not prove semantic equivalence.",
    }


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
