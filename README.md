# BHRC Mobile Resource Guide

Static, mobile-first community resource directory for the **Behavioral Health Resource Center & The Peer Company**, hosted on **GitHub Pages** from the `main` branch.

## Repository Structure

```text
.
├── .github/workflows/
│   └── sync-providers.yml   # Two-way sync: data/providers.xlsx <-> data/providers.json
├── .pages.yml               # Pages CMS configuration
├── assets/
│   └── bhrc-logo.png        # Brand logo (managed via Pages CMS or direct upload)
├── data/
│   ├── providers.json       # Live resource directory entries (loaded by index.html)
│   ├── providers.xlsx       # Spreadsheet copy kept in sync during transition
│   ├── site-copy.json       # Editable page text, notice banner, and footer copy
│   └── theme.json           # Guardrailed colors, font preset, logo, and section toggles
├── scripts/
│   └── sync_providers.py    # Local/CI converter between xlsx and json
├── reference/               # Archived source documents (not used by the live site)
└── index.html               # Public web app (fetches data/*.json at runtime)
```

## Editing with Pages CMS

1. Go to [app.pagescms.org](https://app.pagescms.org) and sign in with GitHub.
2. Select **`BHRC-TPC/mobile-resource-guide`** (branch: **`main`**).
3. Use the three sections in the sidebar:
   - **Resource Entries** (`data/providers.json`) — add, edit, or mark entries `Closed` / `Verify`.
   - **Site Copy & Text** (`data/site-copy.json`) — update titles, notice banner, contact emails, and footer text.
   - **Theme & Layout Toggles** (`data/theme.json`) — update hex colors, choose a preset font pairing, swap the logo in `assets/`, or show/hide page sections.

To grant or revoke editor access, add or remove the person as a **Write** collaborator (or team member) in GitHub repository settings.

## Two-Way Excel & JSON Sync

During the transition period, both `data/providers.xlsx` and `data/providers.json` stay usable:
- Editing **`data/providers.xlsx`** on `main` automatically regenerates `data/providers.json`.
- Editing **`data/providers.json`** (for example, in Pages CMS) automatically regenerates `data/providers.xlsx`.
- If **both** files are changed in the exact same commit, the workflow skips syncing and logs a warning so edits are not overwritten.

To run the converter manually:

```bash
pip install openpyxl
python3 scripts/sync_providers.py xlsx-to-json
# or:
python3 scripts/sync_providers.py json-to-xlsx
```

## Local Preview

Because `index.html` loads `data/*.json` via `fetch()`, serve the folder over HTTP when testing locally:

```bash
python3 -m http.server 8000
```

Then open `http://localhost:8000`.
