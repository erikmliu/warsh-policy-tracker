---
name: warsh-policy-tracker
description: Track Kevin Warsh's Federal Reserve policy agenda, execution constraints, market effects, private-capital response, and transmission into Chinese markets and policy. Use when asked what is new with Warsh, to analyze a Warsh or Fed development, update a standing Warsh assessment, trace an event into China, test the AI-disinflation or deregulation thesis, configure the tracker, perform a silent update, or maintain a persistent Warsh event ledger.
---

# Warsh Policy Tracker

Maintain a cumulative, evidence-led record rather than starting from zero on each request. Separate policy intent, institutional action, market attribution, and later economic evidence.

## Route the request

- **Update:** Find qualifying developments since the stored source cursors. Read [research-workflow.md](references/research-workflow.md) and [source-registry.md](references/source-registry.md).
- **Analyze one event:** Verify the supplied development, apply the four-layer model, and update durable state only when authorized or already configured.
- **Current outlook:** Read the living assessment and explain the base, alternative, and failure cases. Revalidate time-sensitive claims when current accuracy matters.
- **China analysis:** Trace the specified shock through the five China channels in [analytical-framework.md](references/analytical-framework.md).
- **Configure or show settings:** Follow [storage-and-configuration.md](references/storage-and-configuration.md). Treat run-specific instructions as temporary unless the user asks to save them.
- **Silent update:** Research normally, save only durable changes, and return one concise status line.

## Run an update

1. Load configuration and tracker state. If no configuration exists, use public-data defaults and ask for a workspace location only before the first persistent write.
2. Read per-source cursors, scheduled follow-ups, and the current assessment.
3. Set the coverage window independently for each source. Never infer complete coverage from one global timestamp.
4. Search required primary sources first, then relevant data and interpretation sources. Browse whenever current information is required.
5. Build a candidate index before analyzing a long gap. Segment large uncovered periods, deduplicate repeated coverage, and advance a cursor only after its interval is complete.
6. Keep only qualifying events: implemented policy; formal proposals, appointments, rules, or programs; material changes in Warsh's expected path; meaningful support or resistance; consequential market or private-sector response; or China evidence that tests an earlier claim.
7. Apply the event model and confidence labels in [analytical-framework.md](references/analytical-framework.md).
8. Update the event ledger and living assessment only when evidence warrants it. Do not create a note for a no-change run.
9. If `reading_page` is true, add a teaching entry for each major event to `Reading the Fed.md`, following the reading-page format in [output-and-writing.md](references/output-and-writing.md). Update the ledger first, then teach from it.
10. Record successful coverage, unavailable sources, data vintages, and unresolved follow-ups.
11. Present the result at the configured depth using [output-and-writing.md](references/output-and-writing.md).

## Preserve research integrity

- Distinguish what Warsh said, what an authorized institution did, what markets priced, and what later data support.
- Label evidence quality as `confirmed`, `credible`, or `unverified`; attribution as `direct`, `contributing`, or `speculative`; significance as `structural`, `material`, `incremental`, or `noise`.
- Treat correlation as attribution only when timing, mechanism, and competing explanations support it.
- Preserve disagreement among policy language, market pricing, and institutional behavior.
- Do not silently rewrite prior analysis. Add a dated revision and mark the earlier conclusion `confirmed`, `weakened`, `contradicted`, or `superseded`.
- Distinguish direct, proxy, and unavailable data coverage. Never substitute confident prose for missing proprietary evidence.
- Keep proprietary documents and user research local. Follow [data-privacy-and-limitations.md](references/data-privacy-and-limitations.md).

## Control persistence

Write durable events, assessment changes, follow-ups, source metadata, and coverage state. Keep no-change summaries, repeated outlook prose, exploratory searches, and temporary charts out of the research workspace. Update the living assessment in place.

Treat `Current Assessment.md` as the single living view. Do not create a new assessment file on each run. Preserve history through dated event notes and visible revisions.

Write to `Saved Reports/` only when the user explicitly asks to preserve a dated version of the current assessment or requests an important specialized report worth keeping. Saved reports are frozen artifacts and coexist with the living assessment; ordinary updates never create them automatically. Use `YYYY-MM-DD-short-report-slug.md` filenames.

Do not ask users to upload personal notes as part of the standard workflow and do not create a `Sources/` directory in the tracker workspace. Public primary sources and configured data providers are the default evidence base. If a user explicitly supplies private material, keep it outside the tracker workspace and index its location privately only when persistence is authorized.

Use `scripts/tracker_workspace.py` to initialize or validate a workspace when deterministic setup is useful. Do not overwrite existing user files.

## Control presentation

Lead with the conclusion. Keep facts, calculations, and inference distinguishable. Use a small orientation table only when repeated fields benefit from comparison; keep the analysis in prose.

Use a causal graph only when it reduces total cognitive effort: normally three or more dependent steps, branching outcomes, materially different timing, or a feedback loop. Explain every non-obvious arrow in prose. Prefer four to six nodes and remove the graph if two sentences work better.

Use charts selectively, with one analytical question per chart, visible event dates, units, frequency, source, and as-of date. State the chart's conclusion directly below it.
