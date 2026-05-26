---
name: x-algo-post-optimizer
description: Use when Codex needs to critique, score, rewrite, or improve X/Twitter posts, threads, longform articles, source-handoff posts, images, or video concepts using the local public xAI X algorithm source repo. Trigger for requests about virality, engagement, predicted satisfaction, X algorithm signals, bookmarks, dwell, replies, reposts, profile clicks, media choices, or article enhancement grounded in actual algorithm functions.
---

# X Algo Post Optimizer

Use this skill to turn public X algorithm code into practical content edits. Do not claim access to private production weights, live ranking models, or current X internals beyond the local source checkout.

## Source Contract

Default source checkout:

`C:\Code\x\_sources\x-algorithm-source`

Before making algorithm claims, verify the checkout exists and cite the relevant file/function names in the response. Prefer these files:

- `home-mixer/scorers/ranking_scorer.rs`
- `home-mixer/scorers/phoenix_scorer.rs`
- `home-mixer/scorers/vm_ranker.rs`
- `home-mixer/models/candidate.rs`
- `home-mixer/candidate_hydrators/tweet_type_metrics_hydrator.rs`
- `home-mixer/scorers/weighted_scorer.rs` when comparing the simpler weighted scorer path

Read `references/algorithm-signals.md` for the source-backed signal map.
Read `references/content-playbook.md` for the edit playbook.
Read `references/calibration-notes.md` before estimating impressions or comparing posts to prior outcomes.

## Workflow

1. Identify the content format: single post, thread, longform article, source handoff, infographic, video, or mixed media.
2. Name the target reader and desired behavior: save, reply, repost, click, profile click, follow, video quality view, photo expand, or long dwell.
3. Inspect the local source files if the request asks for source-backed detail or exact algorithm grounding.
4. Separate source-backed facts from content strategy inference.
5. Audit the content against:
   - routing clarity
   - authority quality
   - controversy routing
   - proof and trust risk
   - human engagement motives
   - predicted positive actions
   - predicted negative actions
   - media eligibility and usefulness
   - author diversity/repetition risk
   - out-of-network clarity
   - follow/profile conversion
6. Rewrite with the smallest changes that increase predicted satisfaction.
7. Return a concise rating and edits. For longer work, include:
   - `Score`
   - `Likely engagement`
   - `Why humans act`
   - `Algorithm-backed issues`
   - `Rewrite`
   - `Why this should perform better`

## Optional Script

Use `scripts/audit_post.py` for a first-pass mechanical audit:

```powershell
python C:\Code\x-algo-post-skill\x-algo-post-optimizer\scripts\audit_post.py --file path\to\post.txt
```

The script is heuristic. Use it to catch obvious gaps, then apply judgment and source-backed reasoning.

For impression estimates, never use the raw script score alone. Apply the calibration notes:

- High-trust authority source handoff can massively outperform a modest raw score.
- Big binary market theses can travel through agreement and disagreement.
- Funding/AI-builder posts can underperform when the promise feels hypey, ethically messy, or too easy.
- Utility posts can get good saves but weak reach if the authority/source is not strong enough.

Also require a human motive check. If you cannot explain why someone would repost, like, comment, bookmark, click, or follow, do not predict large reach.

## Guardrails

- Do not invent exact point values or claim a fixed boost for a format.
- Do not say "X boosts images/videos/articles" as a blanket rule. Tie media to predicted behaviors such as photo expand, video quality view, dwell, share, quote, click, or follow.
- Do not optimize for rage bait or misleading engagement. Negative feedback signals in the source include not interested, block, mute, report, and not dwelled.
- Do not overstate old source code as current production truth. Phrase as "the local public source includes..." and "the practical inference is..."
- Do not rewrite away the user's core claim unless the source-backed audit shows the claim creates routing, trust, or negative-feedback risk.

## Core Thesis

For X content, optimize for routing times satisfaction:

- Routing: the post makes it easy to infer who should see it.
- Satisfaction: those viewers are likely to perform valuable positive actions and unlikely to perform negative actions.
- Human motive: the viewer has a personal reason to take the action, such as identity signaling, saving future utility, arguing, helping followers, validating a belief, or following the author for more.

The public source supports this framing because ranking combines predicted action scores, negative feedback scores, normalization, author diversity, out-of-network adjustment, and optional value-model reranking.
