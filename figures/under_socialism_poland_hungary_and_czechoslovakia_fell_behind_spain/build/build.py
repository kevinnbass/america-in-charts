"""build.py : makes the tables and draws CARD.png from the saved sources. build.py --check : makes the tables again, compares them with tables/, counts each main number a second way."""
import hashlib, os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from data import *
def text(t): return ''.join('\t'.join(a) + '\n' for a in t)
def checks(D):
    m, o = D.m, []
    def ok(n, c, d=''): o.append((n, bool(c), d))
    four, x18, x10 = SOC[:4], D.m18, D.m10
    for n, X in (('2020 edition', m), ('2018 growth series', x18), ('2010 edition', x10)):
        ok(f'1950: four socialist countries ahead of Spain, Portugal, Greece, {n}', min(X[c][1950] for c in four) > max(X[c][1950] for c in SOUTH), f'{min(X[c][1950] for c in four):.0f} > {max(X[c][1950] for c in SOUTH):.0f}')
        ok(f'1989: all eight behind all three, {n}', max(X[c][1989] for c in SOC) < min(X[c][1989] for c in SOUTH), f'{max(X[c][1989] for c in SOC):.0f} < {min(X[c][1989] for c in SOUTH):.0f}')
    ok('other four behind all three in 1950', max(m[c][1950] for c in SOC[4:]) < min(m[c][1950] for c in SOUTH))
    s = sheets(os.path.join(SRC, 'mpd2020.xlsx'), 'GDP pc')['GDP pc']; h = s[1]; row = {int(r[0]): r for r in s[2:] if r and isinstance(r[0], float)}
    ok('same numbers in the other sheet of the file', all(abs(row[y][h.index(c)] - m[c][y]) < 1 for c in SOC + SOUTH for y in (1950, 1989, 2018)))
    ok('Poland to Spain 1950', round(100 * m['POL'][1950] / m['ESP'][1950]) == 113 and round(100 * x10['POL'][1950] / x10['ESP'][1950]) == 112, f"{m['POL'][1950]/m['ESP'][1950]:.3f}, 2010 edition {x10['POL'][1950]/x10['ESP'][1950]:.3f}")
    ok('Poland to Spain 1989 about half', abs(m['POL'][1989] / m['ESP'][1989] - .49) < .01 and abs(x10['POL'][1989] / x10['ESP'][1989] - .49) < .01, f"{m['POL'][1989]/m['ESP'][1989]:.3f}, 2010 edition {x10['POL'][1989]/x10['ESP'][1989]:.3f}; World Bank 1990 {D.ppp['POL'][1990]/D.ppp['ESP'][1990]:.3f}")
    ok('Romania sevenfold, a third of Spain in 1989', 7 < m['ROU'][1989] / m['ROU'][1950] < 7.5 and .3 < m['ROU'][1989] / m['ESP'][1989] < .35, f"{m['ROU'][1989]/m['ROU'][1950]:.2f}, {m['ROU'][1989]/m['ESP'][1989]:.3f}; 2010 edition {x10['ROU'][1989]/x10['ROU'][1950]:.2f}, {x10['ROU'][1989]/x10['ESP'][1989]:.3f}")
    ok('Czechoslovakia like Italy in 1950, Italy 1.8 times in 1989', all(abs(X['CSK'][1950] / X['ITA'][1950] - 1) < .02 and 1.75 < X['ITA'][1989] / X['CSK'][1989] < 1.85 for X in (m, x18)), f"{m['CSK'][1950]:.0f} {m['ITA'][1950]:.0f}, {m['ITA'][1989]/m['CSK'][1989]:.2f}; 2018 growth series {x18['CSK'][1950]:.0f} {x18['ITA'][1950]:.0f}, {x18['ITA'][1989]/x18['CSK'][1989]:.2f}")
    band = [c for c in 'IRL TUR AUT ITA PRT CYP GRC ESP'.split()]; g = lambda c: m[c][1989] / m[c][1950]
    ok('every market economy that began at 2,000 to 6,000 dollars grew faster than the four', all(2000 < m[c][1950] < 6000 for c in band) and min(map(g, band)) > max(map(g, four)), f'{min(map(g, band)):.2f} > {max(map(g, four)):.2f}')
    ok('Greece after 2009', D.es['EL'][2009] > D.es['EL'][1995] > D.es['EL'][2025], f"{D.es['EL'][1995]} {D.es['EL'][2009]} {D.es['EL'][2025]}")
    first = min(y for y in range(1950, 1990) if all(m[c][z] < m['ESP'][z] for z in range(y, 1990) for c in SOC if z in m[c]))
    first10 = min(y for y in range(1950, 1990) if all(x10[c][z] < x10['ESP'][z] for z in range(y, 1990) for c in SOC if z in x10[c]))
    ok('Spain ahead of all eight for good since', first <= 1973 and first10 <= 1973, f'{first}, 2010 edition {first10}')
    lo = min(range(1990, 2019), key=lambda y: m['POL'][y]); ok('Poland low', lo == 1991, f"{lo}, {100*(m['POL'][lo]/m['POL'][1989]-1):.1f}%")
    lo = min(range(1990, 2019), key=lambda y: m['SUN'][y]); back = min(y for y in range(lo, 2019) if m['SUN'][y] >= m['SUN'][1989]); ok('Soviet Union low, back', True, f"{lo}, {100*(m['SUN'][lo]/m['SUN'][1989]-1):.1f}%, back {back}; World Bank from 1990: low {min(range(1990,2026), key=lambda y: D.old_border('SUN', y))}, {100*(min(D.old_border('SUN', y) for y in range(1990,2026))/D.old_border('SUN',1990)-1):.1f}%")
    for y in (2024, 2025):
        ok(f'Poland, Hungary, Czechia, Slovakia ahead of Greece {y}, World Bank', min(D.ppp[c][y] for c in ('POL', 'HUN', 'CZE', 'SVK')) > D.ppp['GRC'][y], f"{[round(D.ppp[c][y]) for c in ('POL','HUN','CZE','SVK','GRC')]}")
        for n, X in (('Eurostat', D.es), ('Eurostat national accounts', D.es2)): ok(f'the same {y}, {n}', min(X[c][y] for c in ('PL', 'HU', 'CZ', 'SK')) > X['EL'][y], f"{[X[c][y] for c in ('PL','HU','CZ','SK','EL')]}")
    for n, X in (('Eurostat', D.es), ('Eurostat national accounts', D.es2)):
        ok(f'all eleven gained on the EU average 1995 to 2025, Greece fell, {n}', all(X[c][2025] > X[c][1995] for c in EU11) and X['EL'][2025] < X['EL'][1995], f"PL {X['PL'][1995]} {X['PL'][2025]}, EL {X['EL'][1995]} {X['EL'][2025]}, CZ {X['CZ'][2025]}, ES {X['ES'][2025]}")
    ok('first year of the Eurostat table', min(D.es['PL']) == 1995 and min(D.es2['PL']) <= 1995, f"{min(D.es['PL'])}")
    ok('World Bank list has 28, 27 richer than in 1990', len(set(LEFT28)) == 28 and sum(D.ppp[c][2025] > D.ppp[c][1990] for c in LEFT28) == 27 and D.ppp['UKR'][2025] < D.ppp['UKR'][1990])
    r = sorted((D.usd[c][2025] / D.usd[c][1990], D.wbname[c]) for c in D.real if 1990 in D.usd.get(c, {}) and 2025 in D.usd[c]); ok('largest falls since 1990', 'Venezuela' in r[1][1], f'{len(r)} countries: {[(n, round(v, 3)) for v, n in r[:3]]}')
    w, e = words()
    for q in ('twenty-eight countries', 'Soviet cars commanded a mere third of the price of'): ok('words: ' + q, q in w)
    ok('words: negative value (two columns of page 5)', all(q in w for q in ('Many firms added', 'negative value; at world prices the costs of their inputs', 'would have exceeded the value of their output', 'reason to use inputs efficiently', 'With near-complete state ownership')))
    ok('words: Franco 1975, Portugal 1974', 'overthrow of the Salazar regime in Portugal and the collapse of military rule in Greece in 1974, together with the death of General Franco of Spain in 1975' in e)
    p = lambda c, y: round(100 * m[c][y] / m['ESP'][y])
    ok('percent of Spain 1929, 1950, 1989: Poland 81 113 49, Hungary 95 114 60, Czechoslovakia 116 161 76', [p(c, y) for c in ('POL', 'HUN', 'CSK') for y in (1929, 1950, 1989)] == [81, 113, 49, 95, 114, 60, 116, 161, 76])
    ok('Spain ahead of Poland, Hungary and Czechoslovakia in 1973', m['ESP'][1973] > max(m[c][1973] for c in ('POL', 'HUN', 'CSK')), f"{m['ESP'][1973]:.0f} > {m['CSK'][1973]:.0f}")
    yr = [y for y in range(1948, 1990) if min(m[c][y] for c in four) > max(m[c][y] for c in SOUTH)]; ok('all four ahead of all three in six years', yr == [1949, 1950, 1951, 1953, 1955, 1960], yr)
    b = D.m18c; ok('2018 benchmark series: Poland, Hungary behind Spain 1950; Czechoslovakia, Soviet Union ahead of all three 1989', max(b['POL'][1950], b['HUN'][1950]) < b['ESP'][1950] and min(b['CSK'][1989], b['SUN'][1989]) > max(b[c][1989] for c in SOUTH), f"{b['CSK'][1989]:.0f} {b['SUN'][1989]:.0f} > {b['GRC'][1989]:.0f}")
    ok('Slovenia and Estonia ahead of Spain in 1989', min(m['SVN'][1989], m['EST'][1989]) > m['ESP'][1989], f"{m['SVN'][1989]:.0f} {m['EST'][1989]:.0f}")
    ok('East Germany behind Spain in 1989 and 1990', EAST[1][2] < x10['ESP'][1990] and EAST[3][2] < x10['ESP'][1989], f"{EAST[1][2]:.0f} < {x10['ESP'][1990]:.0f}, {EAST[3][2]:.0f} < {x10['ESP'][1989]:.0f}")
    ok('Yugoslavia lost its ground in the 1980s', D.rel('YUG', 1980) > D.rel('YUG', 1950) > D.rel('YUG', 1989), f"{[round(D.rel('YUG', y)) for y in (1950, 1953, 1980, 1989)]}")
    ok('Czechia and Russia ahead of Portugal and Greece in 1990, World Bank; the old states behind', min(D.ppp['CZE'][1990], D.ppp['RUS'][1990]) > max(D.ppp['PRT'][1990], D.ppp['GRC'][1990]) > max(D.old_border('CSK', 1990), D.old_border('SUN', 1990)), f"{[round(D.ppp[c][1990]) for c in ('CZE','RUS','PRT','GRC')]}, {D.old_border('CSK',1990):.0f} {D.old_border('SUN',1990):.0f}")
    ok('control: a false claim is caught', not (min(m[c][1950] for c in SOC) > max(m[c][1950] for c in SOUTH)))
    return o
