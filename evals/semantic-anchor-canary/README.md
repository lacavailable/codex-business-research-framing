# Semantic-Anchor Development Canary

This package defines a bounded product-development comparison between the same generation model with and without `frame-business-research-problem`.

The private task text, manuscript excerpts, prompts, raw outputs, blinded pairs, judgments, and condition key remain in ignored local storage. Public files contain only the frozen protocol, sanitized task descriptions, metric definitions, and aggregate results.

The four-task development set may guide this single candidate revision. The fresh six-task manuscript-grounded final set is used once as the held-out merge gate. This is not evaluator calibration, official validation, expert validation, or a release evaluation.

The frozen result is recorded in [results.json](results.json). The gate failed, so the candidate remains experimental and is not authorized for manuscript application.
