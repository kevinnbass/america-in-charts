#!/usr/bin/env python3
"""Reads the two audits again: python3 -IB build/read_audits.py INDIANA.pdf COLORADO.pdf OUT_FOLDER
Writes OUT_FOLDER/appendix_d.tsv, every mark and every dollar of Appendix D of both reports, one row a record, and stops
if a sentence of sources/passages.tsv does not stand on its page. Needs pdftotext (poppler). Addresses and checksums: sources.tsv."""
import csv, html, re, subprocess, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
MARKS = ['documentation', 'credentials', 'diagnosis_or_referral', 'not_fully_described', 'nontherapy_time', 'activities_or_care', 'group_activities']
ORDER = {'Indiana': MARKS, 'Colorado': MARKS[:4] + ['activities_or_care', 'nontherapy_time', 'group_activities']}      # the order of the columns in each report
FIRST = {'Indiana': 37, 'Colorado': 42}                                                                                # first page of Appendix D in the file, four pages each
MONEY = ['in_order_dollars', 'improper_dollars', 'potentially_improper_dollars']
def text(*a): return subprocess.run(['pdftotext', *a, '-'], check=True, capture_output=True, text=True).stdout
def words(pdf, n): return [(html.unescape(m[5]), *map(float, m.groups()[:4])) for m in re.finditer(r'<word xMin="([\d.-]+)" yMin="([\d.-]+)" xMax="([\d.-]+)" yMax="([\d.-]+)">(.*?)</word>', text('-bbox', '-f', str(n), '-l', str(n), pdf))]
def columns(v, gap):
    """the middles of the columns: places that lie closer together than gap belong to one"""
    v = sorted(v); g = [[v[0]]]
    for x in v[1:]: g[-1].append(x) if x - g[-1][-1] < gap else g.append([x])
    return [sum(k) / len(k) for k in g]
def near(cols, x): return min(range(len(cols)), key=lambda i: abs(cols[i] - x))
def appendix(state, pdf):
    out = {}
    for page in range(FIRST[state], FIRST[state] + 4):
        ws = words(pdf, page); x = [w for w in ws if w[0].lower() == 'x']; col = columns([(w[1] + w[3]) / 2 for w in x], 12); assert len(col) == 7, (state, page, col)
        recs = []                                                                                                      # the lines that begin with a number and an amount: the records
        for w in ws:
            line = [v for v in ws if abs((v[2] + v[4]) / 2 - (w[2] + w[4]) / 2) < 5]; paid = [v for v in line if w[3] < v[1] < col[0] and re.fullmatch(r'\$?[\d,]{5,}', v[0])]
            if re.fullmatch(r'\d{1,3}', w[0]) and len(paid) == 1 and w[3] <= paid[0][1]: recs.append((w, paid, line))
        cash = [v for _, _, line in recs for v in line if re.fullmatch(r'\$?\d{1,3}(,\d{3})*', v[0]) and v[1] > col[-1]]; right = columns([v[3] for v in cash], 12); assert len(right) == 3, (state, page, right)
        for w, paid, line in recs:
            k = int(w[0]); assert k not in out, (state, k)
            r = dict(state=state, record=k, pdf_page=page, paid_dollars=int(re.sub(r'\D', '', paid[0][0]))); r.update({m: 0 for m in MARKS}); r.update({m: 0 for m in MONEY})
            for v in line:
                if v in x: r[ORDER[state][near(col, (v[1] + v[3]) / 2)]] = 1
                elif v in cash: r[MONEY[near(right, v[3])]] = int(re.sub(r'\D', '', v[0]))
            out[k] = r
    assert sorted(out) == list(range(1, 101)), (state, len(out)); return [out[k] for k in sorted(out)]
def flat(s):
    for a, b in (('’', "'"), ('‘', "'"), ('“', '"'), ('”', '"')): s = s.replace(a, b)
    return re.sub(r'\s+', '', s)
def main(indiana, colorado, folder):
    pdf = {'Indiana': indiana, 'Colorado': colorado}; rows = [r for s in pdf for r in appendix(s, pdf[s])]
    with open(Path(folder) / 'appendix_d.tsv', 'w', newline='', encoding='utf-8') as f: w = csv.DictWriter(f, rows[0], delimiter='\t', lineterminator='\n'); w.writeheader(); w.writerows(rows)
    P = list(csv.DictReader(open(ROOT / 'sources/passages.tsv', encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE))
    for p in P: assert flat(p['words']) in flat(text('-f', p['pdf_page'], '-l', p['pdf_page'], pdf[p['report']])) or flat(p['words']) in flat(text('-layout', '-f', p['pdf_page'], '-l', p['pdf_page'], pdf[p['report']])), ('not on its page', p['key'], p['report'])
    print(f'{len(rows)} records of Appendix D, {len(P)} passages on their pages')
if __name__ == '__main__': sys.exit(main(*sys.argv[1:]) if len(sys.argv) == 4 else __doc__)
