#!/usr/bin/env python3
"""Makes sources/cook_groups.tsv from the whole official file (Python 3 alone).
  python3 build/from_county_file.py FILE.csv
FILE.csv: https://datacatalog.cookcountyil.gov/resource/tg8v-tm6u.csv?$limit=1000000
One line of the county's file is one sentenced charge. One defendant in one case (case_participant_id) is counted once."""
import collections, csv, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ORDER = {'X': 0, '1': 1, '2': 2, '3': 3, '4': 4}   # felony classes, gravest first; murder (class M) is left out
GUILTY = re.compile(r'(Plea of Guilty|Finding Guilty|Verdict Guilty)', re.I)
FIRST = ('Original Sentencing',); LATER = FIRST + ('Probation Violation Sentencing', 'Amended/Corrected Sentencing', 'Resentenced', 'Remanded Sentencing')
def title(r): return re.sub(r'[^A-Z0-9]+', ' ', r['disposition_charged_offense_title'].upper().replace('?', '').replace("'", '')).strip()
def section(r): return r['disposition_charged_act'].strip() + '/' + re.sub(r'[^0-9A-Z.\-].*', '', r['disposition_charged_section'].upper())
def count(rows, phases=FIRST, flagged=False, name=title, single=False):
    by = collections.defaultdict(list)
    for r in rows:
        if r['sentence_phase'] in phases and '2011' <= r['sentence_date'][:4] <= '2024' and r['gender'] in ('Male', 'Female') and GUILTY.match(r['charge_disposition']): by[r['case_participant_id']].append(r)
    G = collections.Counter()
    for v in by.values():
        if any(r['disposition_charged_class'] == 'M' for r in v): continue
        if single and len({r['charge_id'] for r in v}) > 1: continue
        if flagged: v = [r for r in v if r['primary_charge'] == 'true']
        f = sorted((r for r in v if r['disposition_charged_class'] in ORDER), key=lambda r: (ORDER[r['disposition_charged_class']], r['primary_charge'] != 'true', int(r['charge_count'] or 999), r['charge_id'], r['charge_version_id']))
        if f: G[name(f[0]), f[0]['disposition_charged_class'], f[0]['gender'], min(r['sentence_date'][:4] for r in v), any(r['sentence_type'] == 'Prison' for r in v)] += 1
    return G
def main(path):
    with open(path, encoding='utf-8', newline='') as f: rows = list(csv.DictReader(f))
    R = {'main': {}, 'county_flag_for_gravest_charge': {'flagged': True}, 'by_section_of_law': {'name': section}, 'later_sentences_too': {'phases': LATER}, 'one_charge_only': {'single': True}}
    with open(f'{ROOT}/sources/cook_groups.tsv', 'w', encoding='utf-8') as o:
        o.write('way\tcharge\tclass\tsex\tyear\tdefendants\tto_prison\n')
        for w, k in R.items():
            T = collections.defaultdict(lambda: [0, 0])
            for (c, l, s, y, p), n in count(rows, **k).items():
                t = T[c, l, s, y if w == 'main' else '2011-2024']; t[0] += n; t[1] += n * p
            for (c, l, s, y), t in sorted(T.items()): o.write('\t'.join(map(str, (w, c, l, s, y, *t))) + '\n')
if __name__ == '__main__': main(sys.argv[1])