if __name__ == '__main__':
    D = Data(); T = tables(D); bad = 0; os.makedirs(TAB, exist_ok=True)
    res = checks(D); T['second_count.tsv'] = [['check', 'result', 'numbers']] + [[n, 'OK' if c else 'FAILS', str(d)] for n, c, d in res]
    if '--check' in sys.argv:
        for f, t in T.items():
            same = os.path.exists(os.path.join(TAB, f)) and open(os.path.join(TAB, f)).read() == text(t); bad += not same; print('SAME ' if same else 'DIFFERS', f)
        n = 'sources/world_bank_from_plan_to_market_1996_extract.txt'; h = hashlib.sha256(open(os.path.join(H, n), 'rb').read()).hexdigest()
        same = f'{h}  {n}\n' in open(os.path.join(H, 'MANIFEST.sha256')).read(); bad += not same; print('OK   ' if same else 'FAILS', 'every word of the extract is unchanged: its sum is the one in MANIFEST.sha256')
    else:
        for f, t in T.items(): open(os.path.join(TAB, f), 'w').write(text(t))
        if '--tables' not in sys.argv:
            import card; card.draw(D)
    for n, c, d in res: print('OK   ' if c else 'FAILS', n, '|', d); bad += not c
    sys.exit(bool(bad))
