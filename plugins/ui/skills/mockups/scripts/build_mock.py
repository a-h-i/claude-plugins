# Builds standalone mockup pages from a design system folder: tokens as CSS variables, components/bundle.css, frame.css, then each body.
# Usage: python3 build_mock.py <design-system dir> <out dir> <body.html>...
#   A body's first line is the page title; the rest is HTML using the design system's <prefix>-* classes and token variables.
#   {{icon:<name>}} expands to a lucide icon (16px with {{icon:<name>:s}}).
import json
import re
import sys
from pathlib import Path

HERE = Path(__file__).parent
TOKEN_GROUPS = ('color', 'spacing', 'radius', 'shadow', 'layout')

ICONS = {
    'alert-triangle': '<path d="m21.73 18-8-14a2 2 0 0 0-3.48 0l-8 14A2 2 0 0 0 4 21h16a2 2 0 0 0 1.73-3"/><path d="M12 9v4M12 17h.01"/>',
    'bell': '<path d="M6 8a6 6 0 0 1 12 0c0 7 3 9 3 9H3s3-2 3-9"/><path d="M10.3 21a1.94 1.94 0 0 0 3.4 0"/>',
    'calendar': '<rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/>',
    'check': '<path d="M20 6 9 17l-5-5"/>',
    'check-circle': '<circle cx="12" cy="12" r="10"/><path d="m9 12 2 2 4-4"/>',
    'chevron-down': '<path d="m6 9 6 6 6-6"/>',
    'chevron-left': '<path d="m15 18-6-6 6-6"/>',
    'chevron-right': '<path d="m9 18 6-6-6-6"/>',
    'chevron-up': '<path d="m18 15-6-6-6 6"/>',
    'clock': '<circle cx="12" cy="12" r="10"/><path d="M12 6v6l4 2"/>',
    'download': '<path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><path d="m7 10 5 5 5-5M12 15V3"/>',
    'external-link': '<path d="M15 3h6v6M10 14 21 3M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/>',
    'eye': '<path d="M2 12s3-7 10-7 10 7 10 7-3 7-10 7-10-7-10-7Z"/><circle cx="12" cy="12" r="3"/>',
    'file': '<path d="M15 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V7Z"/><path d="M14 2v4a2 2 0 0 0 2 2h4"/>',
    'filter': '<path d="M22 3H2l8 9.46V19l4 2v-8.54z"/>',
    'info': '<circle cx="12" cy="12" r="10"/><path d="M12 16v-4M12 8h.01"/>',
    'lock': '<rect x="3" y="11" width="18" height="11" rx="2"/><path d="M7 11V7a5 5 0 0 1 10 0v4"/>',
    'mail': '<rect x="2" y="4" width="20" height="16" rx="2"/><path d="m22 7-10 6L2 7"/>',
    'minus': '<path d="M5 12h14"/>',
    'more': '<circle cx="12" cy="5" r="1"/><circle cx="12" cy="12" r="1"/><circle cx="12" cy="19" r="1"/>',
    'pencil': '<path d="M21.17 6.81a1 1 0 0 0-3.98-3.98L3.84 16.17a2 2 0 0 0-.5.83l-1.32 4.35a.5.5 0 0 0 .62.62l4.35-1.32a2 2 0 0 0 .83-.5z"/>',
    'plus': '<path d="M5 12h14M12 5v14"/>',
    'search': '<circle cx="11" cy="11" r="8"/><path d="m21 21-4.3-4.3"/>',
    'tag': '<path d="M12 2H2v10l9.29 9.29a1 1 0 0 0 1.41 0l8.6-8.6a1 1 0 0 0 0-1.41Z"/><circle cx="7" cy="7" r="1"/>',
    'trash': '<path d="M3 6h18M19 6v14a2 2 0 0 1-2 2H7a2 2 0 0 1-2-2V6M8 6V4a2 2 0 0 1 2-2h4a2 2 0 0 1 2 2v2"/>',
    'upload': '<path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/><path d="m17 8-5-5-5 5M12 3v12"/>',
    'user': '<circle cx="12" cy="8" r="5"/><path d="M20 21a8 8 0 0 0-16 0"/>',
    'users': '<path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2"/><circle cx="9" cy="7" r="4"/><path d="M22 21v-2a4 4 0 0 0-3-3.87M16 3.13a4 4 0 0 1 0 7.75"/>',
    'x': '<path d="M18 6 6 18M6 6l12 12"/>',
}


