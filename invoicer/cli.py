"""The invoicer command line."""
import argparse
import json
from datetime import date

from .models import Invoice
from .reminders import reminder
from .render import render_text


def load(path: str) -> Invoice:
    with open(path, encoding="utf-8") as f:
        return Invoice.from_dict(json.load(f))


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="invoicer", description="Tiny invoicing toolkit")
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("show", help="print an invoice")
    s.add_argument("path")
    r = sub.add_parser("remind", help="print a payment reminder if the invoice is overdue")
    r.add_argument("path")
    r.add_argument("--today", default=None, help="YYYY-MM-DD (default: today)")
    a = ap.parse_args(argv)
    inv = load(a.path)
    if a.cmd == "show":
        print(render_text(inv))
    else:
        today = date.fromisoformat(a.today) if a.today else date.today()
        print(reminder(inv, today) or "Nothing to remind.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
