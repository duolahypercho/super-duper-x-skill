# Calibration Notes

Use these notes when estimating impressions. They are local empirical calibration from ziwenxu's recent posts, not source-code facts.

## Observed Outcomes

| Pattern | Observed | Lesson |
| --- | ---: | --- |
| Gary Vee content engine source handoff | 1K views | Utility and decent structure did not route broadly enough. Authority/source demand was weaker than expected. |
| Codex nuked repo panic lesson | 8.4K views | Emotional loss plus clear AI-agent lesson outperformed its mechanical quality score. |
| Mark Cuban "Software is dead" thesis | 2M impressions | Famous authority + binary market claim + huge market number + identity split created massive routing and debate. |
| Anthropic Claude prompting workshop | 1.5M views | High-trust official authority + free compressed source + hidden skill gap + artifact handoff is a top pattern. |
| Roy Lee/Cluely $15M AI app post | 12K views | Funding + AI promise underperformed because trust/controversy/hype risk reduced broad positive satisfaction. |
| "X algo observations" checklist | 13.6K views | Saveable structure was not enough. Meta-algorithm claims without hard proof routed into skepticism and saturated creator-growth advice. |

## Multipliers

### Authority Quality

High-trust authority multiplier:

- Official team behind a tool people use: Anthropic applied AI, OpenAI docs/team, Airbnb senior engineers with production proof.
- Famous business authority attached to a market thesis: Mark Cuban, Eric Schmidt.

Medium authority:

- Viral founder, funded startup, VC-backed founder, niche builder.
- Needs stronger mechanism and proof because the name alone does not route broadly.

Low/fragile authority:

- Controversial founder, unclear source, unknown tool, or a story people may classify as hype.
- Lead with pain/mechanism instead of authority.

### Controversy Routing

Controversy can increase impressions when it is easy to classify and invites argument:

- "Software is dead."
- "The next decade belongs to architects, not coders."
- "Most builders are guessing."

But controversy hurts when it feels fake, scammy, or ethically messy:

- "cheat on everything" adjacency
- unrealistic "million-dollar app only using AI" claims
- "experience does not matter anymore" claims

### Proof Trust

Before predicting high reach, ask:

- Is the authority instantly trusted by the target reader?
- Is the claim easy to verify?
- Does the post include a real artifact, source, screenshot, clip, or article?
- Does the promise sound useful instead of desperate?
- Would skeptics quote it in a way that helps or hurts?

### Meta-Algorithm Advice Penalty

Posts about "the new X algo" need a higher proof bar than normal advice.

Penalize when the post says:

- "X algos"
- "new X algorithms"
- "what's dead / what wins"
- "mass-printing impressions"
- "outperform every time"
- "every post needs..."

unless it includes hard proof:

- screenshots
- a dataset/spreadsheet
- public source-code references
- before/after examples
- tracked account table
- a specific case study with numbers

The open-source repo supports strategy through predicted action surfaces, not exact posting laws. A claim like "text + image combos outperform either alone every time" is a content observation, not an algorithm fact.

## Estimation Rules

Do not estimate only from quality. Estimate from:

```text
reach potential = routing clarity
  * authority quality
  * controversy/share probability
  * early satisfaction likelihood
  * trust penalty
  * account calibration
```

Use broader ranges when:

- the post depends on first-hour engagement
- the source is controversial
- the claim includes money, funding, or "dead" framing
- the media quality is unknown

## Pattern-Specific Defaults

High-trust official source handoff:

- Base: 300K-1.8M
- Ceiling: 2M+
- Requires: recognized authority, low effort cost, hidden skill gap, artifact handoff.

Binary market thesis with famous authority:

- Base: 100K-1M
- Ceiling: 2M+
- Requires: famous authority, simple battle line, identity split, market number or concrete stack.

Emotional AI-agent failure lesson:

- Base: 3K-30K
- Ceiling: 100K+
- Requires: believable failure, proof/screenshot, concrete operating rule.

Utility source handoff with mid authority:

- Base: 1K-25K
- Ceiling: 100K+
- Requires: source demand, useful artifact, strong reader pain.

Funding/viral-founder AI promise:

- Base: 5K-50K
- Ceiling: 500K+ only if the hook is about a credible mechanism, not just "you can build a million-dollar app with AI."
- Penalize hard for: too-easy money claims, weak proof, controversial founder trust risk, vague "watch today" CTA.

Creator-growth/meta-algo checklist:

- Base: 5K-40K
- Ceiling: 100K+ only with screenshots, data table, or a novel personal case study.
- Penalize hard for: "new algo" framing, absolute posting rules, generic dead/wins lists, and audience-insult closers.
- Prefer framing as: "I tracked 100 creators. Here are 7 patterns I would test next week." not "X ALGOS: what is dead."

## Revision Rule

When a post underperforms, do not only add mechanism. Identify which multiplier failed:

- weak routing
- weak authority
- high trust penalty
- low positive-satisfaction path
- no artifact ownership
- poor source demand
- controversy that produced skepticism but not sharing
