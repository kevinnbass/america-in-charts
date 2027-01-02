#!/usr/bin/env python3
"""Reads ONE of the government's four case files for 2025 and writes one table of sums (Python 3, nothing else needed).

python3 build/count_zip.py federal-idr-puf-2025-q4.zip OUT.tsv [MARKED.tsv]
One line of the file "QPA and Offers" = one thing fought over. QPA = the normal price. Prevailing Offer = the award.
MARKED.tsv gets every line that carries one of the four marks for a person who assists the surgeon (80, 81, 82, AS)."""
import csv, io, sys, zipfile
from collections import Counter
MARKS = {'80', '81', '82', 'AS'}
STEPS = (1, 2, 3, 5, 10, 20, 50, 100)

def cents(x):
    """Dollars as whole cents, or None where the file has no number (blanked, not reported)."""
    x = x.replace(',', '').replace('$', '').strip()
    if not x or x[0] not in '0123456789.': return None
    return round(float(x) * 100)

def rows(z, part):
    name = [n for n in z.namelist() if n.lower().endswith('.csv') and part in n.lower().replace(' ', '-')]; assert len(name) == 1, name
    r = csv.reader(io.TextIOWrapper(z.open(name[0]), encoding='utf-8-sig', newline='')); return [h.strip() for h in next(r)], r

def unit_priced(code):
    """Anesthesia (00100 to 01999) and air miles: the normal price can be the price of one unit there."""
    return (len(code) == 5 and code.isdigit() and '00100' <= code <= '01999') or code in ('A0435', 'A0436')

def offers(z, marked):
    h, r = rows(z, 'qpa-and-offers'); ix = {k: i for i, k in enumerate(h)}; Q, P, C, D = (ix[k] for k in ('QPA', 'Prevailing Offer', 'Service Code', 'Default Decision')); M = ix.get('Service Code Modifier(s)')
    t = Counter(); L = []; keep = []
    for w in r:
        t['lines'] += 1
        if marked and M is not None and {m.strip().upper() for m in w[M].split(';')} & MARKS: keep.append(w)
        q, p = cents(w[Q]), cents(w[P])
        if q is None or p is None: continue
        t['lines that show both prices'] += 1; L.append((p, q))
        if p < 10**8: t['under $1 million: awards, cents'] += p; t['under $1 million: normal price, cents'] += q
        else: t['awards of $1 million or more'] += 1
        if q > 100:
            t['compared: normal price over $1'] += 1; u = unit_priced(w[C])
            for k in STEPS: t[f'award {k} times the normal price or more'] += p >= k * q
            if not u: t['without unit-priced codes: compared'] += 1; t['without unit-priced codes: ten times or more'] += p >= 10 * q
            if w[D] == 'No': t['both sides took part: compared'] += 1; t['both sides took part: ten times or more'] += p >= 10 * q
            if q >= 5000: t['normal price $50 or more: compared'] += 1; t['normal price $50 or more: ten times or more'] += p >= 10 * q
    L.sort(); low = L[:-max(1, len(L) // 1000)]
    t['without the largest tenth of a percent: awards, cents'] = sum(p for p, q in low); t['without the largest tenth of a percent: normal price, cents'] = sum(q for p, q in low)
    if marked:
        with open(marked, 'w', newline='', encoding='utf-8') as f: csv.writer(f, delimiter='\t', lineterminator='\n').writerows([h] + sorted(keep))
    return t

def cases(z):
    """Emergency and non-emergency cases, without air ambulances. One case can have many lines and counts once."""
    h, r = rows(z, 'non-emergency'); n, o, d = (h.index(k) for k in ('Dispute Number', 'Payment Determination Outcome', 'Default Decision')); e = h.index('Certified IDR Entity') if 'Certified IDR Entity' in h else None; seen = set(); t = Counter()
    for w in r:
        if w[n] in seen: continue
        seen.add(w[n]); t['cases'] += 1
        if e is not None and w[e].startswith('Island Peer Review'):
            side = {'No': 'both sides', 'Yes': 'one side only'}.get(w[d], 'not said'); who = 'provider' if 'Provider' in w[o] else 'insurer' if 'Plan' in w[o] else 'split'
            t[f'Long Island arbiter, {side}: cases'] += 1; t[f'Long Island arbiter, {side}: won by {who}'] += 1
    return t

if __name__ == '__main__':
    z = zipfile.ZipFile(sys.argv[1]); t = offers(z, sys.argv[3] if len(sys.argv) > 3 else None); t.update(cases(z))
    with open(sys.argv[2], 'w', encoding='utf-8') as f: f.writelines(f'{k}\t{v}\n' for k, v in t.items())
    print(sys.argv[2], t['lines'], t['cases'])
