"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its saved document and counts again."""
import argparse
import csv
import hashlib
import html
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
ROOT = Path(__file__).resolve().parent.parent
SPLIT = r'\b(wedge|fractur\w*|splinter\w*|divid(?:e|es|ing)\b|divide and conquer|peel\w* off|crack(?:s|ing)\b)'
TITLE = 'Indivisible asked for money to drive a wedge in the MAGA movement'


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def clean(p):
    """the words of a saved page in one line, without scripts, page title and hidden preview line, with straight quotation marks"""
    s = p.read_text(encoding='utf-8', errors='replace')
    if p.suffix == '.html':
        s = re.sub(r'(?is)<(script|style|noscript|svg|title)\b.*?</\1>', ' ', s)
        s = html.unescape(re.sub(r'(?i)</?(?:p|div|li|ul|ol|br|tr|td|table|h\d|hr|center|section|article|header|footer|nav|button|img)\b[^>]*>', ' ', s))
        s = html.unescape(re.sub(r'<[^>]+>', '', s))
    s = re.sub(r'[\s\u00a0]+', ' ', s).translate({0x2019: "'", 0x2018: "'", 0x201c: '"', 0x201d: '"', 0x200b: None, 0x200c: None, 0xad: None})
    return s.strip()


def sentences(t):
    return re.split(r'(?<=[.!?:])\s+', t)


def dollars(xml, field, purpose):
    """one sum of a tax return: a field, the advertising line, or the one gift to an employer number"""
    if field.isdigit():
        b = [x for x in re.findall(r'(?s)<RecipientTable>.*?</RecipientTable>', xml) if f'<RecipientEIN>{field}<' in x]
        need(len(b) == 1 and f'<PurposeOfGrantTxt>{purpose}<' in html.unescape(b[0]), 'the gift')
        return int(re.search(r'<CashGrantAmt>(\d+)<', b[0]).group(1))
    m = re.findall(r'(?s)<AdvertisingGrp>\s*<TotalAmt>(\d+)<' if field == 'AdvertisingGrp' else rf'<{field}>(\d+)<', xml)
    need(len(m) == 1, field)
    return int(m[0])


def check(args):
    import draw_card
    from PIL import Image, ImageChops
    Q, C, S, M = [draw_card.table(n) for n in ('quotations', 'counted', 'splitting_words', 'money')]
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        src = {r['document']: r for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE)}
    kinds = list(C[0])[3:5]+list(C[0])[6:7]
    for r in C[:-1]:
        own = [x['who is split'] for x in S if x['document'] == r['document']]
        need(len(own) == int(r['sentences with a splitting word']) and all(own.count(k) == int(r[k]) for k in kinds), 'the count in '+r['document'])
    need(C[-1]['document'] == 'All six' and all(int(C[-1][k]) == sum(int(r[k]) for r in C[:-1]) for k in list(C[0])[1:]), 'the sums of the count')
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# '+TITLE+'\n') and len(alt) < 1300, 'headline or ALT')
    need(all(f"| {r['document']} | "+' | '.join(r[k] for k in list(r)[1:7])+' |' in page for r in C), 'the count on the page')
    need(all(f"${int(r['dollars']):,}" in page for r in M), 'the sums on the page')
    n = {(r['what'].split(' ')[0], r['year']): int(r['dollars']) for r in M}
    need([round(n[k]/1e6, 1) for k in (('contributions', '2025'), ('contributions', '2024'), ('spent', '2025'))] == [24.8, 6.9, 1.8], 'the rounded sums')
    text = ' '.join(q['exact words'] for q in Q).replace('"', '')
    for w in re.findall(r'^> (.+)$', page, re.M)+re.findall(r'"([^"\n]{8,})"', re.sub(r'(?m)^[>#].*$', '', page+limits+alt)):
        need(w.replace('"', '').rstrip(',') in text, 'quotation on the page without a row: '+w)
    if args.papers:
        T = {}
        for r in src.values():
            need(digest(args.papers/r['file']) == r['sha256'], r['file'])
        for q in Q:
            k = src[q['who says it']+', '+q['document']]['file']
            T.setdefault(k, clean(args.papers/k))
            need(q['exact words'] in T[k] and q['exact words']+'zz' not in T[k], 'quotation: '+q['exact words'][:60])
        for r in C[:-1]:
            t = clean(args.papers/src['Indivisible, '+r['document']]['file'])
            z = sentences(t)
            hits = [s for s in z if re.search(SPLIT, s, re.I)]
            need([len(z), len(hits), len(re.findall('Congress', t))] == [int(r[k]) for k in ('sentences', 'sentences with a splitting word', 'control: the word Congress')], 'counted again: '+r['document'])
            own = [x['words around it'] for x in S if x['document'] == r['document']]
            need(all(any(o in s for s in hits) for o in own), 'the words around it: '+r['document'])
        for r in M:
            x = (args.papers/(r['file in the IRS archive']+'_public.xml')).read_text(encoding='utf-8')
            need(dollars(x, r['field'], r['purpose in the return']) == int(r['dollars']), 'the sum: '+r['what'])
            need(not re.search('epstein|billboard', x, re.I) or not r['what'].endswith('by Indivisible Project'), 'the campaign in the return')
        print(len(Q), 'quotations found,', C[-1]['sentences'], 'sentences counted again,', len(M), 'sums read again.')
    for link in re.findall(r'\]\((?!https:)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    for name, im in draw_card.pictures():
        with Image.open(ROOT/name) as saved:
            need(saved.size == im.size and ImageChops.difference(saved.convert('RGB'), im).getbbox() is None, 'Image differs: '+name)
    for line in (ROOT/'MANIFEST.sha256').read_text().splitlines():
        h, k = line.split('  ', 1)
        need(digest(ROOT/k) == h, k)
    print('Card, previews and manifest match.')
    print('count: PASS')


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--check', action='store_true')
    p.add_argument('--papers', type=Path)
    try:
        check(p.parse_args())
    except (ValueError, KeyError, OSError) as exc:
        sys.exit('count: FAIL: '+str(exc))
