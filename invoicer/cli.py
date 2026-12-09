"""The invoicer command line."""
import argparse
import json
import sys
from datetime import date
from pathlib import Path

from .export import to_csv, to_json, to_markdown
from .models import Invoice
from .reminders import reminder
from .render import render_text

EXPORTERS = {"csv": to_csv, "json": to_json, "markdown": to_markdown}


def load(path: str) -> Invoice:
    with open(path, encoding="utf-8") as f:
        return Invoice.from_dict(json.load(f))


def export(path: str, fmt: str, out: str | None = None) -> None:
    """Export one invoice file, or every *.json invoice in a folder."""
    if Path(path).is_dir():
        files = sorted(Path(path).glob("*.json"))
        if not files:
            raise ValueError(f"no invoices (*.json) in {path}")
    else:
        files = [Path(path)]
    invoices = []
    for file in files:
        try:
            invoices.append(load(file))
        except (ArithmeticError, KeyError, TypeError, ValueError) as e:
            raise ValueError(f"{file} is not a valid invoice: {e!r}") from e
    # A single file exports to a single JSON object, a folder always to an array.
    single = fmt == "json" and not Path(path).is_dir()
    text = EXPORTERS[fmt](invoices[0] if single else invoices)
    if out:
        Path(out).write_text(text, encoding="utf-8", newline="")
    else:
        # Bytes, so that symbols like ₪ survive a redirect on Windows.
        sys.stdout.buffer.write(text.encode("utf-8"))


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="invoicer", description="Tiny invoicing toolkit")
    sub = ap.add_subparsers(dest="cmd", required=True)
    s = sub.add_parser("show", help="print an invoice")
    s.add_argument("path")
    r = sub.add_parser("remind", help="print a payment reminder if the invoice is overdue")
    r.add_argument("path")
    r.add_argument("--today", default=None, help="YYYY-MM-DD (default: today)")
    e = sub.add_parser("export", help="export an invoice, or a folder of invoices")
    e.add_argument("path", help="an invoice file or a folder of them")
    e.add_argument("--format", required=True, choices=EXPORTERS)
    e.add_argument("--out", default=None, help="output file (default: stdout)")
    a = ap.parse_args(argv)
    if a.cmd == "export":
        try:
            export(a.path, a.format, a.out)
        except ValueError as err:
            ap.error(str(err))
        return 0
    inv = load(a.path)
    if a.cmd == "show":
        print(render_text(inv))
    else:
        today = date.fromisoformat(a.today) if a.today else date.today()
        print(reminder(inv, today) or "Nothing to remind.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
