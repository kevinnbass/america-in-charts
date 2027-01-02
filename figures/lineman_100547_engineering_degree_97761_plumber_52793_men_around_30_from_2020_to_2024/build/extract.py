#!/usr/bin/env python3
"""Cuts the Census Bureau's person file of 2020-2024 down to the small files in sources/ (needs duckdb and numpy).
  python3 build/extract.py FOLDER_WITH_THE_FOUR_CSV_FILES OUTPUT_FOLDER
The four files psam_pusa.csv to psam_pusd.csv come out of csv_pus.zip, address in sources.tsv. About 10 GB unpacked."""
import gzip, sys
import duckdb, numpy as np
src, out = sys.argv[1:3]
REP = ','.join(f'PWGTP{i}' for i in range(1, 81))
c = duckdb.connect(); c.execute('set threads=8')
n = lambda k: f'try_cast({k} as int)'
c.execute(f"""create table p as select {n('SEX')} s, {n('SCHL')} e, {n('AGEP')} a, {n('WKHP')} h, {n('WKWN')} wk, {n('ESR')} esr, OCCP o, FOD1P f, {n('PWGTP')} w, {n('PERNP')} raw, {n('ADJINC')} adj,
  {n('PERNP')} * ({n('ADJINC')} / 1e6) p, {','.join(n(f'PWGTP{i}') + f' r{i}' for i in range(1, 81))}
  from read_csv('{src}/psam_pus[abcd].csv', header=true, all_varchar=true) where {n('OCCP')} in (7410, 6442, 6355) or ({n('AGEP')} between 18 and 62 and {n('PERNP')} > 0 and {n('WKHP')} >= 35 and {n('WKWN')} >= 50)""")
NO, FULL = 'e <= 20', 'p > 0 and h >= 35 and wk >= 50'   # schooling up to a two-year degree; full time all year
job = lambda s, o: f"s = {s} and {NO} and o = '{o}'"
G = {'lineman': job(1, 7410), 'mechanical_engineering_degree': "s = 1 and e = 21 and f = '2414'", 'any_engineering_degree': "s = 1 and e = 21 and f between '2400' and '2499'", 'bachelors': 's = 1 and e = 21', 'bachelors_or_higher': 's = 1 and e >= 21',
     'electrician': job(1, 6355), 'plumber': job(1, 6442), 'high_school_only': 's = 1 and e in (16, 17)', 'welder': job(1, 8140), 'carpenter': job(1, 6230), 'roofer': job(1, 6515), 'heating_and_air_mechanic': job(1, 7315), 'truck_driver': job(1, 9130),
     'elevator_mechanic': job(1, 6700), 'firefighter': job(1, 3740), 'software_developer_no_bachelors': job(1, 1021), 'nurse_woman': job(2, 3255), 'bachelors_woman': 's = 2 and e = 21', 'high_school_only_woman': 's = 2 and e in (16, 17)'}
YEAR = {1222017: 2020, 1193241: 2021, 1117193: 2022, 1049470: 2023, 1015250: 2024}   # the Bureau's price factor names the year
def write(name, head, rows):
    with open(f'{out}/{name}', 'wb') as f, gzip.GzipFile('', mode='wb', fileobj=f, mtime=0, compresslevel=9) as g: g.write(('\n'.join('\t'.join(map(str, r)) for r in [head] + rows) + '\n').encode())
write('men_and_women_28_to_32_full_time.tsv.gz', ['group', 'year', 'usual_hours', 'earnings_as_printed', 'people_asked', 'weight'],
      [(k, YEAR[r[0]], *r[1:]) for k, q in G.items() for r in c.execute(f"select adj, case when h < 45 then '35-44' when h < 50 then '45-49' else '50+' end x, raw, count(*), sum(w) from p where a between 28 and 32 and {FULL} and {q} group by 1, 2, 3 order by cast(adj as varchar), 2, 3").fetchall()])
write('men_by_age_full_time.tsv.gz', ['age', 'group', 'earnings_2024_dollars', 'people_asked', 'weight'],
      [(f'{lo}-{lo + 4}', k, *r) for lo in range(18, 63, 5) for k in ('lineman', 'any_engineering_degree', 'bachelors', 'plumber') for r in c.execute(f'select cast(round(p) as int), count(*), sum(w) from p where a between {lo} and {lo + 4} and {FULL} and {G[k]} group by 1 order by 1').fetchall()])
with open(f'{out}/all_workers.tsv', 'w') as f:
    f.write('job\tpeople_asked\tworkers_yearly_average_2020_2024\n')
    for k, o in (('linemen', 7410), ('plumbers', 6442), ('electricians', 6355)): f.write('\t'.join(map(str, (k, *c.execute(f"select count(*), sum(w) from p where o = '{o}' and esr in (1, 2, 4, 5)").fetchone()))) + '\n')
def median(v, w): return float(v[np.searchsorted(np.cumsum(w), w.sum() / 2)])
with open(f'{out}/replicate_medians_28_to_32.tsv', 'w') as f:
    f.write('group\tusual_hours\tmedian\t' + '\t'.join(f'r{i}' for i in range(1, 81)) + '\n')
    for k, q in G.items():
        for name, hours in (('all', 'true'), ('35-44', 'h < 45')):
            x = c.execute(f"select p, w, {','.join(f'r{i}' for i in range(1, 81))} from p where a between 28 and 32 and {FULL} and {q} and {hours} order by p").fetchnumpy(); v = np.asarray(x['p'], float)
            f.write('\t'.join([k, name] + [f'{median(v, np.asarray(x[i], float)):.0f}' for i in ['w'] + [f'r{i}' for i in range(1, 81)]]) + '\n')
