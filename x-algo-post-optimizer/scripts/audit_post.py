#!/usr/bin/env python3
"""Heuristic X post/article audit grounded in public scoring surfaces.

This does not calculate X ranking. It flags content features that map to
public source signals such as dwell, share, click, profile click, photo expand,
video quality view, and negative feedback surfaces.
"""

from __future__ import annotations

import argparse
import re
from pathlib import Path


AUDIENCE_TERMS = {
    "job seeker",
    "builder",
    "founder",
    "engineer",
    "creator",
    "student",
    "new grad",
    "developer",
    "operator",
    "marketer",
    "designer",
    "recruiter",
}

SAVE_TERMS = {
    "checklist",
    "template",
    "prompt",
    "rubric",
    "guide",
    "playbook",
    "repo",
    "skill",
    "workflow",
    "system",
    "bookmark",
}

MEDIA_TERMS = {"image", "diagram", "screenshot", "video", "clip", "screen recording", "chart"}
SOURCE_TERMS = {"source", "code", "repo", "github", "paper", "study", "docs", "official"}
RISK_TERMS = {"guarantee", "always", "secret", "hack", "trick", "viral guaranteed", "10x"}


def clamp(value: int) -> int:
    return max(0, min(100, value))


def has_any(text: str, terms: set[str]) -> bool:
    lower = text.lower()
    return any(term in lower for term in terms)


def audit(text: str) -> dict[str, object]:
    words = re.findall(r"\b[\w'-]+\b", text)
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    first_lines = " ".join(lines[:5]).lower()

    score = 45
    findings: list[str] = []
    improvements: list[str] = []

    if has_any(first_lines, AUDIENCE_TERMS):
        score += 10
        findings.append("Routing: early audience/problem language is present.")
    else:
        improvements.append("Add the target reader or painful problem in the first 1-2 lines.")

    if len(words) >= 250:
        score += 8
        findings.append("Dwell: enough substance for long-read dwell if structure is strong.")
    elif len(words) < 80:
        improvements.append("Add a concrete mechanism, example, or payoff so the post has more dwell surface.")

    if has_any(text, SAVE_TERMS):
        score += 12
        findings.append("Save/share: reusable artifact language is present.")
    else:
        improvements.append("Add a reusable asset: checklist, prompt, rubric, repo, skill, or source map.")

    if "?" in text:
        score += 5
        findings.append("Reply: includes a question or open loop.")
    else:
        improvements.append("Consider one specific question or debatable thesis that invites useful replies.")

    if has_any(text, MEDIA_TERMS):
        score += 6
        findings.append("Media: media language is present; verify it earns photo expand or video quality view.")
    else:
        improvements.append("Consider a useful infographic, annotated screenshot, or proof video if it clarifies the idea.")

    if has_any(text, SOURCE_TERMS):
        score += 7
        findings.append("Trust: source/proof language is present.")
    else:
        improvements.append("Add a source, artifact, or caveat to reduce trust risk.")

    if has_any(text, RISK_TERMS):
        score -= 12
        improvements.append("Remove hypey certainty; it can increase negative feedback risk.")

    if len(words) > 1800:
        score -= 8
        improvements.append("This is long. Move full prompts/details to a repo, appendix, or reply to reduce drop-off.")

    return {
        "score": clamp(score),
        "word_count": len(words),
        "line_count": len(lines),
        "findings": findings,
        "improvements": improvements,
    }


def main() -> int:
    parser = argparse.ArgumentParser()
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument("--file", type=Path)
    group.add_argument("--text")
    args = parser.parse_args()

    text = args.text if args.text is not None else args.file.read_text(encoding="utf-8")
    result = audit(text)

    print(f"Score: {result['score']}/100")
    print(f"Words: {result['word_count']}")
    print(f"Non-empty lines: {result['line_count']}")
    print()
    print("Findings:")
    for item in result["findings"] or ["No strong positive heuristics detected."]:
        print(f"- {item}")
    print()
    print("Improvements:")
    for item in result["improvements"] or ["No obvious mechanical gaps detected. Apply source-backed judgment next."]:
        print(f"- {item}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
