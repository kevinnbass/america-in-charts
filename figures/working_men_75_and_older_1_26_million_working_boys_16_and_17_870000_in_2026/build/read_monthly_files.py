#!/usr/bin/env python3
"""Reads the monthly files of the Current Population Survey and counts two age groups, 16-17 and 75 and older.
  python3 build/read_monthly_files.py FOLDER OUT.tsv [PROCESSES]
FOLDER holds the files named YEARmon.gz (2000jan.gz ... 2026nov.gz), from the addresses in sources/monthly_files.tsv. Python 3 alone.
Positions of the record layouts, counted from 1: age 122-123, sex 129-130, labor force 180-181, usual hours 218-219, kind of employer 432-433,
industry group 472-473, in school last week 575-576, final weight 613-622, composite weight 846-855, the one behind the official figures."""
import gzip, io, multiprocessing, os, sys, zipfile
MON = 'jan feb mar apr may jun jul aug sep oct nov dec'.split()
COLS = ['people', 'with_a_job', 'looking_for_a_job', 'on_layoff', 'employee', 'self_employed', 'unpaid_in_family_business', 'usually_35_hours_or_more', 'in_stores', 'in_construction', 'in_farming', 'in_school', 'in_school_with_a_job', 'not_in_school', 'not_in_school_with_a_job']
def num(b):
    b = b.strip(); return int(b) if b.lstrip(b'-').isdigit() else -9
def month(path):
    name = os.path.basename(path)[:7]; y = int(name[:4])
    with open(path, 'rb') as f: raw = f.read()
    if raw[:2] == b'PK': z = zipfile.ZipFile(io.BytesIO(raw)); b = z.read(z.namelist()[0])
    else: b = gzip.decompress(raw)
    T = {(s, g): [[0] * len(COLS), [0] * len(COLS), 0, 0] for s in ('men', 'women') for g in ('16-17', '75+')}
    for l in b.split(b'\n'):
        a = num(l[121:123])
        if not (a in (16, 17) or a >= 75): continue
        lf = num(l[179:181])
        if lf < 1: continue
        young = a < 18; t = T['men' if num(l[128:130]) == 1 else 'women', '16-17' if young else '75+']
        final = max(0, num(l[612:622])); comp = max(0, num(l[845:855]))
        job = lf < 3; cow, ind, sch = num(l[431:433]), num(l[471:473]), num(l[574:576])
        new = y >= 2003  # the industry groups changed in 2003
        hit = [True, job, lf == 4, lf == 3, job and 1 <= cow <= 5, job and cow in (6, 7), job and cow == 8, job and num(l[217:219]) >= 35, job and new and ind == 22, job and new and ind == 4, job and new and ind == 1, sch == 1, sch == 1 and job, sch == 2, sch == 2 and job]
        for i, h in enumerate(hit):
            if h: t[0][i] += comp; t[1][i] += final
        t[2] += 1; t[3] += job
    return name, T
def main():
    fs = [f'{sys.argv[1]}/{y}{m}.gz' for y in range(2000, 2027) for m in MON]; fs = [f for f in fs if os.path.exists(f)]
    with multiprocessing.Pool(int(sys.argv[3]) if len(sys.argv) > 3 else 1) as p, open(sys.argv[2], 'w', encoding='utf-8') as o:
        o.write('\t'.join(['year', 'month', 'sex', 'age'] + COLS + ['people_final_weight', 'with_a_job_final_weight', 'answers', 'answers_with_a_job']) + '\n')
        for name, T in p.imap(month, fs):
            for (s, g), t in T.items():
                show = ['' if (c.startswith(('in_s', 'not_in_s')) and 'school' in c and g == '75+') or (c in COLS[8:11] and int(name[:4]) < 2003) else str(round(v / 1e4)) for c, v in zip(COLS, t[0])]
                o.write('\t'.join([name[:4], str(MON.index(name[4:]) + 1), s, g] + show + [str(round(t[1][0] / 1e4)), str(round(t[1][1] / 1e4)), str(t[2]), str(t[3])]) + '\n')
if __name__ == '__main__': main()
