#!/usr/bin/env python3
"""Callbacks for made-up applicants with and without children (Correll, Benard and Paik 2007).
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again and compares with the tables and with the numbers of the page; exit 1 on any difference"""
from kit import rows, main
C = {r['applicant']: (int(r['called_back']), int(r['jobs'])) for r in rows('callbacks.tsv')}; S = {r['applicant']: (float(r['percent_recommended_for_hire']), int(r['pay_recommended_dollars'])) for r in rows('students.tsv')}
pct = lambda k: 100 * C[k][0] / C[k][1]; M, W, F, N = C
def tables(): return {'1_callbacks_and_students.tsv': [['applicant', 'jobs', 'called_back', 'percent_called_back', 'students_would_hire_percent', 'students_recommended_pay']] + [[k, v[1], v[0], f'{pct(k):.1f}', S[k][0], S[k][1]] for k, v in C.items()]}
def check(ok):
    ok('called back', [v[0] for v in C.values()], [10, 21, 16, 9]); ok('jobs', [v[1] for v in C.values()], [320, 320, 318, 318]); ok('percent', [f'{pct(k):.1f}' for k in C], ['3.1', '6.6', '5.0', '2.8']); ok('women without children against mothers, times', round(pct(W) / pct(M), 1), 2.1)
    ok('applications and jobs', (2 * (320 + 318), 320 + 318), (1276, 638)); ok('students, pay, mothers against other women', S[M][1] - S[W][1], -11000); ok('students, pay, fathers against other men', S[F][1] - S[N][1], 6000)
if __name__ == '__main__': main(tables, check)
