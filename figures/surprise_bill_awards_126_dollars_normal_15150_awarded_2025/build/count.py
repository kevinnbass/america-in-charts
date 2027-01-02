#!/usr/bin/env python3
"""Writes the tables out of sources/ (Python 3, nothing else needed). --check counts again and stops if one character differs.

sources/assistant_lines_q4_2025.tsv: every line of the government's file that carries a mark for an assistant.
sources/quarter_1.tsv to quarter_4.tsv: the sums of the four whole files, made by build/count_zip.py."""
import csv, os, re, sys
from collections import Counter
from statistics import median
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CARD = ['19318', '63047', '49650', '47562', '27447', '44970']
# Plain words for the codes, ours. Codes without words stand in the table with their number.
WORDS = {'47562': 'gallbladder removal', '44970': 'appendix removal', '49650': 'hernia repair (groin, by scope)', '19318': 'breast reduction', '63047': 'back surgery (decompression)', '27447': 'knee replacement', '59514': 'C-section', '47563': 'gallbladder removal with X-ray', '58662': 'pelvic surgery by scope', '43775': 'stomach sleeve', '22853': 'spine cage', '63030': 'disc operation', '27130': 'hip replacement', '58571': 'womb removal by scope'}

def num(x): return float(x) if re.fullmatch(r'\d+(\.\d+)?', x) else None
def usd(x): return f'{x:.2f}'

def assistants():
    with open(f'{ROOT}/sources/assistant_lines_q4_2025.tsv', encoding='utf-8', newline='') as f: R = list(csv.DictReader(f, delimiter='\t'))
    surg = [r for r in R if re.fullmatch(r'\d{5}', r['Service Code']) and '10004' <= r['Service Code'] <= '69990']
    return R, surg, [dict(r, q=num(r['QPA']), p=num(r['Prevailing Offer'])) for r in surg if num(r['QPA']) is not None and num(r['Prevailing Offer']) is not None]

def quarters():
    out = []
    for n in '1234':
        with open(f'{ROOT}/sources/quarter_{n}.tsv', encoding='utf-8') as f: out.append({k: int(v) for k, v in (l.rstrip('\n').split('\t') for l in f)})
    return out

def count():
    R, surg, P = assistants(); Q = quarters(); S = Counter()
    for q in Q: S.update(q)
    won = lambda v: sum(r['Offer Selected from Provider or Issuer'].startswith('In Favor of Provider') for r in v); ny = lambda v: sum(r['Geographical Region'].startswith('New York') for r in v); dflt = lambda v: sum(r['Default Decision'] == 'Yes' for r in v)
    line = lambda name, code, v: [name, code, str(len(v)), usd(median(r['q'] for r in v)), usd(median(r['p'] for r in v)), usd(max(r['p'] for r in v)), str(won(v)), str(dflt(v)), str(ny(v))]
    by = {}
    for r in P: by.setdefault(r['Service Code'], []).append(r)
    ops = [['operation', 'code', 'cases', 'middle_normal_price', 'middle_award', 'highest_award', 'won_by_provider', 'insurer_or_provider_did_not_take_part', 'new_york_area']]
    ops += [line(WORDS.get(c, ''), c, by[c]) for c in CARD] + [line(WORDS.get(c, ''), c, v) for c, v in sorted(by.items(), key=lambda x: (-len(x[1]), x[0])) if len(v) >= 10 and c not in CARD]
    heard = [r for r in P if r['Default Decision'] == 'No']
    every = [['group', 'code', *ops[0][2:]], line('all marked assistants with both prices', 'all', P), line('the same, both sides took part', 'all', heard)] + [line(f'{WORDS[c]}, both sides took part', c, [r for r in heard if r['Service Code'] == c]) for c in CARD]
    every += [['lines with an assistant mark in the whole file', '', str(len(R))] + [''] * 6, ['of these surgery (codes 10004 to 69990)', '', str(len(surg))] + [''] * 6]
    n = S['compared: normal price over $1']; K = (1, 2, 3, 5, 10, 20, 50, 100); c = [n] + [S[f'award {k} times the normal price or more'] for k in K]
    names = ['less than the normal price', '1 to under 2 times', '2 to under 3 times', '3 to under 5 times', '5 to under 10 times', '10 to under 20 times', '20 to under 50 times', '50 to under 100 times', '100 times or more']
    mult = [['award_against_normal_price', 'lines', 'percent']] + [[a, str(x - y), f'{100 * (x - y) / n:.2f}'] for a, x, y in zip(names, c, c[1:] + [0])] + [['all compared', str(n), '100.00'], ['ten times or more', str(c[5]), f'{100 * c[5] / n:.2f}']]
    for t in ('without unit-priced codes', 'both sides took part', 'normal price $50 or more'): a, b = S[f'{t}: ten times or more'], S[f'{t}: compared']; mult.append([f'ten times or more, {t} ({b} lines)', str(a), f'{100 * a / b:.2f}'])
    year = [['what', 'q1', 'q2', 'q3', 'q4', 'year_2025']]; row = lambda w, f, g=str: year.append([w] + [g(f(q)) for q in Q] + [g(f(S))]); b = lambda x: f'{x / 1e11:.3f}'
    row('lines', lambda q: q['lines']); row('lines that show both prices', lambda q: q['lines that show both prices']); row('awards of $1 million or more, left out of the next three rows', lambda q: q['awards of $1 million or more'])
    for t in ('under $1 million', 'without the largest tenth of a percent'):
        A, B = f'{t}: awards, cents', f'{t}: normal price, cents'
        row(f'{t}: awards, billion dollars', lambda q: q[A], b); row(f'{t}: normal price, billion dollars', lambda q: q[B], b); row(f'{t}: on top of the normal price, billion dollars', lambda q: q[A] - q[B], b)
    row('cases, without air ambulances', lambda q: q['cases'])
    arb = [['taking_part', 'cases', 'won_by_doctors_or_hospitals', 'won_by_insurers', 'split']] + [[t] + [str(S[f'Long Island arbiter, {t}: {x}']) for x in ('cases', 'won by provider', 'won by insurer', 'won by split')] for t in ('both sides', 'one side only', 'not said')]
    return {'operations.tsv': ops, 'assistants.tsv': every, 'multiples.tsv': mult, 'year.tsv': year, 'long_island_arbiter.tsv': arb}

if __name__ == '__main__':
    bad = 0
    for name, rows in count().items():
        text = ''.join('\t'.join(r) + '\n' for r in rows); path = f'{ROOT}/tables/{name}'
        if '--check' in sys.argv:
            same = open(path, encoding='utf-8').read() == text; bad += not same; print('ok  ' if same else 'DIFFERS', name)
        else: open(path, 'w', encoding='utf-8').write(text); print('written', name)
    sys.exit(1 if bad else 0)
