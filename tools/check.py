"""Check the published tables and report offline, Python 3.9+."""
from collections import Counter
from hashlib import sha256
from html.parser import HTMLParser
from pathlib import Path
import csv
import re
import sys

root = Path(__file__).resolve().parents[1]
if not __debug__:
    sys.exit("Run without -O")
manifest = (root / 'checksums.sha256').read_text()
for line in manifest.splitlines():
    digest, name = line.split('  ')
    assert root in (root / name).resolve().parents
    assert sha256((root / name).read_bytes()).hexdigest() == digest, name

def table(name, size, folder='data'):
    with (root / folder / (name + '.csv')).open(encoding='utf-8-sig', newline='') as f:
        data = list(csv.DictReader(f))
    assert len(data) == size and all(None not in r and None not in r.values() for r in data), name
    return data


series = table('series7', 80)
assert len({r['repo'].casefold() for r in series}) == 57
assert len({r['id'] for r in series}) == 80
states = {
    'N': dict(linked=12, partial=2, unknown=18, late=2, existing_route=2,
              duplicate=2, existing=1, declined=1),
    'B': dict(retained=17, switch=2, mixed=1),
    'S': dict(merged=18, merged_dev=1, open=1),
}
for group, expected in states.items():
    rows = [r for r in series if r['id'].startswith(group)]
    assert Counter(r['state'] for r in rows) == expected
    assert sum(r['ai'] != 'unknown' for r in rows) == {'N': 2, 'B': 0, 'S': 15}[group]
by_id = {r['id']: r for r in series}
assert by_id['B20extra']['repo'] == 'sharkdp/bat'
assert all(by_id[f'B{i:02}']['state'] == 'retained' for i in range(1, 10))
assert Counter(by_id[f'B{i}']['state'] for i in range(10, 17)) == dict(retained=4, switch=2, mixed=1)
adr = table('adr20', 20)
assert all(r['ai_exit'] == 'unknown' for r in adr)
assert Counter(r['archive'] for r in adr) == dict(text=9, missing=8, empty=3)
bun = table('bun16', 16)
assert sum(r['explicit_derivation'] == 'yes' for r in bun) == 13
assert sum(r['old_build_key'] not in ('inline', 'webkit') for r in bun) == 14
removed = [r for r in bun if r['old_build_key'] not in ('inline', 'webkit')]
assert sum(r['explicit_derivation'] == 'yes' for r in removed) == 11
assert {r['library'] for r in removed if r['explicit_derivation'] == 'unknown'} == {'libuv', 'HdrHistogram', 'mimalloc'}
assert all(r['operation'] == 'no' for r in table('pairs', 25))
table('port', 4)
table('versions', 10)
assert [r['project'] for r in table('experience', 2)] == ['DeepFist', 'uzi']


domains = table('domains', 17)
assert [row['id'] for row in domains] == [f'D{i:02}' for i in range(1, 18)]
assert len({row['project'] for row in domains}) == 17
assert Counter(row['domain'] for row in domains) == {
    'Model training': 2, 'Terminals': 5, 'Graphics': 2, 'Local inference': 2,
    'Browsers': 3, 'Game physics': 1, 'Data parsing': 2,
}


class Report(HTMLParser):
    def __init__(self):
        super().__init__()
        self.ids, self.urls, self.groups = set(), [], Counter()
        self.filters = {}
        self.cards = {}
        self.current = None

    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if 'id' in d:
            assert d['id'] not in self.ids
            self.ids.add(d['id'])
        if tag == 'a':
            self.urls.append(d['href'])
        if tag == 'li':
            self.groups[d['data-kind']] += 1
            if d['data-kind'] == 'D':
                self.current = d['id']
                self.cards[self.current] = []
        if tag == 'button' and 'data-k' in d:
            self.filters[d['data-k']] = d['aria-pressed']
        if tag == 'a' and self.current:
            self.cards[self.current].append(d['href'])

    def handle_endtag(self, tag):
        if tag == 'li':
            self.current = None


html = (root / 'index.html').read_text(encoding='utf-8')
assert '%%' not in html
doc = Report()
doc.feed(html)
doc.close()
assert doc.groups == dict(X=2, N=40, B=20, S=20, A=20, U=16, D=17)
assert set(doc.filters) == {'X', 'NBS', 'N', 'B', 'S', 'A', 'U', 'D', 'XNBSUAD'}
assert [k for k, v in doc.filters.items() if v == 'true'] == ['XNBSUAD']
for link in doc.urls:
    assert link.startswith('https://') or (link.startswith('#') and link[1:] in doc.ids), link
md = (root / 'REPORT.md').read_text(encoding='utf-8')
links = re.findall(r'\]\(([^)]+)\)', md)
refs = [r['url'] for r in table('references', 133)]
assert refs == [u for u in links if u.startswith('https://')]
assert set(refs) <= set(doc.urls)
for row in domains:
    assert all(row[k] for k in ('decision', 'ai', 'url1'))
    assert row['section'].startswith('s5-')
    sources = []
    for i in range(1, 5):
        url = row[f'url{i}']
        assert bool(url) == bool(row[f'label{i}'])
        if url:
            assert url in refs, url
            sources.append(url)
    assert doc.cards[row['id']] == ['#' + row['section'], *sources]