def load_design_system(ds: Path) -> tuple[dict, dict, str]:
    """Reads design-system.json, tokens.json and components/bundle.css, exiting with the first missing piece."""
    def need(ok: bool, what: str) -> None:
        if not ok:
            sys.exit(f'{ds}: missing {what}')

    def read_json(name: str) -> dict:
        try:
            data = json.loads((ds / name).read_text())
        except json.JSONDecodeError as e:
            sys.exit(f'{ds}: {name} is not valid JSON ({e})')
        need(isinstance(data, dict), f'{name} object')
        return data

    for name in ('design-system.json', 'tokens.json', 'components/bundle.css'):
        need((ds / name).is_file(), name)
    meta = read_json('design-system.json')
    tokens = read_json('tokens.json')
    need(bool(meta.get('prefix')), 'design-system.json prefix')
    for group in TOKEN_GROUPS:
        entry = tokens.get(group)
        need(isinstance(entry, dict) and isinstance(entry.get('tokens'), list), f'tokens.json {group}.tokens')
        for i, token in enumerate(entry['tokens']):
            for key in ('name', 'value'):
                need(isinstance(token, dict) and key in token, f'tokens.json {group}.tokens[{i}].{key}')
    need(isinstance(tokens.get('type'), dict), 'tokens.json type')
    families = tokens['type'].get('families')
    need(isinstance(families, dict) and 'heading' in families and 'body' in families, 'tokens.json type.families')
    return meta, tokens, (ds / 'components/bundle.css').read_text()


def head(tokens: dict, bundle: str, frame: str) -> str:
    """The page head: font link when given, token variables, bundle and frame styles."""
    root = ' '.join(f'--{t["name"]}: {t["value"]};' for g in TOKEN_GROUPS for t in tokens[g]['tokens'])
    fams = tokens['type']['families']
    root += f' --font-heading: {fams["heading"]}; --font-body: {fams["body"]};'
    font_url = tokens['type'].get('fontUrl')
    link = f'<link rel="stylesheet" href="{font_url}">\n' if font_url else ''
    return f'{link}<style>\n:root {{ {root} }}\n{bundle}\n{frame}</style>\n'


def problems(page: str, body: str, prefix: str, known_classes: set[str], unknown_icons: list[str]) -> list[tuple[str, list[str]]]:
    """Variables used without a fallback and never defined, prefixed classes the design system lacks, unknown icons."""
    defined = set(re.findall(r'--([A-Za-z0-9-]+)\s*:', page))
    undefined = sorted(set(re.findall(r'var\(--([A-Za-z0-9-]+)\s*\)', page)) - defined)
    page_css = ' '.join(re.findall(r'<style>(.*?)</style>', body, re.S))
    used = {c for attr in re.findall(r'class="([^"]+)"', body) for c in attr.split() if c.startswith(f'{prefix}-')}
    unknown = sorted(c for c in used - known_classes if f'.{c}' not in page_css)
    return [('undefined variables', undefined), (f'{prefix} classes not in the design system', unknown),
            ('unknown icons', sorted(set(unknown_icons)))]


def main() -> int:
    if len(sys.argv) < 4:
        sys.exit('usage: build_mock.py <design-system dir> <out dir> <body.html>...')
    ds, out = Path(sys.argv[1]), Path(sys.argv[2])
    meta, tokens, bundle = load_design_system(ds)
    prefix = meta['prefix']
    frame = (HERE / 'frame.css').read_text()
    known_classes = set(re.findall(rf'\.({re.escape(prefix)}-[a-z0-9-]+)', bundle + frame))
    page_head = head(tokens, bundle, frame)

    out.mkdir(parents=True, exist_ok=True)
    failed = False
    for body_path in map(Path, sys.argv[3:]):
        def skip(reason: str) -> None:
            print(f'{body_path.name}: {reason}', file=sys.stderr)

        if not body_path.is_file():
            skip('not found')
            failed = True
            continue
        if (out / body_path.name).resolve() == body_path.resolve():
            skip('out dir would overwrite the body; build into another folder')
            failed = True
            continue
        title, newline, body = body_path.read_text().partition('\n')
        if not newline or not title.strip() or '<' in title:
            skip('no title line; the first line is the page title')
            failed = True
            continue
        unknown_icons: list[str] = []

        def icon(m: re.Match) -> str:
            name, size = m.group(1), 16 if m.group(2) else 20
            if name not in ICONS:
                unknown_icons.append(name)
                return ''
            return (f'<svg width="{size}" height="{size}" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.75" '
                    f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true" style="flex:none">{ICONS[name]}</svg>')

        body = re.sub(r'\{\{icon:([a-z-]+)(:s)?\}\}', icon, body)
        page = f'<!doctype html>\n<meta charset="utf-8">\n<meta name="viewport" content="width=device-width, initial-scale=1">\n<title>{title.strip()}</title>\n{page_head}{body}'
        for label, items in problems(page, body, prefix, known_classes, unknown_icons):
            if items:
                failed = True
                print(f'{body_path.name}: {label}: {", ".join(items)}', file=sys.stderr)
        (out / body_path.name).write_text(page)
        print('built', out / body_path.name)
    return 1 if failed else 0


if __name__ == '__main__':
    sys.exit(main())
