#!/usr/bin/env python3
"""Takes the two cheapest silver plans of every county out of the official price file (needs openpyxl; about two minutes).
  python3 build/extract.py individual_market_medical.xlsx > sources/two_cheapest_silver_plans_2027.tsv
The workbook is in https://data.healthcare.gov/datafile/py2027/individual_market_medical.zip
"Cheapest" goes by the part of the premium for essential health benefits, as the tax rules say. Alaska and Hawaii stay out: they have their own poverty lines."""
import collections, sys
from decimal import Decimal as D
def money(s): return D(str(s).replace('$', '').replace(',', '').strip())
def rows(path):
    import openpyxl
    it = openpyxl.load_workbook(path, read_only=True)['Individual_Market_Medical'].iter_rows(values_only=True); next(it)
    head = [str(h or '').strip() for h in next(it)]
    for r in it: yield dict(zip(head, r))
def pick(rs):
    by = collections.defaultdict(dict)
    for r in rs:
        r = {k.strip(): v for k, v in r.items() if k}
        if r['Metal Level'] != 'Silver' or r['State Code'] in ('AK', 'HI'): continue
        share = D(str(r['EHB Percent of Total Premium'] or '100%').strip().rstrip('%'))
        by[r['State Code'], str(r['FIPS County Code']), r['County Name']][r['Plan ID (Standard Component)']] = (money(r['Premium Couple 60']), share)
    yield ('state', 'fips', 'county', 'cheapest_plan', 'cheapest_monthly', 'cheapest_essential_percent', 'second_plan', 'second_monthly', 'second_essential_percent')
    for k in sorted(by):
        two = sorted(by[k].items(), key=lambda p: (p[1][0] * p[1][1], p[0]))[:2]
        yield k + tuple(x for plan, (m, s) in two for x in (plan, f'{m:.2f}', str(s)))
if __name__ == '__main__':
    for r in pick(rows(sys.argv[1])): print('\t'.join(r))
