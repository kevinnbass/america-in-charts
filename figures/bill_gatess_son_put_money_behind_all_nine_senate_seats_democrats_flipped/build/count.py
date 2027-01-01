"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its saved document and counts again."""
import argparse
import csv
import hashlib
import html
import re
import sys
from decimal import Decimal
from pathlib import Path
from PIL import Image, ImageChops

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import draw_card
ROOT = Path(__file__).resolve().parent.parent
TAG = re.compile(r'''<(?:[^'">]|"[^"]*"|'[^']*')*>''')
TITLE = "Bill Gates's son put money behind all nine Senate seats Democrats flipped"
GIFT, NET, TOOK = 'dollars from Rory Gates', 'dollars, each gift counted once, refunds taken out', 'took a seat that a Republican had held'


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def clean(s):
    s = html.unescape(TAG.sub(' ', re.sub(r'(?is)<(style|script)\b.*?</\1>|<sup\b.*?</sup>|<!--.*?-->', ' ', s)))
    s = re.sub(r'\s+', ' ', s).translate({0x2019: "'", 0x201c: '"', 0x201d: '"', 0x200b: None})
    return re.sub(r'\s+([,.])', r'\1', s).strip()


def rows(p):
    return [clean(r) for r in re.findall(r'(?s)<tr\b.*?</tr>', p.read_text(encoding='utf-8'))]


def tsv(p, sep='\t'):
    with p.open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter=sep))


