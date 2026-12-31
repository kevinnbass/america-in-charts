"""count.py [--check] [--papers FOLDER] : counts the tables again and fails when a number of the page has changed. With --papers it also looks for the quoted words in the saved papers and compares their checksums."""
import csv
import hashlib
import html
import re
import subprocess
import sys
from pathlib import Path
P = Path(__file__).resolve().parent.parent
bad = []


def table(name):
    return list(csv.DictReader((P/name).open(encoding='utf-8', newline=''), delimiter='\t'))


def eq(name, got, want):
    print(('ok    ' if got == want else 'WRONG ')+f'{name}: {got}')
    if got != want:
        bad.append(name)


R = table('tables/REVIEWS.tsv')
for r in R:
    a = [int(r[k]) for k in ('studies', 'lower_or_fewer', 'no_effect', 'higher_or_more')]
    if a[0] != sum(a[1:]):
        eq('sum of '+r['question'], a[0], sum(a[1:]))
v = {(r['review'], r['question']): tuple(int(r[k]) for k in ('studies', 'lower_or_fewer', 'no_effect', 'higher_or_more')) for r in R}
ALL, PUB = 'Kholodilin 2024, all studies', 'Kholodilin 2024, published studies only'
eq('rent inside', v[ALL, 'Rent in the homes under the cap'], (65, 56, 6, 3))
eq('homes for rent', v[ALL, 'Number of homes for rent'], (16, 12, 3, 1))
eq('new homes built', v[ALL, 'New homes built'], (16, 11, 4, 1))
eq('rent without a cap', v[ALL, 'Rent in the homes without a cap'], (17, 1, 2, 14))
eq('homes for rent, published only', v[PUB, 'Number of homes for rent'], (10, 9, 1, 0))
eq('Canada, supply of every kind', v["Canada's housing agency (CMHC), studies of 1997 to 2023", 'Supply of homes of every kind'], (13, 8, 4, 1))
A = table('tables/ACTS.tsv')
eq('acts: all, for, against, unclear', (len(A), *(sum(a['mark'] == m for a in A) for m in ('for', 'against', 'unclear'))), (22, 6, 6, 10))
T = table('tables/PERMITS_ST_PAUL_MINNEAPOLIS.tsv')
for city, want in (('St. Paul', (1924, 784, -59)), ('Minneapolis', (3778, 1518, -60))):
    m = [sum(int(t['units_total']) for t in T if t['city'] == city and a <= int(t['year']) <= b)/(b-a+1) for a, b in ((2019, 2021), (2022, 2025))]
    eq('permits a year, '+city, (round(m[0]), round(m[1]), round(100*(m[1]/m[0]-1))), want)
page = (P/'README.md').read_text(encoding='utf-8')
for s in ('12 found fewer under rent control, 3 found no change and 1 found more', 'Of 65 studies on the rent of the people inside, 56', 'For 6, against 6, unclear 10'):
    eq('on the page: '+s, s in page, True)
if '--papers' in sys.argv:
    D = Path(sys.argv[sys.argv.index('--papers')+1])
    flat = lambda s: re.sub(r'[^\w%$.,]+', ' ', s).lower()
    cache = {}

    def text(f):
        if f not in cache:
            if f.endswith('.pdf'):
                t = subprocess.run(['pdftotext', str(D/f), '-'], capture_output=True, text=True, check=True).stdout
            else:
                t = html.unescape(re.sub(r'<[^>]+>', ' ', (D/f).read_text(encoding='utf-8', errors='replace')))
            cache[f] = flat(t)
        return cache[f]
    for f, q in (('ns_ipoans.pdf', 'Out of 65 studies that look at the effect on controlled rents, 56 find a negative effect'), ('ns_ipoans.pdf', 'Out of 16 studies that look at the impact on supply, 12 find a negative effect. 3 find none, and 1 finds a positive effect'), ('ns_ipoans.pdf', 'Out of 17 studies that look at the impact on uncontrolled rents, 1 finds a negative effect, 2 find none, and 14 find a positive effect'), ('ns_ipoans.pdf', 'Out of 10 studies that look at the impact on supply, 9 find a negative effect'), ('cmhc_review.pdf', 'Out of these thirteen studies, eight reported a negative impact'), ('nyc_mayor_june2026.html', 'This is a historic victory for New York City tenants'), ('nychvs2023.pdf', 'there were 996,600 rent stabilized units'), ('nychvs2023.pdf', 'down from 42,860 in 2021'), ('dmq.pdf', '15 percentage point decline in the number of renters living in treated buildings'), ('dmq.pdf', 'do not get a say in these elections'), ('dmq.pdf', 'converting existing structures to owner-occupied condominium housing'), ('dmq.pdf', 'a transfer between the future renters of San Francisco'), ('DMQOld.pdf', 'over $214 million annually and $2.9 billion present discounted value terms'), ('DMQOld.pdf', 'we find 42% of these losses are paid by future residents of San Francisco, while incumbent SF residents at the time of the law change bear the other 58%'), ('DMQOld.pdf', 'we find losses to all renters of $2.9 billion'), ('DMQOld.pdf', 'making them worse off, while incumbent residents benefit on net'), ('gsb.html', 'the total of those additional costs through 2010 was $2.9 billion'), ('truthout_freeze.html', 'lease renewals starting October 1'), ('nychvs2023.pdf', 'legislation enacted in 2019 limited the circumstances under which housing units could exit rent stabilization'), ('cache_2022.pdf', 'there was little evidence of strong impacts on the various outcome variables examined'), ('cmhc_review.pdf', 'did not find any significant change due to rent control in Palo Alto, California'), ('ineq2.html', 'causing a 5.1% city-wide rent increase'), ('diw_press_mietendeckel.html', 'um mehr als die Hälfte'), ('diw_press_mietendeckel.html', 'um rund elf Prozent gesunken'), ('repec_ifo2022.html', 'verharrt auch nach dessen Abschaffung auf diesem geringen Niveau'), ('tcd_ireland_2024.pdf', 'approximately 10% fewer rental listings/registrations and 14% more sale listings'), ('apur_paris_2025.pdf', 'aucune baisse durable du nombre d’annonces'), ('chequeado_2026.html', 'aumentó 683%'), ('chequeado_2026.html', 'cayó un 32,9%'), ('diw_dp2026.pdf', 'the most ambiguous effect of all')):
        eq(f'{f}: {q[:70]}', flat(q).strip() in text(f), True)
    for s in table('sources.tsv'):
        if hashlib.sha256((D/s['file']).read_bytes()).hexdigest() != s['sha256']:
            eq('checksum of '+s['file'], 'other', 'same')
print('ALL AS PRINTED' if not bad else f'{len(bad)} WRONG')
sys.exit(bool(bad))
