"""count.py [--check] [--papers FOLDER] : adds up the twelve counts, holds every number and quotation of the page, the limits and the card in words against the tables, draws the card again, and stops at the first thing that differs. With --papers it also reads the saved scans (named as in sources.tsv; needs pdftotext) and takes every count out of the printed words."""
import argparse
import csv
import hashlib
import re
import subprocess
import sys
import tempfile
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
WORDS = {'once': 1, 'twice': 2, 'three': 3, 'four': 4, 'five': 5, 'six': 6, 'fourteen': 14, 'twenty': 20, 'twenty-nine': 29, 'thirty': 30, 'sixty-two': 62, 'ninety-one': 91}


def need(ok, what):
    if not ok:
        raise SystemExit('count: FAIL '+what)


def rows(n):
    with (ROOT/n).open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter='\t'))


def number(words):
    """the one number that a passage of the study has in words; 'each quoted in one instance' counts its three examples"""
    if 'each quoted in one instance' in words:
        return len(re.findall(r'"[^"]+"', words))
    got = [WORDS[w] for w in re.findall(r'[a-z]+(?:-[a-z]+)?', words.lower()) if w in WORDS]
    need(len(got) == 1, 'one number in: '+words)
    return got[0]


def letters(s):
    return re.sub(r'[^a-z0-9]', '', s.lower())


def main():
    a = argparse.ArgumentParser()
    a.add_argument('--check', action='store_true')
    a.add_argument('--papers', type=Path)
    a = a.parse_args()
    R, S, Q, F = (rows(n) for n in ('tables/reports.tsv', 'tables/sources_of_the_reports.tsv', 'tables/quotations.tsv', 'sources.tsv'))
    page, limits, alt = ((ROOT/n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md', 'ALT.txt'))
    for r in R:
        need(number(r['exact_words']) == int(r['times']), 'the count of '+r['report'])
        need(f"| {r['report']} | {r['times']} | {r['printed_page']} |" in page, "the page's row of "+r['report'])
        need(f"{r['report']}: {r['times']}." in alt, 'the card in words, '+r['report'])
    t = [int(r['times']) for r in R]
    need(len(t) == 12 and t == sorted(t, reverse=True), 'twelve rows, the largest first')
    need(sum(t) == number(next(q['words'] for q in Q if q['key'] == 'total')) == 91, 'the twelve rows add up to the 91 of the study')
    need(' + '.join(map(str, t))+' = 91' in page, 'the sum on the page')
    red = sum(int(r['times']) for r in R if r['about_lenin_or_trotsky'] == 'yes')
    need(all((r['about_lenin_or_trotsky'] == 'yes') == ('Lenin' in r['report']) for r in R) and red == 13 and f'{red} of the 91 reports are about Lenin' in page, 'the red bars')
    need(t[0]+t[1] == 50 and '50 of the 91 are the two milder kinds' in page and '50 of the 91' in limits, 'the two milder kinds')
    s = {r['sources']: int(r['dispatches']) for r in S}
    for r in S:
        need(number(r['exact_words']) == int(r['dispatches']), 'sources: '+r['sources'])
    some = s['all with some measure of authority']
    need(s['men cited by name']+s['an official source implied']+s['the Soviet government itself'] == some and some+s['left'] == sum(t), '20 + 3 + 6 = 29, and 62 are left')
    need(f'credits {some} of the 91 reports' in page and f"Of the other {s['left']}" in page and '20 + 3 + 6 = 29' in limits, 'the 29 and the 62')
    flat = lambda x: x.replace('\u201c', '"').replace('\u201d', '"').replace('\u2019', "'")
    said = ' '.join(flat(r.get('words') or r['exact_words']) for r in [*Q, *R, *S])
    names = [*(r['report'] for r in R), 'A Test of the News', alt.split('.')[0]]      # labels, the study's name, the card's title
    for n, x in (('README.md', page), ('LIMITS.md', limits)):
        for w in re.findall(r'\u201c([^\u201d]+)\u201d', x):
            need(flat(w) in said or any(w.strip(',') in k for k in names), f'{n}: quotation {w[:60]}')
        for link in re.findall(r'\]\((?!http)([^)#]+)\)', x):
            need((ROOT/link).is_file(), f'{n}: link {link}')
        for link in re.findall(r'\]\((http[^)]+)\)', x):
            need(link in {r['address'] for r in F}, f'{n}: address {link}')
    need(all(f"({r['address']})" in page for r in F), 'a source is missing on the page')
    if a.papers:
        for r in F:
            need(hashlib.sha256((a.papers/r['file']).read_bytes()).hexdigest() == r['sha256'], 'paper '+r['file'])
        pdf, second = a.papers/F[0]['file'], letters((a.papers/F[1]['file']).read_text(encoding='utf-8', errors='replace'))
        raw = lambda p, q, *box: letters(subprocess.run(['pdftotext', '-raw', *box, '-f', str(p), '-l', str(q), str(pdf), '-'], check=True, capture_output=True, text=True).stdout)
        text = {}
        for r in [*R, *S, *Q]:
            p = [int(x)+2 for x in r['printed_page'].split(' to ')]      # page 10 of the print is page 12 of the PDF
            k = (p[0], p[-1])
            if k not in text:
                # a running head stands between two pages; on page 4 the text layer mixes the two columns, so the left one is read alone, too
                text[k] = raw(*k).replace('august41920thenewrepublicii', '')+' '+raw(*k, '-x', '0', '-y', '0', '-W', '291', '-H', '881')
            need(letters(r.get('words') or r['exact_words']) in text[k], 'not on that page: '+(r.get('words') or r['exact_words'])[:70])
        smudged = {'Lenin planned to retire': 'twicelenin', 'Lenin was thrown in prison': 'threetimeshewasthrown', 'Red army desertions alarmed the government': 'intheredarmyhadreachedproportionsalarming'}      # what the second scan's text layer still reads of three rows
        for r in R:
            need(smudged.get(r['report'], letters(r['exact_words'])) in second, 'not in the second scan: '+r['report'])
    try:
        from PIL import Image, ImageChops
        with tempfile.TemporaryDirectory() as tmp:
            subprocess.run([sys.executable, '-IB', str(ROOT/'build/draw.py'), tmp+'/card.png'], check=True)
            p, q = (Image.open(x).convert('RGB') for x in (tmp+'/card.png', ROOT/'CARD.png'))
            need(p.size == q.size and ImageChops.difference(p, q).getbbox() is None, 'the card differs')
        card = 'card drawn again, pixel for pixel'
    except ImportError:
        card = 'card not drawn, Pillow is missing'
    m = ROOT/'MANIFEST.sha256'
    for x in m.read_text().splitlines() if m.is_file() else ():
        h, f = x.split('  ')
        need(hashlib.sha256((ROOT/f).read_bytes()).hexdigest() == h, 'manifest: '+f)
    print(f"{' + '.join(map(str, t))} = {sum(t)}; quotations {len(Q)+len(R)+len(S)}; {card}; papers {len(F) if a.papers else 'only with --papers'}")
    print('count: PASS')


if __name__ == '__main__':
    main()
