# Algorithm Signals

Use this as the source-backed map from local X algorithm code to content strategy. Verify files when precision matters.

## Public Source Files

Source checkout: `C:\Code\x\_sources\x-algorithm-source`

Primary files:

- `home-mixer/scorers/phoenix_scorer.rs`
- `home-mixer/scorers/ranking_scorer.rs`
- `home-mixer/scorers/vm_ranker.rs`
- `home-mixer/models/candidate.rs`
- `home-mixer/candidate_hydrators/tweet_type_metrics_hydrator.rs`
- `home-mixer/scorers/weighted_scorer.rs`

## RankingScorer

`RankingScorer` is the main source-backed content lesson.

Important functions:

- `ScoringWeights::from_params`: reads action weights from runtime params.
- `RankingScorer::compute_weighted_score`: combines Phoenix predicted action scores with weights.
- `RankingScorer::offset_score`: offsets negative/positive combined scores.
- `RankingScorer::apply_author_diversity`: attenuates repeated posts from the same author.
- `RankingScorer::effective_oon_weight`: adjusts out-of-network candidates.
- `RankingScorer::score`: normalizes, applies author diversity, then applies out-of-network adjustment.

Content inference:

- Do not optimize for one format. Optimize for predicted viewer actions.
- Runtime weights are not public constants in this path, so do not invent exact point values.
- Strong content should increase likely positives and reduce likely negatives.

## Phoenix Scores

`PhoenixScorer` calls a prediction service and writes `phoenix_scores` onto candidates.

The weighted path includes these positive predicted actions:

- favorite
- reply
- retweet/repost
- photo expand
- click
- profile click
- video quality view
- share
- share via DM
- share via copy link
- dwell
- quote
- quoted click
- quoted video quality view
- continuous dwell time
- click dwell time
- follow author

The weighted path includes these negative predicted actions:

- not interested
- block author
- mute author
- report
- not dwelled

Content inference:

- A good post gives the right reader several natural positive actions: pause, save, reply, repost, click, expand the image, open the profile, or follow.
- A weak post may generate impressions but also trigger low dwell, not interested, mute, block, or report.

## Candidate Fields

`PostCandidate` includes fields that matter for content framing:

- `tweet_text`
- reply, repost, quote IDs
- `phoenix_scores`
- `weighted_score` and `score`
- `in_network`
- video duration fields
- author followers count and screen name
- public engagement counts
- language code
- `has_media`
- safety labels and visibility fields

Content inference:

- Clear language and target audience matter because the system has candidate metadata and predicted action scores, not just raw text.
- Source-handoff posts should make the quote/reply relationship obvious and valuable.

## Media And Video

`tweet_type_metrics_hydrator.rs` buckets candidates:

- `VIDEO`
- `VIDEO_LTE_10_SEC`
- `VIDEO_BT_10_60_SEC`
- `VIDEO_GT_60_SEC`
- follower-count buckets
- age buckets
- in-network and reply/repost/subscription flags

`RankingScorer` and `VMRanker` use video quality view fields with video duration eligibility checks.

Content inference:

- Video is not automatically good. Use video when it can earn video quality views.
- For technical posts, use short proof-driven screen recordings when the visual demonstrates the claim.
- Images are useful when they create photo expand and save/repost/share behavior. Prefer diagrams, scorecards, checklists, or annotated screenshots over decoration.

## VMRanker

`VMRanker` optionally builds a rank request from candidate metadata and Phoenix scores. The request includes:

- tweet ID and author ID
- in-network flag
- reply/repost flags
- author followers count
- video quality view eligibility
- Phoenix scores
- DPP params when configured

Content inference:

- Reranking can use both predicted behavior and candidate metadata.
- Do not assume the first weighted score is the whole story.
- Variety and candidate context can matter, so repeated same-format posting from one author may face diminishing benefit.

## Safe Claim Language

Use:

- "The local public source includes..."
- "The scorer combines predicted action scores..."
- "The practical inference is..."
- "This is source-backed as a scoring surface, not a guaranteed production weight."

Avoid:

- "X gives images a boost."
- "Replies are worth N points."
- "This will go viral."
- "The current X algorithm definitely does..."
