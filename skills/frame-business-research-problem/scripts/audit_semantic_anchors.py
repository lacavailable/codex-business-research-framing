"""Deterministic contract and review signals for lightweight manuscript plans."""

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
WORD = re.compile(r"[A-Za-z0-9]+(?:['-][A-Za-z0-9]+)*")
CAUSAL_CONNECTOR = re.compile(
    r"\b(because|therefore|thus|hence|forcing|causes?|caused|"
    r"leads?\s+to|leading\s+to|results?\s+in|resulting\s+in)\b",
    re.IGNORECASE,
)
NEUTRAL_TO_TRADEOFF = re.compile(
    r"\b(scarc(?:e|ity)|shortage|competition|compete|urgent|urgency|"
    r"congestion|trade-?off|service deterioration|excessive cost)\b",
    re.IGNORECASE,
)
BUSINESS_DELIVERABLES = {
    "business_problem",
    "introduction",
    "research_question",
    "managerial_implication",
}
MERGE_CHECKS = {
    "subjects",
    "timing",
    "scope",
    "objects",
    "modifier_scope",
    "causal_strength",
}
ADMITTED = {"explicitly_supplied", "logically_implied"}
NUMBER_CLASSES = {
    "supplied_value",
    "structure",
    "schema_version",
    "transparent_arithmetic",
    "empirical_claim",
}


def phrase_present(text: str, phrase: str) -> bool:
    return phrase.casefold() in text.casefold()


def word_count(text: str) -> int:
    """Count English words and numbers with stable hyphen/apostrophe handling."""
    return len(WORD.findall(text))


def add(flags: list[dict[str, str]], flag_type: str, **values: object) -> None:
    item = {"type": flag_type}
    item.update({key: str(value) for key, value in values.items()})
    flags.append(item)


