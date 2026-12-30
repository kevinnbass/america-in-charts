"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its saved page and reads the study's tables again."""
import argparse
import csv
import hashlib
import html
import re
import sys
from pathlib import Path
from PIL import Image, ImageChops

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import draw_card
ROOT = Path(__file__).resolve().parent.parent
TITLE = '# They tested 13 messages on gun owners. Respect won.\n'


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def clean(s):
    s = re.sub(r'(?is)<(script|style|noscript|svg)\b.*?</\1>', ' ', s)
    s = html.unescape(re.sub(r'<[^>]+>', ' ', s)).replace('\u2212', '-')
    return re.sub(r'\s+', ' ', s).strip()


def check(args):
    Q, R, M, C = [draw_card.table(n) for n in ('quotations', 'after_the_respect_message', 'thirteen_messages', 'counted')]
    n = {r['what']: int(r['number']) for r in C}
    changes = [r['significant changes in Tables 3 to 5'] for r in M]
    need(len(M) == n['messages'] == 13, 'thirteen messages')
    need(changes.count('no significant change') == n['messages with no significant change'], 'messages without a change')
    need(sum('up: Universal' in x for x in changes) == n['messages that raised support for background checks'] == 0, 'background checks, up')
    need(sum('down: Universal' in x for x in changes) == n['messages that lowered support for background checks'], 'background checks, down')
    need(len(R) == 9 and n['activities raised by the respect message'] == 8 and all(float(r['p value']) < .05 for r in R), 'eight activities')
    need((n['gun owners in the test'], n['Republicans among them'], n['Democrats among them']) == (1550, 840, 389), 'the gun owners')
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith(TITLE) and len(alt) < 1300 and '$599,413' in alt, 'headline or ALT')
    for r in R:
        need(f"| {r['on the card']} | {r['respect message']} |" in page, 'the page: '+r['on the card'])
    text = ' '.join(r['exact words'] for r in Q)
    for s in re.findall(r'^> (.+)$', page, re.M)+re.findall(r'"([^"\n]*)"', page.split('\n', 3)[3]):
        need(s in text, 'quotation on the page without a row: '+s)
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        sources = list(csv.DictReader(f, delimiter='\t'))
    for r in sources:
        if r['address'].startswith('tables/'):
            need(digest(ROOT/r['address']) == r['sha256'], r['file'])
        elif args.papers:
            need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    need({r['address'] for r in Q} == {r['address'] for r in sources if r['address'].startswith('https')}, 'the addresses')
    if args.papers:
        T = {f: clean((args.papers/f).read_text(encoding='utf-8')) for f in {r['file'] for r in Q}}
        for r in Q:
            need(r['exact words'] in T[r['file']] and r['exact words']+'zz' not in T[r['file']], 'quotation: '+r['exact words'][:60])
        s = T['pmc9527730.html']
        part = [s[s.index(f'Table {k}. Abbreviated'):] for k in (3, 4, 5)]
        part = [p[:p.index('Open in a new tab')] for p in part]
        for r in R:
            z = part[2].split(r['activity, as in Table 5'])
            got = re.sub(r'- (?=\d)', '-', z[2]).replace('Respect script', '').split()[:3]
            need(got == [r['respect message'], r['standard error'], r['p value']], 'Table 5, read again: '+r['on the card'])
        for r, x in zip(M[:11], changes):
            found = re.findall(re.escape(r['message'])+r'\. [A-Za-z0-9 ]+? (- ?)?(\d\.\d\d) \d\.\d\d \d\.\d\d', part[0]+part[1])
            mine = re.findall(r'\((-?)(\d\.\d\d)\)', x)
            need(sorted((a.strip(), b) for a, b in found) == sorted(mine), 'Tables 3 and 4, read again: '+r['message'])
        print(len(Q), 'quotations found, Tables 3 to 5 read again.')
    for link in re.findall(r'\]\((?!https?:)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    for name, im in draw_card.pictures():
        with Image.open(ROOT/name) as saved:
            need(saved.size == im.size and ImageChops.difference(saved.convert('RGB'), im).getbbox() is None, 'Image differs: '+name)
    for line in (ROOT/'MANIFEST.sha256').read_text().splitlines():
        a, k = line.split('  ', 1)
        need(digest(ROOT/k) == a, k)
    print('Card, previews and manifest match.')
    print('count: PASS')


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--check', action='store_true')
    p.add_argument('--papers', type=Path)
    try:
        check(p.parse_args())
    except (ValueError, KeyError, IndexError, OSError) as exc:
        sys.exit('count: FAIL: '+str(exc))
