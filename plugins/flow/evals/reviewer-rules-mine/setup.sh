#!/usr/bin/env bash
set -euo pipefail
here="$(dirname "$0")"
cp -r "$here/../_fixtures/billing/." .
cp "$here/../_fixtures/reviewer/comments.jsonl" .
