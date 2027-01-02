#!/usr/bin/env python3
"""Makes tables/*.tsv from sources/ and tests the numbers of the post.
  python3 build/count.py           writes the tables, then tests
  python3 build/count.py --check   writes nothing; exit 1 when something has changed
Python 3, standard library only."""
import csv, os, re, sys
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
GR, BI, PAS, CO = tsv('sources/grant_titles'), tsv('sources/bill_titles'), {r['key']: r for r in tsv('sources/passages')}, tsv('sources/courses')
def has(w, t): return bool(re.search(rf'\b{w}s?\b', t, re.I))
def words(k): return PAS[k]['exact_words']
girls = [r for r in GR if has('girl', r['title'])]; boys = [r for r in GR if has('boy', r['title'])]
both = [r for r in boys if r in girls]; viol = [r for r in boys if r['men_and_boys_against_violence'] == 'yes']
b_boys = [r for r in BI if has('boy', r['title'])]; b_girls = [r for r in BI if has('girl', r['title'])]; sci = [r for r in BI if r['science_bill_for_girls'] == 'yes']
abroad = [r for r in girls if r['office_works_abroad'] == 'yes']; school = [r for r in girls if r['school_or_science'] == 'yes']
def lines(rows): return '\n'.join('\t'.join(map(str, r)) for r in rows) + '\n'
def tables():
    c = [['what', 'number'], ['grant notices, March 22, 2004 to August 6, 2026', 83337], ['girl or girls in the title', len(girls)], ['boy or boys in the title', len(boys)], ['both words in the title', len(both)],
         ['boys in the title: men and boys against violence', len(viol)], ['girls in the title: from an office that works abroad', len(abroad)], ['girls in the title: school or science named in the title', len(school)], ['the same, from an office at home', len([r for r in school if r not in abroad])],
         ['bills and resolutions, January 1993 to June 18, 2026', 219181], ['girl or girls in the title of a bill or resolution', len(b_girls)], ['boy or boys in the title of a bill or resolution', len(b_boys)], ['bills since 1999 to bring girls into science and math', len(sci)]]
    g = [['posted', 'number', 'office', 'title', 'girls', 'boys', 'men_and_boys_against_violence', 'school_or_science']] + [[r['posted'], r['number'], r['office'], r['title'], 'yes' if r in girls else 'no', 'yes' if r in boys else 'no', r['men_and_boys_against_violence'], r['school_or_science']] for r in GR]
    b = [['congress', 'kind', 'number', 'introduced', 'party', 'title', 'why_listed']] + [[r['congress'], r['kind'], r['number'], r['introduced'], r['party'], r['title'], w] for L, w in ((b_boys, 'boys in the title'), (sci, 'girls and science')) for r in L]
    p = [['key', 'place', 'exact_words']] + [[r['key'], r['place'], r['exact_words']] for r in PAS.values()]
    return {'counts': lines(c), 'grants_with_girls_or_boys': lines(g), 'bills': lines(b), 'passages': lines(p), 'courses_percent_of_graduates': lines([list(CO[0])] + [list(r.values()) for r in CO])}
def check():
    bad = []
    def ok(what, got, want): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, t in tables().items():
        with open(f'{ROOT}/tables/{n}.tsv', encoding='utf-8') as f: ok(f'table {n}', f.read() == t, True)
    ok('notices listed', len({r['offer'] for r in GR}), 96); ok('girls', len(girls), 86); ok('boys', len(boys), 16); ok('both', len(both), 6); ok('abroad', len(abroad), 48); ok('girls and school or science, all and at home', (len(school), len([r for r in school if r not in abroad])), (14, 0)); ok('against violence', len(viol), 14)
    ok('boys in the title and school or science', [r['title'] for r in boys if r['school_or_science'] == 'yes'], [])
    ok('bills with boys', len(b_boys), 89); ok('bills with girls', len(b_girls), 303); ok('science bills for girls', len(sci), 19); ok('first of them', min(r['introduced'] for r in sci), '1999-06-29')
    ok('bills with boys and reading', [r['title'] for r in b_boys if re.search(r'\b(read|reading|literacy|writing)\b', r['title'], re.I)], [])
    ok('the sentence of 1994 and 2002', words('law_courses') == words('law_courses_1994'), True)
    for c, want in (('Biology', True), ('Chemistry', True), ('Physics', False)):
        r = next(x for x in CO if x['course'] == c); ok(f'{c} 1998: girls ahead', float(r['1998_girls']) > float(r['1998_boys']), want)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' not in sys.argv[1:]:
        for n, t in tables().items():
            with open(f'{ROOT}/tables/{n}.tsv', 'w', encoding='utf-8') as f: f.write(t)
    sys.exit(check())
