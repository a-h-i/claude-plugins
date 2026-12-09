#!/usr/bin/env bash
set -euo pipefail
cat > report.py <<'PY'
import csv
import sys


def run(path, flag):
    d = []
    with open(path) as f:
        r = csv.reader(f)
        next(r)
        for row in r:
            if len(row) < 3:
                continue
            name = row[0].strip()
            try:
                amount = float(row[1])
            except ValueError:
                continue
            region = row[2].strip().upper()
            d.append((name, amount, region))
    tmp2 = {}
    for name, amount, region in d:
        if region not in tmp2:
            tmp2[region] = 0
        tmp2[region] += amount
    lines = []
    lines.append("REGION REPORT")
    lines.append("=" * 20)
    for region in sorted(tmp2):
        total = tmp2[region]
        if flag:
            lines.append(f"{region:<10}{total:>10.2f}")
        else:
            lines.append(f"{region}: {total}")
    lines.append("=" * 20)
    grand = 0
    for region in tmp2:
        grand += tmp2[region]
    if flag:
        lines.append(f"{'TOTAL':<10}{grand:>10.2f}")
    else:
        lines.append(f"TOTAL: {grand}")
    out = "\n".join(lines)
    if flag:
        with open("report.txt", "w") as f:
            f.write(out)
    else:
        sys.stdout.write(out + "\n")
    return grand
PY
