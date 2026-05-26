# Content Playbook

Use this playbook after reading `algorithm-signals.md`.

## Audit Score

Rate 0-100 with this rubric:

- 20 routing clarity: target reader, topic, pain, and category are obvious.
- 20 dwell: hook, tension, structure, and payoff make the right reader keep reading.
- 15 save/share value: there is a checklist, system, source, prompt, diagram, or reusable insight.
- 15 reply/repost value: the post gives readers a reason to agree, object, add examples, or share identity.
- 10 click/profile/follow value: the author appears worth following and the next action is clear.
- 10 media fit: image/video/article format creates actual behavior, not decoration.
- 10 negative-risk control: low bait, low vagueness, low trust risk, low annoyance, low "not interested" risk.

## Impression Estimate

Do not map score directly to views. Use score for content quality, then adjust with `calibration-notes.md`.

Estimate these separately:

- **Quality score:** how useful/trustworthy/satisfying the post is.
- **Routing score:** how quickly X can infer who should see it.
- **Multiplier:** authority, controversy, market number, identity split, proof, artifact handoff.
- **Penalty:** hype, weak proof, unethical adjacency, too-easy money, unclear source, overclaiming.

Common miss:

- A 60/100 post with Anthropic as the source can do 1M+.
- A 60/100 post with a controversial funded founder can do 12K if the claim feels like hype.
- A 70/100 utility post can do 1K if the source does not create urgency.
- A saveable "X algo" checklist can do only 10K-20K if it sounds like generic creator-growth advice without screenshots or source-backed proof.

## Enhancement Function Map

Use these editing functions as a repeatable workflow.

### route(content)

Goal: make the system and readers understand who the post is for.

Edits:

- Put the audience or problem in the first 1-2 lines.
- Use concrete labels: job seekers, AI builders, founders, creators, engineers, students, laid-off workers.
- Avoid generic "everyone should know this."

Algorithm link:

- Better routing supports positive predicted actions from the right audience and reduces `not_interested_score`.

### increase_dwell(content)

Goal: make the right reader pause and continue.

Edits:

- Start with pain, status gap, money, speed, or missed leverage.
- State the reframe by line 5-10.
- Use a visible loop: old behavior -> failure -> new system -> payoff.
- Cut long setup before the main promise.

Algorithm link:

- `dwell_score`, `dwell_time`, `click_dwell_time`, and `not_dwelled_score` are scoring surfaces.

### increase_save_share(content)

Goal: make the post worth returning to.

Edits:

- Add a checklist, rubric, table, prompt, folder structure, step sequence, or source map.
- Compress long prompt dumps into one clear asset and link/handoff the rest.
- Make "bookmark this" justified by reusable utility.

Algorithm link:

- `share_score`, `share_via_dm_score`, `share_via_copy_link_score`, repost, quote, and favorite are scoring surfaces.

### increase_reply(content)

Goal: invite useful conversation without engagement bait.

Edits:

- Include one debatable but defensible thesis.
- Ask for a specific variant, example, or constraint only when it helps.
- Avoid vague "thoughts?"

Algorithm link:

- `reply_score` is a scoring surface, but negative feedback can offset low-quality bait.

### increase_profile_follow(content)

Goal: make the author look like a source of repeat value.

Edits:

- Show a proprietary artifact: repo, skill, checklist, benchmark, teardown, prompt pack.
- Use source-backed caveats to build trust.
- End with a concrete next action.

Algorithm link:

- `profile_click_score` and `follow_author_score` are scoring surfaces.

### use_media(content)

Goal: choose media for behavior, not decoration.

Edits:

- Use images for diagrams, scorecards, before/after structures, screenshots, and checklists.
- Use video for proof: screen recording, code walkthrough, fast demo, visible result.
- Avoid stock-like visuals that do not create photo expand or quality views.

Algorithm link:

- `photo_expand_score`, `vqv_score`, and `quoted_vqv_score` are scoring surfaces. Video duration eligibility appears in scoring/reranking code.

### reduce_negative_feedback(content)

Goal: avoid triggering not interested, mute, block, report, or fast skip.

Edits:

- Remove fake certainty, invented numbers, and bait.
- Separate source-backed facts from inference.
- Avoid moralizing, spammy CTAs, or overlong prompt walls.
- Make the benefit clear before asking for effort.

Algorithm link:

- Negative surfaces include `not_interested_score`, `block_author_score`, `mute_author_score`, `report_score`, and `not_dwelled_score`.

### estimate_multipliers(content)

Goal: prevent false confidence when predicting impressions.

Edits:

- Classify authority as high-trust, medium, or fragile.
- Mark controversy as helpful debate or harmful skepticism.
- Penalize "only using AI," "million-dollar app," "experience does not matter," and similar claims unless the proof is very strong.
- Reward official-source handoffs, famous-authority market theses, big market numbers, and identity splits.
- Penalize "new X algo" claims unless the post includes hard proof such as screenshots, a tracked account table, or actual source references.

Algorithm link:

- These are not direct code functions. They are practical proxies for routing, quote/repost probability, dwell, and negative feedback risk.

### ground_algorithm_claims(content)

Goal: keep X-algorithm posts credible.

Edits:

- Replace "X ALGOS" with "X growth notes" unless citing source or data.
- Replace absolute rules with tested observations.
- Tie advice back to behavior surfaces: dwell, replies, reposts, profile clicks, photo expand, video quality views, and low negative feedback.
- Add proof before claiming a format is dead.

Algorithm link:

- The public source shows predicted action scores and negative feedback surfaces. It does not prove exact public advice like "2 posts/day max" or "text + image always wins."

## Recommended Output

For critique:

```text
Score: NN/100
Virality: low/medium/high with reasoning

Likely engagement:
- Saves:
- Replies:
- Reposts:
- Click/profile:
- Negative risk:

Source-backed issues:
1. ...

Rewrite:
...

Why better:
...
```

For rewriting:

- Preserve the user's thesis.
- Cut docs-like sections into a source handoff when needed.
- Put the strongest artifact before the detailed implementation.
- End with one first action.
