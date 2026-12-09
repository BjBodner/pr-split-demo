# invoicer

A tiny invoicing toolkit: line items, discounts, tax, plain-text invoices and payment reminders.

> **Demo repository.** This repo exists to show, with real pull requests, why AI-written changes should be split into one PR per purpose. See the YouTube Short *Keep AI pull requests small* by Benjy Bodner. The code is small but it runs and its tests pass.

## Usage

```bash
pip install -e .
invoicer show examples/invoice.json
invoicer remind examples/invoice.json --today 2026-12-20
```

## Layout

| Module | What it does |
|---|---|
| `invoicer/money.py` | money helpers (parsing, rounding, formatting) |
| `invoicer/models.py` | `LineItem` and `Invoice` |
| `invoicer/tax.py` | discounts and tax |
| `invoicer/render.py` | plain-text invoice |
| `invoicer/reminders.py` | payment reminders for overdue invoices |
| `invoicer/report.py` | totals across many invoices |
| `invoicer/cli.py` | the `invoicer` command |

## Tests

```bash
pip install pytest
pytest
```
