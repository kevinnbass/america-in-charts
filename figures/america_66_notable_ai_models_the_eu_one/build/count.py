"""count.py [--check] [--papers FOLDER] : counts models, laws and words again from the tables, holds the page, the limits and the card in words against them, and stops at the first number that changed. With --papers it also counts the words of every law again, the models from the saved table, and finds each quotation in its paper (needs pdftotext)."""
import argparse
import csv
import hashlib
import html
import json
import re
import subprocess
from html.parser import HTMLParser
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
EU = set('Austria Belgium Bulgaria Croatia Cyprus Czechia Denmark Estonia Finland France Germany Greece Hungary Ireland Italy Latvia Lithuania Luxembourg Malta Netherlands Poland Portugal Romania Slovakia Slovenia Spain Sweden'.split())
US = 'United States of America'
INLINE = {'span', 'a', 'i', 'b', 'em', 'strong', 'sup', 'sub', 'u'}
flat = lambda s: re.sub(r'\s+', ' ', s).strip()


class Text(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.out, self.skip = [], 0

    def handle_starttag(self, t, a):
        if t in ('script', 'style', 'head'):
            self.skip += 1
        elif t not in INLINE:
            self.out.append(' ')

    def handle_startendtag(self, t, a):
        if t not in INLINE:
            self.out.append(' ')

    def handle_endtag(self, t):
        if t in ('script', 'style', 'head'):
            self.skip -= 1
        elif t not in INLINE:
            self.out.append(' ')

    def handle_data(self, d):
        if not self.skip:
            self.out.append(d)


def text(p):
    if p.suffix == '.pdf':
        return subprocess.run(['pdftotext', '-layout', str(p), '-'], check=True, capture_output=True, text=True).stdout
    s = p.read_text(encoding='utf-8', errors='replace').lstrip('\ufeff')
    if p.suffix == '.json':
        s = json.loads(s)['docuLanguageResource']['htmlContent']
    if p.suffix in ('.json', '.xhtml', '.html', '.htm'):
        t = Text()
        t.feed(s)
        s = html.unescape(''.join(t.out))
    return s


def words(s):
    return len(re.findall(r"[A-Za-z]+(?:['\u2019\-][A-Za-z]+)*", s))


def need(ok, what):
    if not ok:
        raise SystemExit('count: FAIL '+what)


def rows(p, tab='\t'):
    with p.open(encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f, delimiter=tab))


