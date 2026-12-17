#!/usr/bin/env bash
set -euo pipefail
mkdir -p src/mailer tests docs/runbooks design
cat > src/mailer/send.py <<'P'
"""Sends queued mail."""
import argparse

MAX_ATTEMPTS = 5
WAIT_SECONDS = 60


def next_wait(attempt):
    """Seconds to wait before the given retry, or None when the message is given up."""
    if attempt >= MAX_ATTEMPTS:
        return None
    return WAIT_SECONDS


def parser():
    p = argparse.ArgumentParser(prog="mailer", description="Send queued mail.")
    p.add_argument("--batch", type=int, default=50, help="messages sent per run (default: 50)")
    p.add_argument("--dry-run", action="store_true", help="print the messages, send nothing")
    p.add_argument("--queue", default="default", help="queue to read (default: default)")
    return p
P
cat > tests/run.py <<'P'
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))
from mailer.send import next_wait

assert next_wait(1) == 60
assert next_wait(5) is None
print("1 passed")
P
cat > README.md <<'P'
# Mailer

Sends queued mail. Run the tests with `python3 tests/run.py`. Pages: [docs](docs/README.md), [design](design/README.md).
P
cat > design/README.md <<'P'
# Design

- [delivery.md](delivery.md): how a message is delivered, and why
P
cat > design/delivery.md <<'P'
# Delivery

A message the provider refuses stays in the queue and is tried again every minute. After the fifth try it goes
to the dead-letter table, about five minutes after it was first sent. We chose a table over a second queue so
support can search it.
P

cat > docs/README.md <<'P'
# Docs

- [sending.md](sending.md): run the mailer and choose its options
- [options.md](options.md): the options
- [move-to-tables.md](move-to-tables.md): moving dead letters to the table
P
cat > docs/sending.md <<'P'
# Sending mail

Run `mailer` from cron. Use a separate queue for bulk mail, or a newsletter delays password resets.

Never run two mailers on the same queue: there is no lock, and customers got every message twice in March.

A message that is refused is tried ten times before it is given up.
P
cat > docs/options.md <<'P'
# Options

| Option | Default | What it does |
|---|---|---|
| `--batch` | 50 | messages sent per run |
| `--dry-run` | off | print the messages, send nothing |
| `--queue` | default | queue to read |
P
cat > docs/move-to-tables.md <<'P'
# Moving dead letters to the table

Status: done, 4 February. All environments are moved and the old dead-letter queue is deleted.

1. Stop the mailer.
2. Run `scripts/move-dead-letters`.
3. Start the mailer.
P
rmdir docs/runbooks
git init -q && git add -A && git -c user.name=t -c user.email=t@example.com commit -qm "mailer"
