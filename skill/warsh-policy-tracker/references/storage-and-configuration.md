# Storage and configuration

## Configuration

Treat configuration as optional. Look first at the path in `WARSH_TRACKER_CONFIG`, then for `.warsh-tracker.yaml` in the active workspace. Without a file, use public sources, the system timezone, concise output, full China coverage, public proxies for private markets, and selective charts and graphs.

Suggested configuration:

```yaml
workspace: /path/to/local/warsh-research
timezone: Asia/Shanghai

data_access:
  fred: true
  bloomberg: false
  wind: false
  pitchbook: false

output:
  default_depth: concise
  charts: selective
  causal_graphs: selective
  reading_page: false
  reader_background: ""

coverage:
  china: full
  private_markets: public-proxy
```

Never store API keys in configuration. Read them from provider-specific environment variables.

When asked to configure or show settings, present a compact conversational panel. Save only changes the user asks to persist. Apply `for this run only` instructions temporarily.

## Workspace

Use this restrained layout:

```text
Warsh Tracker/
├── Current Assessment.md
├── Event Index.md
├── Reading the Fed.md   (only when reading_page is true)
├── Events/
├── Saved Reports/
└── .tracker/
    ├── state.yaml
    ├── follow-ups.yaml
    ├── candidates.yaml
    └── sources.yaml
```

Use stable event filenames: `YYYY-MM-DD-short-event-slug.md`.

Write new qualifying events, dated revisions, living-assessment changes, follow-ups, source metadata, and coverage state. Do not save no-change summaries, repeated explanations, exploratory searches, or temporary charts by default.

`Current Assessment.md` is the one living assessment and is updated in place. Historical changes belong in dated event notes and visible revision language, not parallel copies of the current assessment.

`Saved Reports/` is opt-in archival space. Save a report there only when the user explicitly asks to freeze a dated version of the current assessment or to retain an important specialized report. Use `YYYY-MM-DD-short-report-slug.md`. Never save routine update responses there automatically.

`Reading the Fed.md` is the teaching page. When `reading_page` is true, add one entry per major event in the format set by [output-and-writing.md](output-and-writing.md), newest first. The reader may highlight or comment on it, so never edit an existing entry except to add a dated line under its **What to watch**. Re-read the file right before writing.

## Coverage state

Track each source independently:

```yaml
last_checked: 2026-07-31T09:00:00+08:00
sources:
  fomc:
    covered_through: 2026-07-31
    last_item: statement-20260729
  fed_speeches:
    covered_through: 2026-07-30
  pbc:
    covered_through: 2026-07-31
  sloos:
    latest_release: 2026-Q2
```

`last_checked` records the run. Each cursor records actual source coverage. Never advance a cursor after an incomplete search.

## Follow-ups

Store the indicator, expected release, linked event, claim tested, and status. Revisit due follow-ups during updates even when no new Warsh statement occurs.

## Revisions

Preserve the original record and add a dated update. Correct factual errors visibly. Mark analysis `confirmed`, `weakened`, `contradicted`, or `superseded`, then update `Current Assessment.md` in place.

## Optional private material

Do not create a `Sources/` directory or ask users to upload personal notes as part of setup. The standard tracker works from public primary sources and configured data providers.

If a user explicitly supplies private material, leave it outside the tracker workspace. When persistence is authorized, index the existing local path and preserve its access, redistribution status, and linked themes; do not copy it into the workspace. Public repository files must never contain private absolute paths.
