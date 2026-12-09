import csv
import io
import json

import pytest

from invoicer.cli import main
from invoicer.export import to_csv, to_json, to_markdown


def write_invoice(folder, number, **extra):
    data = {"number": number, "customer": "Acme", "issued": "2026-11-01", "due": "2026-11-15", "tax_pct": 10,
            "items": [{"description": "Work", "quantity": 2, "unit_price": 100}], **extra}
    path = folder / f"{number}.json"
    path.write_text(json.dumps(data), encoding="utf-8")
    return path


def test_csv_has_a_row_per_item(invoice):
    rows = list(csv.DictReader(io.StringIO(to_csv([invoice]))))
    assert [r["description"] for r in rows] == ["Work", "Extra"]
    assert rows[0]["line_total"] == "200.00"
    assert rows[1]["total"] == "275.00" and rows[1]["paid"] == "false"


def test_csv_keeps_an_invoice_without_items(invoice):
    invoice.items = []
    rows = list(csv.DictReader(io.StringIO(to_csv([invoice]))))
    assert [r["number"] for r in rows] == ["T-1"]


def test_json_object_or_array(invoice):
    one = json.loads(to_json(invoice))
    assert one["tax"] == "25.00" and one["total"] == "275.00" and len(one["items"]) == 2
    assert json.loads(to_json([invoice])) == [one]


def test_markdown_table(invoice):
    invoice.items[0].description = "A | B"
    text = to_markdown([invoice])
    assert text.startswith("# Invoice T-1\n")
    assert "| A \\| B | 2 | $100.00 | $200.00 |" in text
    assert "| **TOTAL** | | | **$275.00** |" in text


@pytest.mark.parametrize("fmt, expected", [("csv", "number,customer"), ("json", "{"), ("markdown", "# Invoice A-1")])
def test_export_file_to_stdout(tmp_path, capsys, fmt, expected):
    path = write_invoice(tmp_path, "A-1")
    assert main(["export", str(path), "--format", fmt]) == 0
    assert capsys.readouterr().out.startswith(expected)


@pytest.mark.parametrize("fmt", ["csv", "json", "markdown"])
def test_export_folder_to_file(tmp_path, fmt):
    write_invoice(tmp_path, "B-2", currency="ILS")
    write_invoice(tmp_path, "A-1")
    (tmp_path / "notes.txt").write_text("not an invoice", encoding="utf-8")
    out = tmp_path / "all.out"
    assert main(["export", str(tmp_path), "--format", fmt, "--out", str(out)]) == 0
    text = out.read_text(encoding="utf-8")
    assert 0 <= text.index("A-1") < text.index("B-2")
    if fmt == "json":
        assert [r["number"] for r in json.loads(text)] == ["A-1", "B-2"]
    if fmt == "markdown":
        assert "₪220.00" in text


def test_export_empty_folder_fails(tmp_path, capsys):
    with pytest.raises(SystemExit):
        main(["export", str(tmp_path), "--format", "csv"])
    assert "no invoices" in capsys.readouterr().err


def test_export_bad_invoice_names_the_file(tmp_path, capsys):
    (tmp_path / "broken.json").write_text("{}", encoding="utf-8")
    with pytest.raises(SystemExit):
        main(["export", str(tmp_path), "--format", "json"])
    assert "broken.json" in capsys.readouterr().err
