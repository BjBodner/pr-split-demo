# invoicer

A tiny invoicing toolkit: line items, discounts, tax, plain-text invoices and payment reminders.

> **Demo repository.** This repo exists to show, with real pull requests, why AI-written changes should be split into one PR per purpose. See the YouTube Short *Keep AI pull requests small* by Benjy Bodner. The code is small but it runs and its tests pass.

## Usage

```bash
pip install -e .
invoicer show examples/invoice.json
invoicer remind examples/invoice.json --today 2026-12-20
invoicer export examples/invoice.json --format markdown
invoicer export examples --format csv --out invoices.csv
```

### Export

```bash
invoicer export <path or folder> --format csv|json|markdown [--out FILE]
```

A folder exports every `*.json` invoice directly inside it (not in subfolders), in file-name order. Without `--out` the result goes to stdout.

| Format | Output |
|---|---|
| `csv` | one row per line item; invoice fields and totals repeat on each row, so don't sum the `total` column |
| `json` | an object for a file, an array for a folder; amounts are strings |
| `markdown` | one section with a table per invoice |

## Layout

| Module | What it does |
|---|---|
| `invoicer/money.py` | money helpers (parsing, rounding, formatting) |
| `invoicer/models.py` | `LineItem` and `Invoice` |
| `invoicer/tax.py` | discounts and tax |
| `invoicer/render.py` | plain-text invoice |
| `invoicer/reminders.py` | payment reminders for overdue invoices |
| `invoicer/report.py` | totals across many invoices |
| `invoicer/export.py` | CSV, JSON and Markdown exporters |
| `invoicer/cli.py` | the `invoicer` command |

## Tests

```bash
pip install pytest
pytest
```