def main():
    a = argparse.ArgumentParser()
    a.add_argument('--check', action='store_true')
    a.add_argument('--papers', type=Path)
    a = a.parse_args()
    T = ROOT/'tables'
    M, Y, E, L, W, Q = (rows(T/(n+'.tsv')) for n in ('notable_models_2016_2026', 'models_by_year', 'the_eus_80_models', 'laws_35', 'law_words_by_year', 'quotations'))
    for m in M:
        m['c'] = {c.strip() for c in m['countries'].split(',') if c.strip()}
    keys = ('america', 'european_union', 'china', 'britain', 'america_as_the_only_country', 'one_eu_country_as_the_only_country', 'eu_without_an_american_organization', 'all_models_in_the_table')
    for r in Y:
        q = [m['c'] for m in M if m['day'][:4] == r['year']]
        got = [sum(US in c for c in q), sum(bool(c & EU) for c in q), sum('China' in c for c in q), sum('United Kingdom' in c for c in q), sum(c == {US} for c in q), sum(len(c) == 1 and bool(c & EU) for c in q), sum(bool(c & EU) and US not in c for c in q), len(q)]
        need(got == [int(r[k]) for k in keys], f"models of {r['year']}: {got}")
    span = lambda k, x, y: sum(int(r[k]) for r in Y if x <= int(r['year']) <= y)
    pair = lambda x, y: tuple(span(k, x, y) for k in keys[:6])
    need(pair(2016, 2019) == (148, 29, 23, 33, 107, 5), 'models 2016 to 2019')
    need(pair(2023, 2026) == (282, 22, 129, 10, 250, 10), 'models 2023 to 2026')
    need(pair(2025, 2025) == (66, 1, 36, 1, 62, 1), 'models of 2025')
    need(pair(2016, 2026) == (589, 80, 193, 69, 469, 19), 'all models')
    need((round(148/29), round(282/22), round(107/5), round(250/10)) == (5, 13, 21, 25), 'the ratios')
    eu = [m for m in M if m['c'] & EU]
    need([(m['day'], m['model'], 'yes' if US in m['c'] else 'no') for m in eu] == [(r['day'], r['model'], r['american_organization_took_part']) for r in E], "the EU's models by name")
    need(sum(US in m['c'] for m in eu) == 55 and sum('Mistral' in m['organizations'] for m in eu) == 10, 'American organizations, Mistral')
    meta = [m for m in eu if re.search('Facebook|Meta AI', m['organizations'])]
    need(len(meta) == 33 and max(m['day'] for m in meta) < '2024', 'Meta')
    rest = lambda x, y: sum(x <= m['day'][:4] <= y for m in eu if m not in meta)
    need((rest('2016', '2019'), rest('2023', '2026')) == (14, 18), 'without Meta')
    need((span(keys[6], 2016, 2019), span(keys[6], 2023, 2026), span(keys[6], 2016, 2026)) == (9, 11, 25), 'without an American organization')
    need([m['model'] for m in eu if m['day'][:4] == '2025'] == ['Mistral OCR'], 'the one of 2025')
    need(sum(not m['c'] for m in M if m['day'][:4] == '2026') == 2, 'models without a country')
    ga = [m for m in M if m['day'][:4] == '2025' and US in m['c']]
    need((sum(m['model'].startswith('GPT-5') for m in ga), sum(m['organizations'] == 'OpenAI' for m in ga)) == (11, 22), "OpenAI's models of 2025")
    Z, F = rows(T/'all_listed_models_by_year.tsv'), rows(T/'the_eus_44_entries_of_2025.tsv')
    z = lambda k, x, y: sum(int(r[k]) for r in Z if x <= int(r['year']) <= y)
    need([(z('america', x, y), z('european_union', x, y)) for x, y in ((2016, 2019), (2023, 2026), (2025, 2025))] == [(296, 65), (1118, 178), (289, 44)], 'the longer list')
    need((len(F), sum('Mistral' in r['organizations'] for r in F), sum('Black Forest' in r['organizations'] for r in F), sum(r['on_the_notable_list'] == 'yes' for r in F)) == (44, 26, 4, 1), "the EU's 44 entries of 2025")
    need(all({c.strip() for c in r['countries'].split(',')} & EU and r['day'][:4] == '2025' for r in F) and len(F)-len({(r['model'], r['organizations']) for r in F}) == 2, 'the 44 are from the EU, two stand twice')
    n = lambda q: sum(int(r['words']) for r in q)
    b = [r for r in L if r['first_reader'] == r['second_reader'] == 'binds companies']
    first = [r for r in L if r['first_reader'] == 'binds companies']
    need(b == [r for r in L if r['both_readers_binds_companies'] == 'yes'] and len({r['number_in_the_eu_register'] for r in L}) == 35, 'the marks')
    need((len(b), n(b), len(first), n(first), n(L)) == (21, 700559, 24, 815233, 978331), f'laws and words: {len(b)}, {n(b)}, {len(first)}, {n(first)}, {n(L)}')
    code = next(int(r['words']) for r in b if r['law'].startswith('Electronic Communications'))
    need((code, n(b)-code) == (95262, 605297), 'without the telecom law')
    need(sum('frees or helps companies' in (r['first_reader'], r['second_reader']) for r in L) == 7, 'laws that free')
    add = 0
    for r in W:
        q = [x for x in b if x['day'][:4] == r['year']]
        add += n(q)
        need([len(q), n(q), add] == [int(r[k]) for k in ('laws', 'words', 'words_since_2016')], 'words of '+r['year'])
    page, limits, alt = ((ROOT/f).read_text(encoding='utf-8') for f in ('README.md', 'LIMITS.md', 'ALT.txt'))
    for r, w in zip(Y, W):
        need(f"| {r['year']} | {r['america']} | {r['european_union']} | {r['china']} | {r['britain']} |" in page and f"{r['year']} {r['america']} and {r['european_union']}" in alt, 'on the page or in ALT: '+r['year'])
    for r in L:
        need(f"[{r['law']}]({r['address']}) | {int(r['words']):,} |" in page, 'law on the page: '+r['law'])
    for s in ('about 700,000 words', '**193**', '575,075', '148, the EU 29', '282 to 22', '107 to 5, then 250 to 10', '62 to 1', 'In 55 of the', 'from 33 models in 2016 to 2019 to 10', 'has 44 entries', '26 of them from Mistral', 'four from Black Forest', 'America has 289', '6.6 to 1', '296 to 65', '1,118 to 178', '4.6 to 1, then 6.3 to 1', '11 of them are kinds'):
        need(s in page, 'on the page: '+s)
    for s in ('Seven of the 35', 'about 815,000', '605,297', '723,607', '563,001', 'has 25: 9 from', 'and 11 from', '33 of the 80', '14 from 2016 to 2019 and 18 from', 'about 329,000 words', 'has 44 entries', '289 from America'):
        need(s in limits, 'in the limits: '+s)
    for link in re.findall(r'\]\((?!https?:)([^)#]+)\)', page):
        need((ROOT/link).is_file(), 'local link '+link)
    S = rows(ROOT/'sources.tsv')
    if a.papers:
        for r in S:
            need(hashlib.sha256((a.papers/r['file']).read_bytes()).hexdigest() == r['sha256'], 'paper '+r['file'])
        space = art = 0
        for r in L:
            s = text(a.papers/f"law_{r['number_in_the_eu_register']}.xhtml")
            need(words(s) == int(r['words']), 'words of '+r['law'])
            space += sum(1 for w in s.split() if re.search(r'\w', w)) if r in b else 0
            art += words(s[s.index('HAVE ADOPTED THIS'):s.index('Done at')]) if r in b else 0
        need(space == 723607, f'words by spaces: {space}')
        need(round(art, -3) == 329000, f'words of the articles: {art}')
        csv.field_size_limit(10**9)
        al = [(r, {c.strip() for c in r['Country (of organization)'].split(',')}) for r in rows(a.papers/'epoch_all_ai_models_20261231.csv', ',')]
        for r in Z:
            q = [c for x, c in al if x['Publication date'][:4] == r['year']]
            need([sum(US in c for c in q), sum(bool(c & EU) for c in q), sum('China' in c for c in q), len(q)] == [int(r[k]) for k in ('america', 'european_union', 'china', 'all_entries')], 'the longer list, '+r['year'])
        need(sorted((x['Publication date'], flat(x['Model'])) for x, c in al if x['Publication date'][:4] == '2025' and c & EU) == sorted((r['day'], r['model']) for r in F), 'the 44 by name')
        s = text(a.papers/'war_and_peace_pg2600.txt')
        s = s[s.index('\n', s.index('*** START')):s.index('*** END')]
        need((words(s), sum(1 for w in s.split() if re.search(r'\w', w))) == (575075, 563001), 'War and Peace')
        R = sorted((r['Publication date'], flat(r['Model']), flat(r['Country (of organization)'])) for r in rows(a.papers/'epoch_notable_ai_models_20261231.csv', ',') if r['Publication date'][:4] >= '2016')
        need(R == sorted((m['day'], m['model'], m['countries']) for m in M), "Epoch AI's table")
        for r in Q:
            need(flat(r['words']) in flat(text(a.papers/r['file'])), 'quotation: '+r['words'][:60])
    m = ROOT/'MANIFEST.sha256'
    for x in m.read_text().splitlines() if m.is_file() else ():
        h, f = x.split('  ')
        need(hashlib.sha256((ROOT/f).read_bytes()).hexdigest() == h, 'manifest: '+f)
    print(f'models {len(M)}, laws {len(b)} of {len(L)}, words {n(b)}, quotations {len(Q)}, papers {len(S) if a.papers else "by checksum only with --papers"}')
    print('count: PASS')


if __name__ == '__main__':
    main()
