# factbase

A small tool that extracts facts from a set of AI/market research reports into
a common JSON schema, so a researcher or product team can query market
segments, industries, growth figures, adoption statistics, deployment types,
and key findings — with every fact traceable back to the report it came from.

## Sources

| source_id | Report |
|---|---|
| `stanford_ai_index_2025_ch4` | Stanford HAI, *AI Index Report 2025* — Chapter 4: Economy |
| `mckinsey_state_of_ai_2025` | McKinsey & Company, *The State of AI* (March 2025) |
| `mordor_cv_market` | Mordor Intelligence, *Computer Vision Market* |
| `grandview_cv_market` | Grand View Research, *Computer Vision Market* |

Full metadata (publisher, URL, publication date) for each is in [`sources.json`](sources.json).

## Files

- **`schema.json`** — JSON Schema for a single fact: `category`, `metric`,
  `value`/`unit`, `period`, `region`, `industry`, `segment_type`/`segment_name`,
  a self-contained `finding` sentence, `section` (source heading), `quote`
  (a verbatim passage supporting the fact, for verification), and `tags`.
  `source_id` links every fact back to `sources.json`.
- **`sources.json`** — registry of the four source reports.
- **`build_facts.py`** — contains the curated list of 112 facts extracted from
  the four reports, and a validator that checks every entry against
  `schema.json` before writing `facts.json`. Run this after adding or editing
  facts.
- **`facts.json`** — the generated dataset (output of `build_facts.py`).
- **`query.py`** — CLI to filter and search `facts.json`.

## Usage

Rebuild the dataset after editing `build_facts.py`:

```bash
python3 build_facts.py
```

Query it:

```bash
# Discover valid filter values
python3 query.py --list-categories
python3 query.py --list-sources

# Filter by category
python3 query.py --category market_size
python3 query.py --category deployment_type
python3 query.py --category industry_adoption

# Filter by industry / region / segment
python3 query.py --industry Manufacturing
python3 query.py --region "North America"
python3 query.py --segment-type deployment --segment-name Edge

# Combine filters, restrict to one source
python3 query.py --category growth_forecast --source mordor_cv_market

# Free-text keyword search across metric/finding/quote/section/region/industry/segment
python3 query.py --keyword "generative AI"

# Machine-readable output
python3 query.py --category investment --format json
```

No third-party dependencies — both scripts use only the Python standard library.

## Categories

`market_size`, `growth_forecast`, `market_segment_share`, `deployment_type`,
`regional_share`, `industry_adoption`, `investment`, `labor_market`,
`productivity`, `workforce_impact`, `robotics`, `key_finding`.

## Traceability

Every fact carries three layers a researcher can use to verify it without
re-reading the whole report:
- **`source_id`** — which report, resolved via `sources.json` to its title,
  publisher, and URL.
- **`section`** — the heading/subsection within that report the fact was
  drawn from, e.g. `"4.3 Investment > Corporate Investment"`.
- **`quote`** — a short passage extracted verbatim from the source that
  supports the fact, so the exact wording and numbers can be checked against
  the original text. It is `null` only for the rare fact derived purely from
  a chart with no accompanying prose.

`query.py`'s table output prints the quote and the section alongside each
result by default.

## Extending

To add more facts (e.g. from a fifth report):
1. Add the source's metadata to `sources.json`.
2. Add `fact(...)` entries to the `FACTS` list in `build_facts.py`, using the
   new `source_id`, and include a `quote` wherever the source text supports
   one.
3. Run `python3 build_facts.py` — it validates every field (required keys,
   category enum, unique/well-formed `id`, known `source_id`, numeric `value`,
   non-empty `quote` if present) and refuses to write `facts.json` if
   anything fails.

## Notes on source data

The two market-research pages (Mordor Intelligence, Grand View Research) were
provided as saved HTML snapshots and contain some forward-dated content (e.g.
"page last updated" and "recent developments" dated into 2026, matching the
snapshot's capture date). Figures are transcribed as stated in the source
documents without independent fact-checking.
