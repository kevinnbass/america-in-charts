#!/usr/bin/env python3
"""Counts every number of this page from sources/ and writes tables/.
  python3 build/count.py           writes the tables, then tests
  python3 build/count.py --check   writes nothing; exit 1 when one digit has changed
  python3 build/count.py --check report=FILE hearing=FILE law=FILE whitehouse=FILE
      also looks for the quotations in the documents (text made with pdftotext -layout, or the saved web page)
Python 3, standard library only."""
import csv, html, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
S, O, C, Q = tsv('shares_by_field'), tsv('first_offers_counted'), tsv('applied_and_interviewed_complete_cases'), tsv('quotations')
def words(n): return next(q['exact_words'] for q in Q if q['order'] == str(n))
def offers(job, field=None):
    r = [x for x in O if x['job'] == job and field in (None, x['field'])]; return sum(int(x['offers_to_women']) for x in r), sum(int(x['all_offers']) for x in r)
def pct(a, b): return 100 * a / b
def mean(col, n): return sum(int(r[col]) * int(r[n]) for r in C) / sum(int(r[n]) for r in C)
def tables():
    a = [['field', 'women_percent_of_phds_1999_2003', 'of_applicants', 'of_interviews', 'of_first_offers', 'first_offers_minus_applicants', 'first_offers_to_women_counted', 'all_first_offers_counted', 'percent_counted']]
    for r in S:
        w, n = offers('new professor', r['field']); a.append([r['field'], r['phds_1999_2003'], r['applied'], r['interviewed'], r['first_offer'], int(r['first_offer']) - int(r['applied']), w, n, f'{pct(w, n):.1f}'])
    w, n = offers('new professor'); a.append(['All six', '', f'{mean("new_applied", "new_jobs"):.1f}', f'{mean("new_interviewed", "new_jobs"):.1f}', '', '', w, n, f'{pct(w, n):.1f}'])
    b = [['field', 'women_percent_of_applicants', 'of_interviews', 'first_offers_to_women_counted', 'all_first_offers_counted', 'percent_counted']]
    for r in C:
        w, n = offers('tenured', r['field']); b.append([r['field'], r['tenured_applied'], r['tenured_interviewed'], w, n, f'{pct(w, n):.1f}'])
    w, n = offers('tenured'); b.append(['All six', f'{mean("tenured_applied", "tenured_jobs"):.1f}', f'{mean("tenured_interviewed", "tenured_jobs"):.1f}', w, n, f'{pct(w, n):.1f}'])
    return {'1_new_professors': a, '2_tenured_jobs': b}
def text(t): return '\n'.join('\t'.join(map(str, r)) for r in t) + '\n'
def flat(s): return re.sub(r'\s+', ' ', html.unescape(s).replace('\u2019', "'").replace('\u00ad', '')).replace('- ', '-')
def check(files):
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, t in tables().items():
        with open(f'{ROOT}/tables/{n}.tsv', encoding='utf-8') as f: ok(f'table {n}', f.read() == text(t), True)
    s = {r['field']: r for r in S}; e = s['Electrical engineering']; m = s['Mathematics']
    ok('electrical engineering, applicants and first offers', (e['applied'], e['first_offer']), ('11', '32')); ok('the men there', (100 - int(e['applied']), 100 - int(e['first_offer'])), (89, 68))
    ok('math, applicants and first offers', (m['applied'], m['first_offer']), ('20', '32'))
    ok('interviews above applicants in every field', all(int(r['interviewed']) > int(r['applied']) for r in S), True)
    ok('first offers above interviews in every field, as printed', all(int(r['first_offer']) > int(r['interviewed']) for r in S), True)
    ok('first offers above applicants in every field, printed and counted', all(min(int(r['first_offer']), pct(*offers('new professor', r['field']))) > int(r['applied']) for r in S), True)
    ok('rows of the offers add up', all(sum(int(r[k]) for k in r if k.startswith(p)) == int(r[t]) for r in O for p, t in (('w_', 'offers_to_women'), ('n_', 'all_offers'))), True)
    ok('all first offers, new professors', (*offers('new professor'), round(pct(*offers('new professor')))), (169, 583, 29)); ok('all first offers, tenured', (*offers('tenured'), round(pct(*offers('tenured')))), (33, 108, 31))
    ok('physics, counted one by one', f'{pct(*offers("new professor", "Physics")):.1f}', '17.4'); ok('quotations', len(Q), 8)
    who = {'hearing': (1, 2, 8), 'law': (3,), 'report': (4, 5, 6), 'whitehouse': (7,)}
    for k, p in files:
        with open(p, encoding='utf-8', errors='replace') as f: t = flat(f.read())
        for n in who[k]: ok(f'quotation {n} stands in the {k}', flat(words(n)) in t, True)
        if k == 'whitehouse': ok('the study in the White House report', t.count('Gender Differences at Critical Transitions'), 1); ok('interview, job offer, first offer', [len(re.findall(x, t, re.I)) for x in ('interview', 'job offer', 'first offer')], [0, 0, 0])
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' not in a:
        for n, t in tables().items():
            with open(f'{ROOT}/tables/{n}.tsv', 'w', encoding='utf-8') as f: f.write(text(t))
    sys.exit(check([x.split('=', 1) for x in a if '=' in x]))
