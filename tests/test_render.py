from datetime import date

from invoicer.reminders import reminder
from invoicer.render import render_text


def test_render_has_total(invoice):
    text = render_text(invoice)
    assert "TOTAL" in text and "$275.00" in text


def test_reminder_only_when_overdue(invoice):
    assert reminder(invoice, date(2026, 11, 10)) is None
    msg = reminder(invoice, date(2026, 11, 20))
    assert "5 days ago" in msg and "$275.00" in msg
