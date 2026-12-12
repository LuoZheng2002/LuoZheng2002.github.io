"""Check the built site's local links, anchors, legacy routes, and public files.

Use --source for checks that do not require installed Astro dependencies.
"""
from collections import Counter
from html import unescape
from html.parser import HTMLParser
from pathlib import Path
import re
import sys
from urllib.parse import unquote, urljoin, urlsplit

ROOT = Path(__file__).resolve().parents[1]
LEGACY_SECTIONS = [
    'ai_field_understanding', 'capstone', 'crafty_piggies',
    'detailed_research_interest', 'long_term_research_plan',
    'machine_learning_paper', 'papers', 'piano_sheets', 'proposal',
    'short_term_research_plan', 'transcripts', 'zelda_game',
]
HOME_IDS = [
    'top', 'research', 'publications', 'news', 'projects', 'hobbies',
    'transcripts', 'skills', 'research-continued', 'piano-sheets',
]


def source_checks():
    files = [p for p in (ROOT / 'src').rglob('*') if p.suffix in {'.astro', '.md', '.mdx'}]
    for file in files:
        text = file.read_text()
        for target in re.findall(r'import\s+.*?from\s+[\'"]([^\'"]+)[\'"]', text):
            if target.startswith('.'):
                assert (file.parent / target).is_file(), f'{file}: missing import {target}'
        # Public asset references in component properties and Markdown links.
        assets = re.findall(r'(?:src|portrait|thumbnail|paper|href)="(/[^"#]+)"', text)
        assets += re.findall(r'\]\((/[^)#]+)\)', text)
        for asset in assets:
            asset = unquote(unescape(asset))
            if Path(asset).suffix and asset != '/proposal/index2.html':
                assert (ROOT / 'public' / asset.lstrip('/')).is_file(), f'{file}: missing asset {asset}'
    for section in LEGACY_SECTIONS:
        assert (ROOT / 'src/pages' / section / 'index.md').is_file(), f'Missing page: {section}'
    assert (ROOT / 'src/pages/proposal/index2.html.astro').is_file()
    assert (ROOT / 'public/CNAME').read_text().strip() == 'zhengluo-ai.com'
    print(f'Source checks passed: {len(files)} source files, imports, public asset references, and legacy routes.')


class Page(HTMLParser):
    def __init__(self, html):
        super().__init__()
        self.ids = []
        self.links = []
        self.feed(html)

    def handle_starttag(self, tag, attributes):
        attributes = dict(attributes)
        if 'id' in attributes:
            self.ids.append(attributes['id'])
        for key in ('href', 'src', 'poster'):
            if key in attributes:
                self.links.append(attributes[key])


source_checks()
if '--source' in sys.argv:
    sys.exit(0)

dist = ROOT / 'dist'
assert (dist / 'index.html').is_file(), 'Run npm run build before verifying the generated site.'
for section in LEGACY_SECTIONS:
    assert (dist / section / 'index.html').is_file(), f'Missing legacy route: /{section}/'
proposal = dist / 'proposal/index2.html'
assert proposal.is_file() or (proposal / 'index.html').is_file(), 'Missing legacy proposal route'

pages = {file: Page(file.read_text()) for file in dist.rglob('*.html') if file.is_file()}
for file, page in pages.items():
    duplicates = [value for value, count in Counter(page.ids).items() if count > 1]
    assert not duplicates, f'{file}: duplicate IDs {duplicates}'
    url = '/' + file.relative_to(dist).as_posix()
    for link in page.links:
        parsed = urlsplit(urljoin(url, link))
        if parsed.scheme or parsed.netloc:
            continue
        target = dist / unquote(parsed.path).lstrip('/')
        if target.is_dir():
            target /= 'index.html'
        elif not target.exists() and not target.suffix:
            target /= 'index.html'
        assert target.is_file(), f'{url}: broken local link {link}'
        if parsed.fragment and target.suffix == '.html':
            assert unquote(parsed.fragment) in pages[target].ids, f'{url}: broken anchor {link}'

home = pages[dist / 'index.html']
for ident in HOME_IDS:
    assert ident in home.ids, f'Missing homepage anchor: {ident}'
assert home.ids.index('skills') < home.ids.index('research-continued'), 'Research continuation must follow Skills'
for asset in (ROOT / 'public').rglob('*'):
    if asset.is_file():
        copied = dist / asset.relative_to(ROOT / 'public')
        assert copied.is_file() and copied.stat().st_size == asset.stat().st_size, f'Missing or incomplete asset: {asset}'
print(f'Build checks passed: {len(pages)} pages, local links, anchors, and public assets.')
