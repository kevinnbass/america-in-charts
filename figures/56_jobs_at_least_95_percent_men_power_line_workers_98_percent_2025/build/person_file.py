#!/usr/bin/env python3
"""Counts out of the Census Bureau's person file of 2024 (csv_pus.zip, 575 MB, not in this folder; needs DuckDB).
  python3 build/person_file.py FOLDER_WITH_psam_pusa.csv_AND_psam_pusb.csv   prints the rows of sources/person_file_2024_counts.tsv
Employed civilians 16 and older (ESR 1 or 2). Power line workers: OCCP 7410. Margins: the bureau's 80 replicate weights, 90 percent."""
import duckdb, sys
c = duckdb.connect(); c.execute('set threads=4'); W = ['PWGTP'] + [f'PWGTP{i}' for i in range(1, 81)]
c.execute(f"create table t as select SEX s, OCCP o, WKHP::int h, WKWN::int k, WAGP::double*ADJINC::double/1e6 pay, SCHL::int e, AGEP::int a, {','.join(f'{w}::int {w}' for w in W)} from read_csv('{sys.argv[1]}/psam_pus[ab].csv', header=true, all_varchar=true, nullstr='') where ESR in ('1','2')")
def share(num, den):
    r = c.execute('select ' + ','.join(f'sum({w}) filter({num})::double/sum({w}) filter({den})' for w in W) + ' from t').fetchone()
    return [round(100 * r[0], 2), round(164.5 * (4 / 80 * sum((x - r[0]) ** 2 for x in r[1:])) ** .5, 2)]
def median(cond): return [round(c.execute(f'with z as (select pay, sum(PWGTP) w from t where {cond} and pay>0 and h>=35 and k>=50 group by 1), y as (select pay, sum(w) over(order by pay) u, sum(w) over() n from z) select min(pay) from y where u>=n/2').fetchone()[0]), '']
L = "o='7410'"
j = c.execute("with j as (select o, sum(PWGTP) t, coalesce(sum(PWGTP) filter(s='1'),0) m from t group by o) select count(*), count(*) filter(m/t>=.95), count(*) filter((t-m)/t>=.95) from j").fetchone()
R = [['measure', 'value', 'margin_90'], ['people_in_file_power_line_workers', c.execute(f'select count(*) from t where {L}').fetchone()[0], ''],
     ['men_percent_of_power_line_workers', *share(f"{L} and s='1'", L)], ['bachelors_or_more_percent_of_power_line_workers', *share(f'{L} and e>=21', L)],
     ['usually_50_hours_or_more_percent_of_power_line_workers', *share(f'{L} and h>=50', L)], ['usually_50_hours_or_more_percent_of_all_workers', *share('h>=50', 'true')],
     ['occupations_in_file', j[0], ''], ['occupations_95_percent_men', j[1], ''], ['occupations_95_percent_women', j[2], ''],
     ['median_wage_full_time_all_year_power_line_workers', *median(L)], ['median_wage_full_time_all_year_bachelors_or_more', *median('e>=21')], ['median_wage_full_time_all_year_bachelors_or_more_25_and_older', *median('e>=21 and a>=25')], ['median_wage_full_time_all_year_bachelors_only', *median('e=21')]]
for r in R: print('\t'.join(map(str, r)))
