# Data, privacy, and limitations

## Default data boundary

Use freely accessible official sources as the backbone. Bloomberg, Wind, PitchBook, Preqin, LCD, Dealogic, and similar services are optional enhancements and must never be assumed.

Free official sources support reliable daily and weekly yield-curve, liquidity, lending, macro, and policy analysis. They do not provide comprehensive real-time multi-asset attribution or complete private-market coverage.

## Data calculations

Prefer reproducible calculations:

- Treasury nominal and real curves: calculate slopes, level shifts, and steepening from official daily maturities.
- FRED, BLS, and BEA: preserve series ID, units, seasonal adjustment, frequency, publication date, and vintage.
- New York Fed: preserve reference-rate or operation name and observation date.
- China: preserve the original PBOC, SAFE, NBS, CFETS, exchange, or ministry release and distinguish publication from observation date.

Record observation date, publication date, retrieval date, preliminary or revised status, and source. If revisions change the conclusion, add a visible analytical revision.

## Known limits

- **Intraday attribution:** Dependable minute-level multi-asset data usually require a licensed provider.
- **Private markets:** Public BDC filings, SEC disclosures, rating research, pension records, and manager commentary are partial proxies. Transaction pricing, covenants, valuations, and fundraising often require subscriptions.
- **China:** Policy and macro data are accessible, but historical market, flow, and private-capital series are fragmented without Wind or an equivalent source.
- **Causation:** Timing and mechanism can support attribution; coincidence alone cannot prove it.

State unavailable evidence plainly. Do not manufacture a quantitative proxy when its relationship to the desired measure is weak.

## Privacy and licensing

- Process research locally by default.
- Never commit credentials, local configuration, private notes, accumulated tracker state, proprietary reports, or cached licensed datasets.
- Read API keys from environment variables.
- Do not upload local material unless the user explicitly requests and authorizes the destination.
- Use proprietary documents in private runs only when access is authorized. Do not redistribute or bundle them in a public repository.
- Respect source terms, quotation limits, and data licenses. Cache public data only where permitted.
- Sanitize examples: remove private paths, account details, proprietary excerpts, and identifying metadata.

Describe outputs as research aids, not investment advice.
