#!/usr/bin/env python3
"""Fetch official US Treasury par-yield curves and emit tidy CSV.

Network mode reads the Treasury XML feed. --input supports deterministic tests
and previously downloaded feeds. Uses only the Python standard library.
"""

from __future__ import annotations

import argparse
import csv
import io
import sys
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path


ENDPOINT = "https://home.treasury.gov/resource-center/data-chart-center/interest-rates/pages/xml"
TENORS = {
    "BC_1MONTH": "1m",
    "BC_1_5MONTH": "1.5m",
    "BC_2MONTH": "2m",
    "BC_3MONTH": "3m",
    "BC_4MONTH": "4m",
    "BC_6MONTH": "6m",
    "BC_1YEAR": "1y",
    "BC_2YEAR": "2y",
    "BC_3YEAR": "3y",
    "BC_5YEAR": "5y",
    "BC_7YEAR": "7y",
    "BC_10YEAR": "10y",
    "BC_20YEAR": "20y",
    "BC_30YEAR": "30y",
}


def local_name(tag: str) -> str:
    return tag.rsplit("}", 1)[-1]


def parse_feed(payload: bytes) -> list[dict[str, str]]:
    root = ET.fromstring(payload)
    rows: list[dict[str, str]] = []
    for entry in (element for element in root.iter() if local_name(element.tag) == "entry"):
        values: dict[str, str] = {}
        for element in entry.iter():
            key = local_name(element.tag)
            if key == "NEW_DATE" and element.text:
                values["date"] = element.text[:10]
            elif key in TENORS and element.text:
                values[TENORS[key]] = element.text
        if "date" in values:
            rows.append(values)
    rows.sort(key=lambda row: row["date"])
    if not rows:
        raise ValueError("Treasury feed contained no curve observations")
    return rows


def fetch(year: int) -> bytes:
    query = urllib.parse.urlencode(
        {"data": "daily_treasury_yield_curve", "field_tdr_date_value": str(year)}
    )
    request = urllib.request.Request(
        f"{ENDPOINT}?{query}",
        headers={"User-Agent": "warsh-policy-tracker/0.1 (public research utility)"},
    )
    with urllib.request.urlopen(request, timeout=30) as response:
        return response.read()


def spread(row: dict[str, str], short: str, long: str) -> str:
    if short not in row or long not in row:
        return ""
    return f"{(float(row[long]) - float(row[short])) * 100:.1f}"


def render_csv(rows: list[dict[str, str]]) -> str:
    columns = ["date", *TENORS.values(), "2s10s_bp", "5s30s_bp"]
    output = io.StringIO()
    writer = csv.DictWriter(output, fieldnames=columns, lineterminator="\n")
    writer.writeheader()
    for source in rows:
        row = dict(source)
        row["2s10s_bp"] = spread(source, "2y", "10y")
        row["5s30s_bp"] = spread(source, "5y", "30y")
        writer.writerow(row)
    return output.getvalue()


def parser() -> argparse.ArgumentParser:
    result = argparse.ArgumentParser(description=__doc__)
    result.add_argument("--year", type=int, help="Treasury feed year")
    result.add_argument("--input", type=Path, help="read a saved XML feed instead")
    result.add_argument("--latest", action="store_true", help="emit only the latest observation")
    result.add_argument("--output", type=Path, help="write CSV to this path instead of stdout")
    return result


def main() -> int:
    args = parser().parse_args()
    if args.input and args.year:
        print("Use either --input or --year, not both.", file=sys.stderr)
        return 2
    if not args.input and not args.year:
        print("Provide --year or --input.", file=sys.stderr)
        return 2

    try:
        payload = args.input.read_bytes() if args.input else fetch(args.year)
        rows = parse_feed(payload)
    except (OSError, ValueError, ET.ParseError, urllib.error.URLError) as error:
        print(f"Treasury curve retrieval failed: {error}", file=sys.stderr)
        return 1

    if args.latest:
        rows = rows[-1:]
    content = render_csv(rows)
    if args.output:
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(content, encoding="utf-8")
    else:
        sys.stdout.write(content)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
