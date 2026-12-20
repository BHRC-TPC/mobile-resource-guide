#!/usr/bin/env python3
"""
Two-way sync between data/providers.xlsx and data/providers.json.

Usage:
  python3 scripts/sync_providers.py xlsx-to-json
  python3 scripts/sync_providers.py json-to-xlsx
"""
import collections
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
XLSX_PATH = os.path.join(ROOT, "data", "providers.xlsx")
JSON_PATH = os.path.join(ROOT, "data", "providers.json")

HEADERS = [
    "Category",
    "Sub_Area",
    "Provider_Name",
    "Hours",
    "Phone",
    "Address",
    "Website",
    "Email",
    "Description",
    "Status",
    "Last_Updated",
]


def _require_openpyxl():
    try:
        import openpyxl  # noqa: F401
        return openpyxl
    except ImportError:
        print(
            "Error: openpyxl is required. Install it with: pip install openpyxl",
            file=sys.stderr,
        )
        sys.exit(1)


def xlsx_to_json(xlsx_path=XLSX_PATH, json_path=JSON_PATH):
    openpyxl = _require_openpyxl()
    wb = openpyxl.load_workbook(xlsx_path, data_only=True)
    ws = wb["Providers"] if "Providers" in wb.sheetnames else wb.active

    raw_headers = [str(c.value).strip() if c.value is not None else "" for c in ws[1]]
    rows = []
    for row in ws.iter_rows(min_row=2, values_only=True):
        if not any(cell is not None and str(cell).strip() != "" for cell in row):
            continue
        raw = {
            raw_headers[i]: (str(row[i]).strip() if i < len(row) and row[i] is not None else "")
            for i in range(len(raw_headers))
            if raw_headers[i]
        }
        item = {h: raw.get(h, "") for h in HEADERS}
        if not item["Status"]:
            item["Status"] = "Active"
        rows.append(item)

    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(rows, f, indent=2, ensure_ascii=False)
        f.write("\n")

    print(f"Synced {len(rows)} entries: {xlsx_path} -> {json_path}")


def json_to_xlsx(json_path=JSON_PATH, xlsx_path=XLSX_PATH):
    openpyxl = _require_openpyxl()
    with open(json_path, "r", encoding="utf-8") as f:
        rows = json.load(f)

    if not isinstance(rows, list):
        raise ValueError("data/providers.json must contain a JSON array.")

    wb = openpyxl.Workbook()
    ws = wb.active
    ws.title = "Providers"
    ws.append(HEADERS)

    counts = collections.Counter()
    for item in rows:
        row_dict = {h: str(item.get(h, "") or "").strip() for h in HEADERS}
        if not row_dict["Status"]:
            row_dict["Status"] = "Active"
        ws.append([row_dict[h] for h in HEADERS])
        if row_dict["Category"]:
            counts[row_dict["Category"]] += 1

    ws_sum = wb.create_sheet(title="Summary")
    ws_sum.append(["Category", "Count"])
    for cat, count in sorted(counts.items()):
        ws_sum.append([cat, count])
    ws_sum.append(["Total", len(rows)])

    wb.save(xlsx_path)
    print(f"Synced {len(rows)} entries: {json_path} -> {xlsx_path}")


def main():
    if len(sys.argv) != 2 or sys.argv[1] not in ("xlsx-to-json", "json-to-xlsx"):
        print("Usage: python3 scripts/sync_providers.py [xlsx-to-json|json-to-xlsx]", file=sys.stderr)
        sys.exit(2)

    if sys.argv[1] == "xlsx-to-json":
        xlsx_to_json()
    else:
        json_to_xlsx()


if __name__ == "__main__":
    main()
