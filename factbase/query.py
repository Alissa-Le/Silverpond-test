"""
Query facts.json by category, source, region, industry, segment, or keyword.

Examples:
    python3 query.py --list-categories
    python3 query.py --list-sources
    python3 query.py --category market_size
    python3 query.py --category deployment_type --source mordor_cv_market
    python3 query.py --industry Manufacturing
    python3 query.py --region "North America" --format json
    python3 query.py --keyword "generative AI"
"""

import argparse
import json
import textwrap
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
FACTS_PATH = BASE_DIR / "facts.json"
SOURCES_PATH = BASE_DIR / "sources.json"
SCHEMA_PATH = BASE_DIR / "schema.json"


def load_facts():
    with open(FACTS_PATH) as f:
        return json.load(f)


def load_sources():
    with open(SOURCES_PATH) as f:
        return json.load(f)


def load_categories():
    with open(SCHEMA_PATH) as f:
        schema = json.load(f)
    return schema["properties"]["category"]["enum"]


def matches(entry, args):
    def eq_ci(field, wanted):
        val = entry.get(field)
        return val is not None and val.lower() == wanted.lower()

    if args.category and entry.get("category") != args.category:
        return False
    if args.source and entry.get("source_id") != args.source:
        return False
    if args.region and not eq_ci("region", args.region):
        return False
    if args.industry and not eq_ci("industry", args.industry):
        return False
    if args.segment_type and not eq_ci("segment_type", args.segment_type):
        return False
    if args.segment_name and not eq_ci("segment_name", args.segment_name):
        return False
    if args.period and entry.get("period") != args.period:
        return False
    if args.tag and args.tag not in (entry.get("tags") or []):
        return False
    if args.keyword:
        haystack = " ".join(str(entry.get(f, "")) for f in
                             ("metric", "finding", "quote", "section", "segment_name", "industry", "region"))
        if args.keyword.lower() not in haystack.lower():
            return False
    return True


def format_table(results, sources):
    if not results:
        print("No facts matched.")
        return
    for entry in results:
        src = sources.get(entry["source_id"], {})
        header = f"[{entry['id']}] {entry['category']}"
        if entry.get("value") is not None:
            header += f"  ({entry['value']} {entry.get('unit') or ''})".rstrip()
        print(header)
        print(textwrap.fill(entry["finding"], width=100, initial_indent="  ", subsequent_indent="  "))
        meta_bits = []
        for label, key in (("region", "region"), ("industry", "industry"),
                            ("segment", "segment_name"), ("period", "period")):
            if entry.get(key):
                meta_bits.append(f"{label}={entry[key]}")
        if meta_bits:
            print("  " + ", ".join(meta_bits))
        if entry.get("quote"):
            print(textwrap.fill(f'quote: "{entry["quote"]}"', width=100,
                                 initial_indent="  ", subsequent_indent="  "))
        section = entry.get("section")
        print(f"  source: {src.get('title', entry['source_id'])}"
              f"{' — ' + section if section else ''} ({src.get('url', 'n/a')})")
        print()
    print(f"{len(results)} fact(s) matched.")


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--category", help="Filter by category (see --list-categories)")
    parser.add_argument("--source", help="Filter by source_id (see --list-sources)")
    parser.add_argument("--region", help="Filter by region (case-insensitive exact match)")
    parser.add_argument("--industry", help="Filter by industry (case-insensitive exact match)")
    parser.add_argument("--segment-type", dest="segment_type", help="Filter by segment_type, e.g. 'deployment', 'component'")
    parser.add_argument("--segment-name", dest="segment_name", help="Filter by segment_name, e.g. 'Edge', 'Hardware'")
    parser.add_argument("--period", help="Filter by exact period string, e.g. '2024' or '2025-2030'")
    parser.add_argument("--tag", help="Filter by tag, e.g. 'generative-ai'")
    parser.add_argument("--keyword", help="Case-insensitive substring search across metric/finding/quote/section/region/industry/segment")
    parser.add_argument("--format", choices=["table", "json"], default="table", help="Output format (default: table)")
    parser.add_argument("--list-categories", action="store_true", help="List valid category values and exit")
    parser.add_argument("--list-sources", action="store_true", help="List source_id values and exit")
    args = parser.parse_args()

    if args.list_categories:
        for c in load_categories():
            print(c)
        return

    sources = load_sources()
    if args.list_sources:
        for source_id, meta in sources.items():
            print(f"{source_id}: {meta['title']}")
        return

    facts = load_facts()
    results = [f for f in facts if matches(f, args)]

    if args.format == "json":
        print(json.dumps(results, indent=2))
    else:
        format_table(results, sources)


if __name__ == "__main__":
    main()
