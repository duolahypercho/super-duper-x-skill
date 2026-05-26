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
- **Human action motive:** why someone would repost, like, comment, bookmark, click, profile-click, follow, or give negative feedback.

Do not predict high reach unless at least two high-value actions have strong human reasons.

Common miss:

- A 60/100 post with Anthropic as the source can do 1M+.
- A 60/100 post with a controversial funded founder can do 12K if the claim feels like hype.
- A 70/100 utility post can do 1K if the source does not create urgency.
- A saveable "X algo" checklist can do only 10K-20K if it sounds like generic creator-growth advice without screenshots or source-backed proof.

## Human Engagement Motives

Use this before estimating impressions. The open-source ranking surfaces are predictions of human behavior. The practical question is: what would make a real person do the thing?

| Action | Human motive | Strong reasons | Weak reasons |
| --- | --- | --- | --- |
| Like/favorite | Agreement, approval, identity, low-friction appreciation | "This says what I believe"; useful insight; clean punchline; credible source | Generic tip; vague inspiration; obvious claim |
| Repost | Identity signaling, helping followers, borrowing authority, public endorsement | High-status source; sharp thesis; useful checklist; "my audience needs this"; debate worth joining | Mild utility; source nobody knows; claim too embarrassing to endorse |
| Quote | Argument, status commentary, adding context, dunking, proof reaction | Binary claim; famous authority; controversial market thesis; strong screenshot | Generic list; no fresh angle; claim feels fake |
| Reply/comment | Personal stake, disagreement, examples, questions, correction | Clear debatable claim; asks for a specific input; obvious missing edge case | "Thoughts?"; too broad; no room to add |
| Bookmark | Future utility, implementation, source saving, checklist/reference | Step-by-step process; prompt; repo; video/course; numbers to revisit | Interesting but not reusable; too vague |
| Click/article open | Need full workflow, source verification, curiosity gap | Article promises missing steps; source/video is credible; post creates enough demand first | "Read below" without reason; homework-like source |
| Profile click/follow | Author seems like repeat source of edge | Proprietary artifact, repeated proof, source curation, strong taste | One-off borrowed source; generic guru voice |
| Negative feedback | Annoyance, distrust, spam, moral rejection, low relevance | Fake certainty, scammy money, unsupported algo claims, engagement bait, audience insult | Slight disagreement with useful post |

### Action Strength

Classify each action:

- **Strong:** many target readers have an obvious reason to do it.
- **Medium:** some target readers may do it, but the motive depends on proof/media/timing.
- **Weak:** the post asks for the action but does not create a real reason.

High reach usually needs one of these bundles:

- strong repost + strong quote/reply
- strong bookmark + strong profile/click
- strong authority + strong save
- strong controversy + low enough negative feedback

Weak reach usually happens when:

- only bookmarks are strong but repost identity is weak
- the post is useful but embarrassing to share
- the claim is interesting but not credible enough to endorse
- the audience has seen the format too many times
- the post creates comments from skeptics but not enough positive satisfaction

## Hook Diagnostics

A strong hook does more than name the topic. It creates a reason to keep reading and a reason to share.

Weak hook shapes:

- Category label: "X ALGOS:"
- Generic list promise: "what's dead and what wins"
- Tool/topic headline: "AI clipping guide"
- Unsupported authority gesture: "I analyzed 100+ creators" without showing the analysis

Stronger hook shapes:

- Broken belief: "Posting more is not the growth lever anymore."
- Status gap: "The creators winning right now are not posting more. They are posting proof."
- Pain-first: "The advice that worked 6 months ago is killing new creators now."
- Mechanism-first: "Proof posts are beating advice posts because they give people a reason to repost."
- Source-first only when the source is instantly trusted: "Anthropic's applied AI team just showed..."

Hook rule:

- Do not hook with the category when you can hook with the broken belief.
- Do not promise "algorithm" unless you have proof.
- Make the first 2 lines create a human action motive: agreement, disagreement, curiosity, fear of missing the shift, or desire to save the mechanism.

Examples:

Weak:

```text
X ALGOS: I analyzed 100+ creators this week. what's dead and what wins:
```

Better:

```text
Posting more is not the growth lever anymore.

I tracked 100+ X creators this week.
The accounts growing fastest were not posting more.
They were posting proof.
```

Best when proof exists:

```text
I tracked 100+ X creators this week.

The biggest surprise:
the "post 5x/day" accounts were losing reach,
while proof posts with screenshots kept breaking out.

Here is the pattern table.
```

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

### improve_hook(content)

Goal: turn a topic label into a shareable belief conflict.

Edits:

- Identify the old belief the reader has.
- State the new belief in one sharp sentence.
- Add proof/context in the next 1-2 lines.
- Make the hook imply one clear human action: agree, argue, save, click, or repost.

Bad:

```text
X ALGOS: what's dead and what wins
```

Good:

```text
The advice that worked 6 months ago is killing your reach now.
```

Better:

```text
Posting more is not the growth lever anymore.

Proof is.
```

Algorithm link:

- Better hooks improve early dwell and reduce `not_dwelled_score`; shareable belief conflicts can support reply, repost, and quote behavior.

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

Human motive:

- Bookmark happens when the reader expects future use.
- Repost happens when the reader wants followers to associate them with the idea.
- Share via DM happens when the reader knows a specific person who needs it.

### increase_reply(content)

Goal: invite useful conversation without engagement bait.

Edits:

- Include one debatable but defensible thesis.
- Ask for a specific variant, example, or constraint only when it helps.
- Avoid vague "thoughts?"

Algorithm link:

- `reply_score` is a scoring surface, but negative feedback can offset low-quality bait.

Human motive:

- Strong replies come from correction, personal example, disagreement, or a specific question.
- Vague engagement bait can get ignored or create negative feedback.

### increase_profile_follow(content)

Goal: make the author look like a source of repeat value.

Edits:

- Show a proprietary artifact: repo, skill, checklist, benchmark, teardown, prompt pack.
- Use source-backed caveats to build trust.
- End with a concrete next action.

Algorithm link:

- `profile_click_score` and `follow_author_score` are scoring surfaces.

Human motive:

- People follow when the post proves the author can repeatedly find or build useful edge, not just repeat a template.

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

Human motive:

- People hit negative signals when the post wastes attention, feels fake, attacks them, or routes into the wrong audience.

### predict_human_actions(content)

Goal: make impression estimates explain the behavior they rely on.

Process:

1. List the target reader.
2. Rate like, repost, quote, reply, bookmark, click/profile/follow, and negative feedback as strong/medium/weak.
3. Give one plain-English reason for each rating.
4. If repost and quote are weak, cap broad-reach estimates unless authority is extremely high.
5. If bookmark is strong but repost is weak, expect useful-but-capped reach.
6. If negative feedback is strong, do not treat controversy as automatically good.

Algorithm link:

- This maps human motives to the public scoring surfaces in `RankingScorer::compute_weighted_score`: favorite, reply, retweet, quote, click, profile click, share, dwell, follow author, and negative actions.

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
- Likes:
- Reposts:
- Quotes:
- Replies:
- Bookmarks:
- Click/profile/follow:
- Negative risk:

Why humans act:
- Like:
- Repost:
- Comment:
- Bookmark:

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