print('Verified 17 domain cards across seven domains, their sources and collection filters.')
openms = 'https://github.com/OpenMS/OpenMS/pull/'
assert {u for u in refs if u.startswith(openms)} == {
    openms + str(i) for i in (8840, 8841, 8936, 8937, 8938, 8939, 8940, 8965)
}
headings = {'#' + line[3:].lower().replace(' ', '-') for line in md.splitlines() if line.startswith('## ')}
assert all(u in headings or (root / u).is_file() for u in links if not u.startswith('https://'))
print("Verified 80 histories, 57 repositories, 20 ADR/RFC, 16 Bun entries, 2 author histories and 133 citations.")


def evidence(name, size):
    return table(name, size, 'evidence')


def ordered(rows):
    counts = Counter()
    pool = sorted(rows, key=lambda r: (r['opened'], r['url']))
    assert all(2023 <= int(r['opened'][:4]) <= 2026 for r in pool)
    while pool:
        used = set()
        years = sorted(range(2023, 2027), key=lambda y: counts[y])
        while any(row['repo'] not in used for row in pool):
            for year in years:
                item = next((r for r in pool if r['repo'] not in used
                             and int(r['opened'][:4]) == year), None)
                if item is not None:
                    used.add(item['repo'])
                    counts[year] += 1
                    pool.remove(item)
                    yield item


index = evidence('index', 4506)
assert len({r['url'] for r in index}) == 4506
assert len({r['repo'] for r in index}) == 66
keys = set((root / 'evidence/shortlist.txt').read_text().split())
queue = list(ordered([r for r in index if r['key'] in keys]))
selection = evidence('selection', 114)
assert len(keys) == len(queue) == 114
for rank, (proposal, selected) in enumerate(zip(queue, selection), 1):
    assert all(proposal[k] == selected[k] for k in ('key', 'opened', 'url'))
    assert rank == int(selected['rank'])
    assert selected['stage'] == ('reserve' if rank > 23 else
                                 'excluded' if rank in (16, 18, 21) else 'included')
assert [r['url'] for r in selection if r['stage'] == 'included'] == [r['source'] for r in adr]

reserve = evidence('reserve', 42)
edges = {(a['alias'], b['alias']) for a in reserve for b in reserve
         if a['period'] == 'summer' and b['period'] == 'autumn'
         and all(a[k] == b[k] for k in ('project_id', 'language', 'family'))}
assert len(edges) == 25
groups = {}
for row in reserve:
    group = (row['project_id'], row['language'], row['family'])
    groups.setdefault(group, Counter())[row['period']] += 1
matched = {key: (counts['summer'], counts['autumn']) for key, counts in groups.items()
           if counts['summer'] and counts['autumn']}
assert matched == {
    ('clickhouse.clickhouse', 'cpp', 'data'): (2, 11),
    ('godotengine.godot-proposals', 'cpp', 'files'): (2, 1),
    ('fluent.fluent-bit', 'c', 'data'): (1, 1),
}
assert sum(min(counts) for counts in matched.values()) == 4
assert sum(r['repo'].casefold() == 'clickhouse/clickhouse' for r in series) == 7
print('Verified 22 ClickHouse pairs out of 25 and a maximum of 4 pairs without reuse.')
codex = evidence('pairs-codex', 25)
claude = evidence('pairs-claude', 25)
final = table('pairs', 25)
assert {(r['summer'], r['autumn']) for r in final} == edges
for row in evidence('agreement', 7):
    k = row['criterion']
    assert int(row['total']) == 25
    assert sum(a[k] == b[k] for a, b in zip(codex, claude)) == int(row['agree'])
    assert sum(a[k] == b[k] == 'unknown' for a, b in zip(codex, claude)) == int(row['both_unknown'])
    for a, b, c in zip(codex, claude, final):
        assert all(a[j] == b[j] == c[j] for j in ('summer', 'autumn'))
        assert c[k] == (a[k] if a[k] == b[k] else 'unknown')
freedom = evidence('freedom', 18)
assert {r['alias'] for r in freedom} == {item for edge in edges for item in edge}
assert [r['codex'] for r in freedom if r['codex'] == r['claude']] == ['unknown']
for file in [*root.glob('*.md'), root / 'data/README.md']:
    for link in re.findall(r'\]\(([^)]+)\)', file.read_text(encoding='utf-8')):
        if file.name == 'REPORT.md' and link.startswith('#'):
            assert link in headings, link
            continue
        assert link.startswith('https://') or (file.parent / link).exists(), (file, link)
assert Counter((r['codex'], r['claude']) for r in freedom) == {
    ('unknown', 'no'): 12, ('unknown', 'yes'): 3, ('no', 'yes'): 2, ('unknown', 'unknown'): 1,
}
assert all(r['operation'] == 'no' for r in codex + claude)
print('Verified 4,506 URLs in the index, proposal order, 25 pairs and 18 individual ratings.')


prior = evidence('prior-contributions', 20)
queries = evidence('prior-queries', 2)
assert len({r['url'] for r in prior}) == 20
assert {r['author'] for r in queries} == {'n9bc', 'vtmocanu'}
for query in queries:
    author, cutoff = query['author'], query['cutoff_exclusive']
    rows = [r for r in prior if r['author'] == author]
    expected = {'n9bc': ('2026-07-11', 9, 1), 'vtmocanu': ('2026-07-03', 11, 6)}
    assert (cutoff, len(rows), len({r['repo'] for r in rows})) == expected[author]
    for r in rows:
        assert r['repo'].split('/')[0].casefold() != author
        assert r['url'].startswith('https://github.com/' + r['repo'] + '/pull/')
        assert r['cutoff_exclusive'] == cutoff and r['opened'] <= r['merged'] < cutoff
print('Verified dates and repository counts for 20 earlier pull requests.')
