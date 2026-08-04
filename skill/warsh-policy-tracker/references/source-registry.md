# Source registry

Route research to the smallest relevant set. Verify current URLs and access terms when they may have changed.

| Need | Default platform | Access and use |
|---|---|---|
| Warsh speeches, testimony, FOMC decisions, minutes, projections | Federal Reserve | Required public primary source |
| Fed rules | Federal Reserve and Federal Register | Required for status, authority, and effective date |
| Balance sheet and reserves | Fed H.4.1 | Weekly official data |
| Bank assets and lending | Fed H.8; SLOOS; FFIEC; FDIC | Weekly to quarterly official data |
| Repo, SOFR, RRP, dealer positions | New York Fed Markets Data | Daily to weekly official data and APIs |
| Treasury issuance and debt policy | Treasury Quarterly Refunding and TBAC | Quarterly and event-driven primary source |
| Nominal and real yield curves | US Treasury daily CSV or XML | Calculate slopes and curve shifts directly |
| US macro time series | FRED, BLS, BEA | Preserve series IDs, units, frequency, and vintage |
| Corporate capex and borrowing | SEC EDGAR and company investor materials | Primary company evidence |
| Intraday multi-asset pricing | Bloomberg or equivalent when configured | Optional proprietary; otherwise avoid precise intraday attribution |
| Daily public pricing | Official exchanges or configured public vendor | Cross-check nonofficial vendors where material |
| Rate expectations | SOFR futures and CME data when accessible | Note delays and licensing constraints |
| Private credit | PitchBook, LCD, KBRA DLD, Dealogic | Optional proprietary; use BDC and rating proxies otherwise |
| PE and VC | PitchBook or Preqin | Optional proprietary; public disclosures are incomplete |
| China monetary policy and credit | PBOC | Required public primary source |
| RMB and capital flows | SAFE and CFETS | Official FX, settlement, reserves, and cross-border evidence |
| China macro | National Bureau of Statistics; Customs | Official activity, price, trade, and investment data |
| China fiscal policy | Ministry of Finance and State Council | Announcements plus implementation data |
| China industrial policy | NDRC, MIIT, MOFCOM, State Council | Trace specific instruments, not slogans |
| China securities markets | SSE, SZSE, HKEX; Wind when configured | Official public sources; Wind is optional proprietary |
| Interpretation | Reuters, Bloomberg, FT, WSJ, institutional research | Use after facts and data; preserve competing mechanisms |
| Leads | Selected newsletters, podcasts, interviews, social sources | Exploratory only; verify elsewhere |

## Source record

Maintain these fields when a source enters durable research:

```yaml
name: Federal Reserve FOMC Calendar
category: primary-policy
access: public
frequency: event-driven
priority: required
method: web
covers:
  - decisions
  - minutes
  - projections
failure_rule: disclose-and-continue
```

Record title, author or institution, event date, publication date, retrieval date, URL, source type, access status, redistribution status, and linked event or theme.

The standard workflow does not ask users to upload notes and does not create a `Sources/` directory. If a user explicitly supplies private material, keep it outside the tracker workspace and record its local path only in that user's private registry when persistence is authorized. Never bundle or duplicate it automatically.
