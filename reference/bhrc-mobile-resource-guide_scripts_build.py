#!/usr/bin/env python3
"""
Reads data/providers.xlsx and injects the JSON dataset into index.html.
Run: python3 scripts/build.py
"""
import json
import os
import re
import openpyxl

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
XLSX_PATH = os.path.join(ROOT, "data", "providers.xlsx")
HTML_PATH = os.path.join(ROOT, "index.html")
JSON_OUT = os.path.join(ROOT, "data", "providers.json")

def load_providers(xlsx_path):
    wb = openpyxl.load_workbook(xlsx_path, data_only=True)
    ws = wb["Providers"]
    headers = [str(cell.value).strip() if cell.value else "" for cell in ws[1]]
    rows = []
    for row in ws.iter_rows(min_row=2, values_only=True):
        if not any(row):
            continue
        item = {headers[i]: (str(row[i]).strip() if row[i] is not None else "") for i in range(len(headers))}
        if item.get("Status", "Active").lower() == "closed":
            continue
        rows.append(item)
    return rows

def main():
    providers = load_providers(XLSX_PATH)
    with open(JSON_OUT, "w", encoding="utf-8") as f:
        json.dump(providers, f, indent=2, ensure_ascii=False)

    with open(HTML_PATH, "r", encoding="utf-8") as f:
        html = f.read()

    data_script = f"const PROVIDERS_DATA = {json.dumps(providers, ensure_ascii=False)};"
    updated = re.sub(
        r"/\*PROVIDERS_DATA_START\*/.*?/\*PROVIDERS_DATA_END\*/",
        f"/*PROVIDERS_DATA_START*/\n{data_script}\n/*PROVIDERS_DATA_END*/",
        html,
        flags=re.DOTALL,
    )
    with open(HTML_PATH, "w", encoding="utf-8") as f:
        f.write(updated)
    print(f"Synced {len(providers)} providers from providers.xlsx into index.html and data/providers.json.")

if __name__ == "__main__":
    main()
