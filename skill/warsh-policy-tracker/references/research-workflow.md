# Research workflow

## Establish the event

Open the original policy document before commentary. Extract the exact change, status, effective date, responsible institution, legal authority, vote or dissent, and difference from the previous position.

Reject repeated rhetoric, generic hawk/dove labeling, unattributed market moves, speculative China narratives without a channel, and articles that add no facts or interpretation. Retain a small statement when it materially changes execution probability.

## Measure public-market pricing

Choose an event window appropriate to the evidence: intraday when reliable data exist, otherwise prior close to current close, one week, or a mechanism-specific horizon. Inspect only relevant instruments.

Potential measures include Treasury tenors and curve slopes, nominal versus real yields, breakevens, SOFR expectations, dollar and USD/CNH, bank and AI equities, IG and HY spreads, volatility, gold, oil, repo conditions, reserves, ON RRP, dealer positioning, auction performance, and the Treasury General Account.

Ask what changed: expected policy rates, inflation risk, term premium, liquidity scarcity, profitability, credit risk, or growth. Record confounding releases and market events.

## Test institutional and private response

For banks, inspect H.8, SLOOS, call reports, FDIC data, capital ratios, deposit funding, credit quality, and earnings commentary. Test whether capacity became actual lending.

For companies, inspect SEC filings and earnings materials for capex, AI and data-center spending, debt issuance, refinancing, interest expense, hiring, and restructuring.

For private markets, use licensed PitchBook, Preqin, LCD, Dealogic, KBRA DLD, or equivalent data when configured. Otherwise use BDC filings, SEC disclosures, ratings research, pension disclosures, and manager reports as proxies. Label coverage rather than concealing the gap.

## Test the economic mechanism

Keep the Warsh AI thesis as a sequence, not one assertion:

`AI spending -> productive capacity -> measured productivity -> unit labor costs -> prices and margins`

Inspect BEA fixed investment, BLS productivity and unit labor costs, inflation components, wages, employment, semiconductor and data-center investment, electricity and construction constraints, and adoption beyond the largest firms.

## Trace China

Start with the external shock: US yields, dollar, liquidity, risk appetite, commodities, trade, and technology investment. Then inspect the renminbi, fixing behavior, Chinese bond yields, A-share and Hong Kong sectors, credit, flows, and policy operations. Compare timing with domestic data and policy events before attributing causation.

## Synthesize sources

Use four source levels:

1. Primary institutional evidence
2. Observed market and economic data
3. High-quality interpretation
4. Narrative and exploratory signals

Lower levels may identify a question but should not establish a fact that a higher level can verify. Preserve disagreement instead of averaging it away.

## Adapt to invocation timing

- **Short gap:** Run a lightweight delta check. Return a concise no-change result when warranted.
- **Normal gap:** Search forward from each source cursor and revisit due follow-ups.
- **Long gap:** Segment the interval, build a candidate index, deduplicate, then analyze. Do not advance incomplete cursors or claim to be current.

Record `last_checked` separately from `coverage_end`. If coverage is partial, state the last complete date and resume there on the next run.
