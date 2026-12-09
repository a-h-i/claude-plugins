# Sums style probes from several screens into one JSON on stdout and prints the top values per property to stderr.
# Usage: python3 aggregate.py <probe.json>... > aggregate.json
import collections
import json
import sys
from pathlib import Path

PROPERTIES = ('radius', 'background', 'color', 'border', 'font', 'shadow', 'gap', 'padding')


def read_probe(path: Path) -> dict:
    """A probe file's JSON, or exit naming the file when it isn't one."""
    try:
        data = json.loads(path.read_text())
    except (OSError, json.JSONDecodeError) as e:
        sys.exit(f'{path}: not readable JSON ({e})')
    def value_counts(m) -> bool:
        return isinstance(m, dict) and all(isinstance(n, int) for n in m.values())

    ok = (isinstance(data, dict) and isinstance(data.get('counts'), dict) and isinstance(data.get('components'), dict)
          and all(value_counts(m) for m in data['counts'].values()) and all(value_counts(m) for m in data['components'].values()))
    if not ok:
        sys.exit(f'{path}: not a probe result (needs "counts" and "components" as value-to-count maps)')
    return data


def main() -> int:
    if len(sys.argv) < 2:
        sys.exit('usage: aggregate.py <probe.json>...')
    counts = collections.defaultdict(collections.Counter)
    comps = collections.defaultdict(collections.Counter)
    screens = collections.defaultdict(set)
    for path in map(Path, sys.argv[1:]):
        data = read_probe(path)
        for prop, values in data['counts'].items():
            counts[prop].update(values)
        for key, sigs in data['components'].items():
            screens[key].add(data.get('url', path.stem))
            comps[key].update(sigs)
    out = {
        'counts': {p: counts[p].most_common(20) for p in counts},
        'components': {k: {'screens': len(screens[k]), 'total': sum(comps[k].values()), 'top': comps[k].most_common(3)}
                       for k in sorted(comps, key=lambda k: -sum(comps[k].values()))},
    }
    json.dump(out, sys.stdout, indent=1)
    for prop in PROPERTIES:
        print(f'## {prop}', file=sys.stderr)
        for value, n in counts[prop].most_common(5):
            print(f'  {n:6} {value}', file=sys.stderr)
    return 0


if __name__ == '__main__':
    sys.exit(main())
