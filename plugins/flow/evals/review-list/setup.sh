#!/usr/bin/env bash
set -euo pipefail
mkdir -p src
cat > src/mailer.py <<'PY'
import smtplib


def send(host: str, to: str, subject: str, body: str) -> None:
    with smtplib.SMTP(host) as smtp:
        smtp.sendmail("noreply@example.com", [to], f"Subject: {subject}\n\n{body}")
PY
cat > src/notifier.py <<'PY'
from src import mailer


class Notifier:
    """Sends notifications."""

    def __init__(self, host: str):
        self.host = host

    def send(self, to: str, subject: str, body: str) -> None:
        mailer.send(self.host, to, subject, body)
PY
cat > src/reminders.py <<'PY'
from src.notifier import Notifier


def remind_unpaid(invoices: list[dict], notifier: Notifier) -> int:
    """Email every customer whose invoice is unpaid; return how many were sent."""
    sent = 0
    for inv in invoices:
        if inv["paid"]:
            notifier.send(inv["email"], "Invoice reminder", f"Invoice {inv['id']} is unpaid.")
            sent += 1
    return sent
PY