def audit(payload: dict) -> dict:
    draft = payload.get("draft", "")
    deliverable = payload.get("deliverable", "")
    mode = payload.get("mode")
    flags: list[dict[str, str]] = []

    anchors_by_id: dict[str, dict] = {}
    for anchor in payload.get("anchors", []):
        source_id = str(anchor.get("source_id", "unknown"))
        if source_id in anchors_by_id:
            add(flags, "duplicate_anchor_id", source_id=source_id)
        anchors_by_id[source_id] = anchor
        required_any = anchor.get("required_any", [])
        if required_any and not any(phrase_present(draft, p) for p in required_any):
            add(flags, "missing_required_anchor", source_id=source_id)
        for phrase in anchor.get("forbidden_any", []):
            if phrase_present(draft, phrase):
                add(
                    flags,
                    "forbidden_semantic_drift",
                    source_id=source_id,
                    value=phrase,
                )
        if anchor.get("scope") == "singular":
            for phrase in anchor.get("plural_markers", []):
                if phrase_present(draft, phrase):
                    add(
                        flags,
                        "singular_to_plural_drift",
                        source_id=source_id,
                        value=phrase,
                    )

    abstractions_by_id: dict[str, dict] = {}
    for abstraction in payload.get("abstractions", []):
        abstraction_id = str(abstraction.get("abstraction_id", "unknown"))
        if abstraction_id in abstractions_by_id:
            add(flags, "duplicate_abstraction_id", abstraction_id=abstraction_id)
        abstractions_by_id[abstraction_id] = abstraction
        for source_id in abstraction.get("anchor_ids", []):
            if source_id not in anchors_by_id:
                add(
                    flags,
                    "unknown_abstraction_anchor",
                    abstraction_id=abstraction_id,
                    source_id=source_id,
                )
        if abstraction.get("provenance") not in ADMITTED:
            add(
                flags,
                "inadmissible_abstraction",
                abstraction_id=abstraction_id,
                provenance=abstraction.get("provenance", "missing"),
            )
        for phrase in abstraction.get("forbidden_implications", []):
            if phrase_present(draft, phrase):
                add(
                    flags,
                    "forbidden_managerial_implication",
                    abstraction_id=abstraction_id,
                    value=phrase,
                )
        if deliverable in BUSINESS_DELIVERABLES:
            required_technical = {
                term.casefold()
                for term in abstraction.get("technical_terms_that_must_remain", [])
            }
            for term in abstraction.get("technical_terms_to_suppress", []):
                if term.casefold() not in required_technical and phrase_present(draft, term):
                    add(
                        flags,
                        "avoidable_technical_language",
                        abstraction_id=abstraction_id,
                        value=term,
                    )

    sentence_plan = payload.get("sentence_plan", [])
    for sentence in sentence_plan:
        sentence_id = str(sentence.get("sentence_id", "unknown"))
        anchor_ids = sentence.get("anchor_ids", [])
        if not anchor_ids:
            add(flags, "sentence_without_anchor", sentence_id=sentence_id)
        for source_id in anchor_ids:
            anchor = anchors_by_id.get(source_id)
            if anchor is None:
                add(
                    flags,
                    "unknown_sentence_anchor",
                    sentence_id=sentence_id,
                    source_id=source_id,
                )
            elif (
                anchor.get("provenance") == "not_supplied"
                and sentence.get("sentence_function")
                not in {"conditional_application", "implementation_boundary", "evidence_boundary"}
            ):
                add(
                    flags,
                    "not_supplied_narrative_glue",
                    sentence_id=sentence_id,
                    source_id=source_id,
                )
        abstraction_id = sentence.get("abstraction_id")
        if deliverable in BUSINESS_DELIVERABLES and abstraction_id not in abstractions_by_id:
            add(
                flags,
                "missing_managerial_abstraction",
                sentence_id=sentence_id,
            )
        if len(anchor_ids) > 1:
            compatibility = sentence.get("merge_compatibility", {})
            compatible = (
                sentence.get("may_merge") is True
                and MERGE_CHECKS <= set(compatibility)
                and all(compatibility.get(item) is True for item in MERGE_CHECKS)
            )
            if not compatible:
                add(flags, "incompatible_anchor_merge", sentence_id=sentence_id)
        for phrase in sentence.get("required_any", []):
            if not phrase_present(draft, phrase):
                add(
                    flags,
                    "missing_sentence_requirement",
                    sentence_id=sentence_id,
                    value=phrase,
                )
        for phrase in sentence.get("forbidden_any", []):
            if phrase_present(draft, phrase):
                add(
                    flags,
                    "modifier_scope_or_object_drift",
                    sentence_id=sentence_id,
                    value=phrase,
                )
        for term in sentence.get("prohibited_terminology", []):
            if phrase_present(draft, term):
                add(
                    flags,
                    "prohibited_terminology",
                    sentence_id=sentence_id,
                    value=term,
                )
        if mode == "repair" and sentence.get("changed_clause_ids"):
            if not sentence.get("repair_reasons"):
                add(flags, "unexplained_repair", sentence_id=sentence_id)

    if (
        sentence_plan
        and CAUSAL_CONNECTOR.search(draft)
        and not any(
            sentence.get("causal_strength") == "explicit_causal"
            for sentence in sentence_plan
        )
    ):
        add(flags, "unsupported_causal_connector")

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
            add(flags, "unclassified_number", value=value)
        elif item["classification"] == "empirical_claim" and not item.get(
            "supported", False
        ):
            add(flags, "unsupported_empirical_fact", value=value)

    if deliverable in {"business_problem", "introduction", "research_question"}:
        questions = " ".join(QUESTION.findall(draft))
        for match in TECHNICAL_QUESTION.finditer(questions):
            add(flags, "technical_business_conflation", value=match.group(0))

    permissions = set(payload.get("claim_permissions", []))
    folded = draft.casefold()
    if (
        "runtime_to_profit" not in permissions
        and re.search(r"\b(runtime|solve time|faster)\b", folded)
        and re.search(r"\b(profit|revenue|value)\b", folded)
    ):
        add(flags, "runtime_to_profit_conversion")
    if (
        "compiler_strengthening" not in permissions
        and re.search(r"\b(compiler|compile|coefficient)\b", folded)
        and re.search(r"\b(stronger|strengthen|tighter relaxation)\b", folded)
    ):
        add(flags, "compiler_to_strengthening_conversion")
    if (
        "global_ideality" not in permissions
        and re.search(r"\b(local hull|local convex hull)\b", folded)
        and re.search(r"\b(global(?:ly)? ideal|global ideality)\b", folded)
    ):
        add(flags, "local_hull_to_global_ideality")
    if (
        "economic_tension" not in permissions
        and re.search(r"\b(allocation|configuration|shared resource)\b", folded)
        and NEUTRAL_TO_TRADEOFF.search(draft)
    ):
        add(flags, "neutral_allocation_to_tradeoff")

    contract = payload.get("length_contract", {})
    count = word_count(draft)
    kind = contract.get("kind")
    if kind == "range":
        minimum = contract.get("min_words")
        maximum = contract.get("max_words")
        if not isinstance(minimum, int) or not isinstance(maximum, int):
            add(flags, "invalid_length_contract")
        elif not minimum <= count <= maximum:
            add(
                flags,
                "explicit_length_failure",
                count=count,
                minimum=minimum,
                maximum=maximum,
            )
    elif kind == "maximum":
        maximum = contract.get("max_words")
        if not isinstance(maximum, int):
            add(flags, "invalid_length_contract")
        elif count > maximum:
            add(
                flags,
                "explicit_length_failure",
                count=count,
                maximum=maximum,
            )

    if deliverable == "managerial_implication":
        pathway = payload.get("managerial_pathway", {})
        required = {
            "user",
            "conditions",
            "decision",
            "intermediate_consequence",
            "unestablished_final_outcome",
            "links",
        }
        if not required <= set(pathway) or not pathway.get("links"):
            add(flags, "incomplete_managerial_pathway")

    counts: dict[str, int] = {}
    for flag in flags:
        counts[flag["type"]] = counts.get(flag["type"], 0) + 1
    return {
        "passed": not flags,
        "flags": flags,
        "counts": counts,
        "word_count": count,
        "authority": "deterministic_review_signal_not_semantic_equivalence",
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
