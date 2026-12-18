# Warsh Policy Tracker

Warsh Policy Tracker is a Codex skill for following Kevin Warsh's Federal Reserve agenda as an evolving policy system. It records material events, tests the mechanisms behind them, follows public and private-market evidence, and traces transmission into Chinese markets and policy.

The tracker is pull-based. It can be called after an hour, a week, or several months. Source-level coverage cursors prevent long gaps from disappearing into a compressed summary; a no-change run stays short and creates no research note.

## What it tracks

Each event moves through four analytical layers:

```text
Policy event
→ transmission mechanism
→ market and economic response
→ China transmission and response
```

The standing assessment is organized around six policy themes:

```mermaid
flowchart TD
    P["Political constraints and execution capacity"]
    G["Fed governance, data, and communication"]
    R["Rates and inflation"]
    B["Fed balance sheet and liquidity"]
    C["Bank regulation and credit creation"]
    A["AI, productivity, and disinflation"]
    M["US economy and markets"]
    CH["China markets and policy"]

    P --> G
    P --> R
    P --> B
    P --> C
    G --> R
    G --> B
    R --> M
    B --> M
    C --> M
    C --> A
    A --> R
    A --> M
    M --> CH
    R --> CH
    B --> CH
```

Rates set the price of money. The balance sheet shapes the quantity and location of liquidity. Regulation affects how private institutions turn that liquidity into credit. AI and productivity form the central supply-side claim behind possible disinflation. Governance shapes how policy is made and communicated. Political and institutional constraints determine what can actually be executed.

The six themes classify policy. The four layers trace causality.

## Invoke it

Natural-language requests are enough:

- `What is new with Warsh?`
- `Analyze this Warsh development.`
- `What is the current Warsh outlook?`
- `How does this affect China?`
- `Update the Warsh tracker silently.`
- `Configure the Warsh tracker.`
- `Show Warsh tracker settings.`

The default output is concise. `standard` and `deep` requests expand the presentation without lowering or raising the verification standard.

## Research record

The public skill and private research remain separate. The repository contains instructions, references, scripts, and sanitized examples. A configured local workspace contains the living assessment, durable event ledger, saved reports, and hidden tracker state.

```text
Warsh Tracker/
├── Current Assessment.md
├── Event Index.md
├── Events/
├── Saved Reports/
├── Reading the Fed.md   (optional)
└── .tracker/
```

No-change summaries, repeated outlook prose, exploratory searches, and temporary charts are not written to the research workspace by default.

`Current Assessment.md` is the single living view and is updated in place. `Events/` preserves dated evidence and analytical revisions. `Saved Reports/` is not an automatic run archive: it is reserved for user-requested snapshots of the current assessment and important specialized reports that should remain frozen. Saved reports use dated filenames and coexist with the living assessment.

`Reading the Fed.md` is an optional teaching page, turned on with `reading_page: true`. Each entry gives the situation, a prediction from the reader's own macro background, what happened, and the next number to watch.

The standard product does not ask users to upload their own notes and does not create a `Sources/` folder. It works from public primary sources and configured data providers. Private material may inform an authorized personal run, but remains outside the tracker workspace and outside the distributable project.

## Data access

The default stack uses public sources: the Federal Reserve, New York Fed, US Treasury, Federal Register, FRED, BLS, BEA, SEC, FDIC, PBOC, SAFE, NBS, CFETS, Chinese ministries, and official exchanges.

Official daily Treasury data can reconstruct nominal and real yield curves without Bloomberg. Public data can also support daily or weekly analysis of Fed liquidity, bank credit, macro conditions, and Chinese policy. Every calculation should preserve the series, units, frequency, observation date, publication date, retrieval date, and revision status.

Bloomberg, Wind, PitchBook, Preqin, LCD, Dealogic, and related services are optional. Their absence changes coverage, not the analytical framework.

### Limits that matter

- Reliable minute-level, multi-asset attribution usually requires licensed market data.
- Public private-market evidence is partial. BDC filings, SEC disclosures, ratings research, pension records, and manager commentary cannot reproduce transaction-level pricing, covenants, valuations, or fundraising datasets.
- Chinese policy and macro releases are public, but historical market, flow, and private-capital data remain fragmented without Wind or an equivalent service.
- A market move that follows an announcement is not automatically caused by it. Timing, mechanism, and competing events still need examination.

Reports label coverage as `direct`, `proxy`, or `unavailable`. Missing proprietary evidence is disclosed rather than replaced with confident commentary.

## Privacy and licensing

- Research stays local by default.
- Credentials belong in environment variables, never configuration or Git.
- Private notes, tracker state, local paths, proprietary reports, and licensed data are excluded from the repository.
- Proprietary material may inform an authorized private run but is not redistributed or bundled.
- Examples must be sanitized before publication.
- Outputs are research aids, not investment advice.

## Visual and writing discipline

The decision view leads with what changed, why it matters, and whether the base case moved. Paragraphs carry the analysis; tables provide orientation only when repeated fields benefit from comparison.

Causal graphs are selective. They appear when several dependent steps, branching outcomes, different horizons, or feedback loops are easier to understand visually. Non-obvious arrows still require prose. Data charts answer one question at a time and identify units, frequency, source, event date, and data vintage.

The writing begins where the thought begins. Mechanisms and exact evidence take priority over generic completeness. Subject-light prose avoids confusing the user's work with analysis performed by the agent. First-person appears only when the acting subject matters, such as an unavailable source, a calculation, or an inference.

AI assistance is part of the research process. The standard is traceable evidence and disclosed uncertainty, not concealed authorship.

## Install

Copy `skill/warsh-policy-tracker` into the local Codex skills directory, or install that subdirectory through a compatible skill installer. Then invoke `$warsh-policy-tracker` or use one of the natural-language requests above.

Initialize an optional local research workspace with:

```bash
python3 skill/warsh-policy-tracker/scripts/tracker_workspace.py init \
  --workspace "/path/to/Warsh Tracker" \
  --timezone "Asia/Shanghai"
```

Validate it with:

```bash
python3 skill/warsh-policy-tracker/scripts/tracker_workspace.py validate \
  --workspace "/path/to/Warsh Tracker"
```

Retrieve an official Treasury curve without a market-data terminal:

```bash
python3 skill/warsh-policy-tracker/scripts/fetch_treasury_curve.py \
  --year 2026 --latest
```

## Status

This repository begins as a local v0.1. It should be exercised against no-change, single-event, silent-update, missing-data, long-gap, China-transmission, revision, and deep-dive cases before a public release.
