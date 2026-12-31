"""count.py [--check] [--papers FOLDER] : counts tables/WHOLE.tsv again and stops when a number of the page has changed. With --papers it also looks for the quoted words in the saved papers."""
import csv
import html
import re
import subprocess
import sys
from pathlib import Path
P = Path(__file__).resolve().parent.parent
rows = list(csv.DictReader((P/'tables'/'WHOLE.tsv').open(encoding='utf-8', newline=''), delimiter='\t'))
bad = []


def eq(name, got, want):
    print(('ok    ' if got == want else 'WRONG ')+f'{name}: {got}')
    if got != want:
        bad.append(name)


live = [r for r in rows if r['mark'] != 'not counted']
S = {k: [r for r in live if r['rank'] == k] for k in ('head', 'below')}
paid = lambda r, k: r[k] == 'paid'
both = lambda r: paid(r, 'first_reader') and paid(r, 'second_reader')
one = lambda r: paid(r, 'first_reader') or paid(r, 'second_reader')
eq('failures counted', len({r['failure'] for r in rows}), 30)
eq('failures without a count', len(list(csv.DictReader((P/'tables'/'FAILURES_WITHOUT_A_COUNT.tsv').open(encoding='utf-8'), delimiter='\t'))), 11)
for k, w in (('head', (44, 9, 12, 9, 10)), ('below', (63, 36, 43, 39, 4))):
    s = S[k]
    eq(f'{k}: rows, both readers, either reader, settled, rose', (len(s), sum(map(both, s)), sum(map(one, s)), sum(r['mark'] == 'paid' for r in s), sum(r['mark'] == 'rose' for r in s)), w)
eq('persons among the heads', len({r['name'] for r in S['head']}), 40)
eq('below: only censured', sum(r['how'] == 'censured' for r in S['below']), 4)
eq('below: both readers, without the censured', sum(both(r) and r['how'] != 'censured' for r in S['below']), 32)
top = [r for r in S['head'] if r['failure'] in ('September 11', 'Financial collapse')]
eq('Sept. 11 and the crash: heads, paid by either reader, rose', (len(top), sum(map(one, top)), sum(r['mark'] == 'rose' for r in top)), (9, 0, 3))
eq('heads not counted', sum(r['mark'] == 'not counted' for r in rows), 9)
eq('failures with somebody in the count', len({r['failure'] for r in live}), 29)
eq('heads who left without being paid or open', sum(r['mark'] == 'left' for r in S['head']), 14)
q = list(csv.DictReader((P/'tables'/'DIFFERENCES.tsv').open(encoding='utf-8'), delimiter='\t'))
eq('rows on which the readers differ, heads not counted', (sum(r['mark'] != 'not counted' for r in q), sum(r['mark'] == 'not counted' for r in q)), (sum(r['first_reader'] != r['second_reader'] for r in live), 9))
eq('of these, heads and below', tuple(sum(r['first_reader'] != r['second_reader'] for r in S[k]) for k in S), (9, 14))
for k in ('yes', 'no'):
    s = {q: [r for r in S[q] if r['killed_or_over_1_billion'] == k] for q in S}
    eq(f'killed or over $1 billion {k}: heads paid, below paid (both readers)', tuple((sum(map(both, s[q])), len(s[q])) for q in ('head', 'below')), {'yes': ((5, 30), (21, 40)), 'no': ((4, 14), (15, 23))}[k])
u = list(csv.DictReader((P/'tables'/'ONE_RULE.tsv').open(encoding='utf-8', newline=''), delimiter='\t'))
eq('one rule: same rows and marks as the whole table', sorted((r['row'], r['rank'], r['first_reader'], r['second_reader'], r['mark']) for r in u) == sorted((r['row'], r['rank'], r['first_reader'], r['second_reader'], r['mark']) for r in live), True)
for k, w in (('head', (12, 4, 4, 15)), ('below', (31, 20, 23, 49))):
    s = [r for r in u if r['rank'] == k and r['faulted_by_a_report'] == 'yes']
    t = [r for r in u if r['rank'] == k and r['faulted_by_a_report_blind_reader'] == 'yes']
    eq(f'one rule, {k}: blind reader, both', (len(t), sum(map(both, t)), len([r for r in t if r in s]), sum(both(r) for r in t if r in s)), {'head': (19, 5, 12, 4), 'below': (35, 20, 27, 18)}[k])
    eq(f'one rule, {k}: faulted by a report, of these paid by both readers, settled; with the open ones', (len(s), sum(map(both, s)), sum(r['mark'] == 'paid' for r in s), sum(r['rank'] == k and r['faulted_by_a_report'] != 'no' for r in u)), w)
if '--papers' in sys.argv:
    D = Path(sys.argv[sys.argv.index('--papers')+1])
    for f, q in (('light.pdf', '41 failure stories in the news between 2001 and mid-2014'), ('r_911.pdf', 'Our aim has not been to assign individual blame'), ('tenet_resign_wh.html', 'resigning for personal reasons'), ('tenet_medal.html', "nation's highest civil award"), ('vote_cia.html', 'YEAs 78'), ('r_fcic.pdf', 'The sentries were not at their posts'), ('r_fcic.pdf', 'now treasury secretary'), ('vote_fed.html', 'for a term of four years'), ('fed_faq.html', 'is an agency of the federal government'), ('fed_faq.html', 'each is separately incorporated'), ('light.pdf', 'inside a West Virginia mine'), ('light.pdf', 'collapsed inside a Utah mine'), ('geithner_treas.html', '75th Secretary of the Treasury from January 26, 2009'), ('sasc.pdf', 'was not simply the result of a few soldiers acting on their own'), ('sasc.pdf', 'conveyed the message that physical pressures and degradation were appropriate'), ('fema_pbs.html', 'resigned amid criticism over the federal response'), ('va_dcpd.pdf', 'offered me his own resignation'), ('rumsfeld_wh.html', 'has been a superb leader'), ('graner.pdf', 'confinement for ten years'), ('graner.pdf', 'the detainee was knocked unconscious'), ('tenet_medal.html', 'one of the first to recognize and address the growing threat to America from radical terrorist networks'), ('rumsfeld_offer_pbs.html', 'Rumsfeld did offer his resignation, but the president refused to accept it'), ('hearing_us_attorneys.html', 'Gonzales bears primary responsibility'), ('sasc.pdf', 'Rumsfeld signed a memo rescinding authority for the techniques'), ('sasc.pdf', 'was a direct cause of detainee abuse there'), ('nasa_st.html', 'were all removed from their positions')):
        p = D/f
        if f.endswith('.pdf'):
            t = subprocess.run(['pdftotext', '-layout', *(['-l', '40'] if f != 'light.pdf' else []), str(p), '-'], capture_output=True, text=True).stdout
        else:
            t = html.unescape(re.sub(r'<[^>]+>', ' ', p.read_text(errors='replace')))
        t = re.sub(r'\s+', ' ', t).replace('\u2019', "'")
        eq(f'{f}: "{q}"', q in t, True)
print('ALL AS PRINTED' if not bad else 'CHANGED: '+', '.join(bad))
sys.exit(bool(bad))