def check(args):
    Q, S9, C, R, L, K = [draw_card.table(n) for n in ('quotations', 'nine_senate_seats', 'candidates', 'receivers', 'lone_star_rising_spending', 'counted')]
    n = {r['what']: int(r['number']) for r in K}
    got = {r['committee number']: int(r[NET]) for r in R}
    cand = sum(int(r['dollars']) for r in C)
    need(len(S9) == n['Senate seats that Democrats took from Republicans'] == 9, 'nine seats')
    need(sum(got.values()) == n['dollars in all'] == 7272700, 'the sum')
    need(all(got[r['committee number']] == int(r[GIFT]) for r in S9) and sum(int(r[GIFT]) for r in S9) == n['dollars behind the nine Senate winners'], 'the nine gifts')
    need((got['C00495028'], got['C00918268']) == (n['dollars to HMP'], n['dollars to Lone Star Rising PAC']), 'the two biggest')
    need((len(C), cand) == (n['candidates'], n['dollars to candidates']), 'the candidates')
    need(n['dollars in all']-cand-n['dollars to HMP']-n['dollars to Lone Star Rising PAC'] == n['dollars to all other groups and parties'] and len(R)-2-len(C) == n['all other groups and parties'], 'the other groups')
    for k, w in (('candidates who won', 'won'), ('candidates who lost in November', 'lost in November'), ('candidates not on the November ballot', 'not on the November ballot')):
        need(sum(r['outcome'] == w for r in C) == n[k], k)
    need(sum(r['chamber'] == 'House' and r[TOOK] == 'yes' for r in C) == n['House seats that a Republican had held, taken by his candidates'] == 22, '22 House seats')
    need([r['candidate'] for r in C if r['party'] == 'REP'] == ['MASSIE, THOMAS H.'], 'one Republican')

    def spent(way, name, late=None):
        return round(sum(float(r['dollars']) for r in L if r['for or against'] == way and name in r['candidate'] and late in (None, r['from the day of the gift on'])))
    need(spent('against', 'Paxton', 'yes') == n['dollars Lone Star Rising PAC spent against Ken Paxton from Sept. 29, 2026 on'], 'Paxton, after')
    need(spent('against', 'Paxton', 'no') == n['dollars Lone Star Rising PAC spent against Ken Paxton before that'], 'Paxton, before')
    need(spent('for', 'Talarico') == n['dollars Lone Star Rising PAC spent for James Talarico'] and spent('against', 'Crockett') == n['dollars Lone Star Rising PAC spent against Jasmine Crockett'], 'Talarico, Crockett')

    hmp = draw_card.table('hmp_against_republicans')
    need(len(hmp) == 59 and round(sum(Decimal(r['dollars']) for r in hmp)) == n['dollars HMP spent against Republicans'] == 276657382, 'HMP, added up')

    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# '+TITLE+'\n') and alt.startswith('Title: '+TITLE) and len(alt) < 1300, 'headline or ALT')
    need(all(f"| {r['state']} | {r['winner']} | {r['winner percent']} | {r['Republican who held the seat']} | ${int(r[GIFT]):,} | {r['given to']} | {r['day']} |" in page for r in S9), 'the nine on the page')
    need(all(f'${v:,}' in page for k, v in n.items() if k.startswith('dollars')), 'a sum on the page')
    need(f"Of the {n['candidates']} candidates he had paid directly by then, {n['candidates who won']} won in November." in page and f"{n['candidates who won']} of them won in November" in alt, '61 of 74 on the page')
    text = ' '.join(q['exact words'] for q in Q)
    for w in re.findall(r'^> (.+)$', page, re.M)+re.findall(r'"([^"\n]{8,})"', re.sub(r'(?m)^>.*$', '', page)):
        need(w in text, 'quotation on the page without a row: '+w)
    src = {r['document']: r for r in draw_card.csv.DictReader((ROOT/'sources.tsv').open(encoding='utf-8', newline=''), delimiter='\t', quoting=csv.QUOTE_NONE)}
    need({q['who says it'] for q in Q} <= set(src), 'the documents')

    if args.papers:
        P = args.papers
        for r in src.values():
            need(digest(P/r['file']) == r['sha256'], r['file'])
        T = {f: clean((P/f).read_text(encoding='utf-8')) for f in {src[q['who says it']]['file'] for q in Q}}
        sen, hou = rows(P/'wiki_senate2026.html'), rows(P/'wiki_house2026.html')

        def one(X, start, *words):
            h = [x for x in X if x.startswith(start+' ') and all(w in x for w in words)]
            need(len(h) == 1, 'row of results: '+start)
            return h[0]
        for q in Q:
            t = T[src[q['who says it']]['file']]
            need(q['exact words'] in t and q['exact words']+'zz' not in t, 'quotation: '+q['exact words'][:60])
        need(sum('Democratic gain.' in x and 'Republican' in x for x in sen) == 9 and not any('Republican gain.' in x for x in sen), 'nine flips, counted again')
        for r in S9:
            one(sen, r['state'], f"{r['winner']} (Democratic) {r['winner percent']}", r['Republican who held the seat']+' Republican', r['what happened to that Republican']+'. Democratic gain.')
        for r in C:
            if r['chamber'] == 'House' and r[TOOK]:
                x = one(hou, r['seat'], 'gain.', r['who won the seat'])
                need(('None (new seat)' in x) == (r[TOOK] == 'new seat') and (r[TOOK] == 'new seat' or ' Republican ' in x or '(R) resigned' in x), 'the House seat '+r['seat'])
        won = 0
        for r in C:
            x = one(sen if r['chamber'] == 'Senate' else hou, r['seat'], ' \u258c Y ', r['who won the seat'])
            last = x.split(' \u258c Y ')[-1]
            mine = r['candidate'].split(',')[0].lower() in last.split(' (')[0].lower()
            need(last.startswith(r['who won the seat']) and mine == (r['outcome'] == 'won'), 'who won: '+r['candidate'])
            won += mine
        need(won == n['candidates who won'] == 61, '61 winners, counted again')
        money = {r['committee']: int(r['dollars net']) for r in tsv(P/'rory_gates_2025_2026_each_gift_once.tsv') if r['committee'] != 'SUM' and r['dollars net'] != '0'}
        need(money == got, 'every receiver, again')
        need([(r['cand_id'][0], r['candidate'], r['dollars']) for r in tsv(P/'candidates_he_paid_and_results.tsv')] == [(r['chamber'][0], r['candidate'], r['dollars']) for r in C], 'every candidate, again')
        need([(r['cand_name'], r['exp_amo'], r['receipt_dat']) for r in tsv(P/'fec_lone_star_rising_all_reports_of_spending.csv', ',')] == [(r['candidate'], r['dollars'], r['report received']) for r in L], 'every line of Lone Star Rising PAC')
        seen = {}
        for r in ('2061668', '2062068', '2059497'):
            for l in (P/(r+'.fec')).read_text(encoding='latin-1').split('\n'):
                x = [v.strip() for v in l.split('\x1c')]
                if x[0].startswith('SE') and x[17] == 'G2026' and x[26] == 'O' and x[42:43] != ['X']:
                    k = (x[35], x[34], x[28], x[29])
                    seen[k] = seen.get(k, 0)+Decimal(x[20])
        two = [seen.pop(k) for k in (('FL', '27', 'Rodriguez', 'Eliott'), ('TX', '34', 'Gonzalez', 'Vicente'))]
        need(round(sum(two)) == 257038 and seen == {(r['state'], r['district'], r['last name as reported'], r['first name as reported']): Decimal(r['dollars']) for r in hmp}, 'HMP, counted again out of its reports')
        print(len(Q), 'quotations found,', len(got), 'receivers,', len(C), 'candidates and nine seats counted again.')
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
