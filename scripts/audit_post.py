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

HIGH_TRUST_AUTHORITIES = {
    "anthropic",
    "openai",
    "airbnb",
    "eric schmidt",
    "mark cuban",
}

MEDIUM_AUTHORITIES = {
    "a16z",
    "andreessen",
    "roy lee",
    "cluely",
    "gary vee",
}

CONTROVERSY_TERMS = {
    "dead",
    "right",
    "wrong",
    "doesn't matter",
    "does not matter",
    "belongs to",
    "not the coders",
    "not coders",
    "cooked",
    "nuked",
}

MARKET_TERMS = {
    "million",
    "billion",
    "companies",
    "ceo",
    "raised",
    "funding",
    "series a",
}

HYPE_PENALTY_TERMS = {
    "million-dollar",
    "only using ai",
    "never written a single line",
    "doesn't matter anymore",
    "does not matter anymore",
    "most valuable",
    "entirely with ai",
}

FRAGILE_TRUST_TERMS = {
    "cluely",
    "cheat",
    "undetectable",
    "rage bait",
    "rage-bait",
}

ALGO_CLAIM_TERMS = {
    "x algos",
    "x algorithm",
    "x algorithms",
    "new x algorithms",
    "algo",
    "algos",
    "algorithm",
    "algorithms",
}

HARD_PROOF_TERMS = {
    "screenshot",
    "screenshots",
    "csv",
    "spreadsheet",
    "dataset",
    "data",
    "chart",
    "source file",
    "github",
    "repo",
    "code",
    "official",
}

ABSOLUTE_ALGO_TERMS = {
    "outperform either alone every time",
    "mass-printing impressions",
    "mass-reach",
    "volume is killing reach",
    "no reach",
    "every post needs",
    "what's dead",
    "what just won",
}

SATURATED_META_TERMS = {
    "what's dead",
    "what wins",
    "what just won",
    "formats that are",
    "tone that wins",
    "the play starting today",
    "stop chasing formats",
}

INSULT_TERMS = {
    "most of you couldn't",
    "most of you could not",
    "you couldn't do that",
    "you could not do that",
}

CATEGORY_HOOK_TERMS = {
    "x algos:",
    "algos:",
    "what's dead and what wins",
    "what wins for bangers",
    "formats that are mass-printing",
}

