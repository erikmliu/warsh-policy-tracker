# Output and writing

## Reading depth

- **Concise:** Decision view, material changes, scenario impact, essential sources.
- **Standard:** Add causal explanation, relevant data, competing interpretations, and what to watch.
- **Deep:** Add history, methodology, broader datasets, and detailed source comparison.

Keep verification constant across depths. Change presentation, not research quality.

## Decision view

Use only the sections that carry information:

```markdown
# Event title

**Bottom line:** One sentence stating what changed and its significance.

| Status | Significance | Evidence | Attribution |
|---|---|---|---|
| Implemented | Material | Confirmed | Contributing |

## What changed
Facts and institutional status.

## Why it matters
Mechanism and affected policy theme.

## Market and China read
- **US:** Observed or expected effect
- **Private markets:** Evidence or data gap
- **China:** Main channel and response

## Base-case change
Prior view -> current view
```

Use the table only when its repeated fields improve orientation. Keep interpretation in prose. For multiple events, abbreviate the cards and follow with only the assessment changes.

## Event ledger schema

```yaml
date: 2026-07-29
event_date: 2026-07-29
publication_date: 2026-07-29
status: implemented
themes:
  - rates-and-inflation
significance: material
evidence: confirmed
attribution: contributing
coverage:
  public_markets: direct
  private_markets: proxy
  china: direct
revision_status: current
```

Follow with: Event, Why It Matters, Transmission, Evidence So Far, China, Assessment, What to Watch, and Sources. Omit empty or immaterial sections.

## Style protocol

Write from the most important point, not toward an appearance of completeness. Select what deserves emphasis; do not give every relevant idea equal space.

- Begin with the conclusion, tension, fact, or distinction that makes the note worth reading.
- Make every sentence add information, sharpen a distinction, supply evidence, change scale, qualify consequentially, or draw an implication.
- Prefer mechanisms, quantities, consequences, and exact examples to broad importance language.
- Let paragraph and sentence lengths follow the thought. Avoid mechanical symmetry.
- Do not manufacture balance. Include a counterargument only when it can change the conclusion.
- Stop when the argument arrives. Remove summaries that only repeat the opening.
- Use minimum structure. Prefer connected prose for one line of reasoning and bullets only for genuinely parallel items.
- Avoid ceremonial openings, automatic transitions, prestige abstractions, repetitive em dashes, decorative fragments, and headings for short responses.
- Keep stylistic confidence within evidentiary confidence.

Use subject-light prose. Avoid `I` when a sentence works without it. Use first-person only when the acting subject matters, such as `I could not access Wind`, `I calculated this spread`, or `I infer this connection`. Never attribute agent research, calculations, or judgments to the user. Do not imply human experience or hide AI assistance.

## Facts, calculations, and inference

Keep these distinctions visible in natural language:

- **Direct:** The source states the claim.
- **Calculated:** Derive the claim from named data and show the window or formula when material.
- **Inferred:** State the mechanism and meaningful confounders.

Place links directly after supported claims. Prefer original documents. Put data citations in chart captions. Mark paywalled sources. Never cite search results.

## Causal graphs

Use a graph only for at least three dependent steps, branching outcomes, different timing, or a feedback loop. Prefer four to six nodes and normally no more than one graph in a short update. Label direction, sign, timing, or uncertainty only when legible. Follow the graph with a short causal key for non-obvious arrows.

Remove the graph if it lengthens or complicates the explanation without faster orientation.

## Data charts

Use one question per chart and normally one to three series. Mark the event date; label units, frequency, source, and as-of date; distinguish missing values from zero; use a colorblind-safe, print-friendly palette; avoid dual axes unless necessary; and state the conclusion below the chart. Prohibit decorative gauges, crowded dashboards, and 3D graphics.

## Coverage note

Use `direct`, `proxy`, or `unavailable`. Show a compact coverage line only when limitations affect the conclusion or in a short footer. Do not bury a weak private-market evidence base beneath general disclaimers.