BROKEN_BELIEF_TERMS = {
    "not the",
    "is not",
    "isn't",
    "dead because",
    "killing",
    "wrong",
    "the biggest surprise",
    "the real",
    "proof is",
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

def count_any(text: str, terms: set[str]) -> int:
    lower = text.lower()
    return sum(1 for term in terms if term in lower)


def audit(text: str) -> dict[str, object]:
    words = re.findall(r"\b[\w'-]+\b", text)
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    first_lines = " ".join(lines[:5]).lower()
    first_two_lines = " ".join(lines[:2]).lower()
    lower = text.lower()

    score = 45
    routing_multiplier = 1.0
    trust_penalty = 0
    findings: list[str] = []
    improvements: list[str] = []
    action_motives: dict[str, str] = {}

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

    high_authority_count = count_any(text, HIGH_TRUST_AUTHORITIES)
    medium_authority_count = count_any(text, MEDIUM_AUTHORITIES)
    controversy_count = count_any(text, CONTROVERSY_TERMS)
    market_count = count_any(text, MARKET_TERMS)
    hype_count = count_any(text, HYPE_PENALTY_TERMS)
    fragile_count = count_any(text, FRAGILE_TRUST_TERMS)
    algo_claim_count = count_any(text, ALGO_CLAIM_TERMS)
    hard_proof_count = count_any(text, HARD_PROOF_TERMS)
    absolute_algo_count = count_any(text, ABSOLUTE_ALGO_TERMS)
    saturated_meta_count = count_any(text, SATURATED_META_TERMS)
    insult_count = count_any(text, INSULT_TERMS)
    category_hook_count = count_any(first_two_lines, CATEGORY_HOOK_TERMS)
    broken_belief_count = count_any(first_two_lines, BROKEN_BELIEF_TERMS)

    if high_authority_count:
        routing_multiplier += 0.45
        score += 8
        findings.append("Multiplier: high-trust authority/source is present.")
    elif medium_authority_count:
        routing_multiplier += 0.05
        findings.append("Multiplier: medium authority is present; needs stronger proof/mechanism.")

    if controversy_count:
        routing_multiplier += min(0.35, controversy_count * 0.12)
        findings.append("Multiplier: controversy/identity language may increase routing and quote probability.")

    if market_count:
        routing_multiplier += min(0.25, market_count * 0.08)
        findings.append("Multiplier: market/status language is present.")

    if hype_count:
        trust_penalty += min(25, hype_count * 8)
        score -= min(18, hype_count * 6)
        improvements.append("Reduce too-easy AI/money claims or add proof; these can cap satisfaction despite strong routing.")

    if fragile_count:
        trust_penalty += min(25, fragile_count * 10)
        score -= min(15, fragile_count * 5)
        improvements.append("Fragile trust source detected; lead with mechanism/proof instead of broad promise.")

    if algo_claim_count and hard_proof_count == 0:
        trust_penalty += 30
        score -= 20
        improvements.append("Algorithm-change claim without hard proof detected; frame as observation or show data/screenshots.")

    if absolute_algo_count:
        trust_penalty += min(16, absolute_algo_count * 5)
        score -= min(12, absolute_algo_count * 4)
        improvements.append("Soften absolute algorithm rules; the public source supports predicted behavior surfaces, not exact public posting rules.")

    if saturated_meta_count >= 4:
        trust_penalty += 10
        score -= 6
        improvements.append("Saturated creator-growth checklist pattern detected; add proprietary proof or a sharper personal case study.")

    if insult_count:
        trust_penalty += 6
        score -= 4
        improvements.append("Remove audience-insult closer; it can raise negative feedback without adding useful controversy.")

    if category_hook_count and not broken_belief_count:
        trust_penalty += 10
        score -= 6
        improvements.append("Hook starts with a category/list label; lead with the broken belief or status gap instead.")

    if broken_belief_count:
        routing_multiplier += 0.1
        findings.append("Hook: broken-belief/status-gap language is present early.")

    if medium_authority_count and not high_authority_count and controversy_count == 0 and market_count == 0:
        trust_penalty += 15
        improvements.append("Medium-authority utility handoff detected; do not project high reach unless the source has proven demand.")

    if len(words) > 1800:
        score -= 8
        improvements.append("This is long. Move full prompts/details to a repo, appendix, or reply to reduce drop-off.")

    if high_authority_count or "right:" in lower or "dead" in lower:
        action_motives["repost"] = "strong: identity/status signal or debate hook gives readers a reason to show followers."
    elif has_any(text, SAVE_TERMS) and hard_proof_count:
        action_motives["repost"] = "medium: useful artifact may be worth sharing if proof/source is visible."
    elif has_any(text, SAVE_TERMS):
        action_motives["repost"] = "weak: saveable for self, but not enough social reason to endorse publicly."
    else:
        action_motives["repost"] = "weak: no clear identity, utility, or authority reason to share."

    if "?" in text or controversy_count:
        action_motives["comment"] = "medium: disagreement/correction path exists."
    else:
        action_motives["comment"] = "weak: no specific question or debate surface."

    if has_any(text, SAVE_TERMS) or len(words) >= 250:
        action_motives["bookmark"] = "strong: checklist/longform utility gives future-use reason."
    else:
        action_motives["bookmark"] = "weak: not enough reusable detail."

    if high_authority_count or "i built" in lower or "source" in lower or "article" in lower:
        action_motives["click_profile_follow"] = "medium: source/artifact handoff may create profile or article clicks."
    else:
        action_motives["click_profile_follow"] = "weak: author has not proven repeat edge in the post."

    if trust_penalty >= 30:
        action_motives["negative"] = "strong: trust/hype/unsupported-claim risk can cap distribution."
    elif trust_penalty > 0:
        action_motives["negative"] = "medium: some skepticism or relevance risk."
    else:
        action_motives["negative"] = "weak: no major mechanical negative-risk flags."

    adjusted_signal = clamp(round(score * routing_multiplier - trust_penalty))

    return {
        "score": clamp(score),
        "adjusted_signal": adjusted_signal,
        "routing_multiplier": round(routing_multiplier, 2),
        "trust_penalty": trust_penalty,
        "word_count": len(words),
        "line_count": len(lines),
        "findings": findings,
        "improvements": improvements,
        "action_motives": action_motives,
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
    print(f"Adjusted signal: {result['adjusted_signal']}/100")
    print(f"Routing multiplier: {result['routing_multiplier']}x")
    print(f"Trust penalty: {result['trust_penalty']}")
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
    print()
    print("Human action motives:")
    for action, reason in result["action_motives"].items():
        print(f"- {action}: {reason}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
