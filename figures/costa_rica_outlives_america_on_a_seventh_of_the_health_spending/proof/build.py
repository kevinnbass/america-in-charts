#!/usr/bin/env python3
"""python3 proof/build.py --check   counts every number of the post and the card again from the saved files (standard library only)
python3 proof/build.py           makes the tables in proof/ and out/CARD.png anew (needs Pillow)"""
import re, sys
from pathlib import Path
sys.dont_write_bytecode = True; H = Path(__file__).resolve().parent; sys.path.insert(0, str(H))
import counts as M
from counts import NAME, L, T, S, V, F, Y, life, spend, at65
def check():
    ok = []
    def t(what, got, want=True): ok.append(got == want); print('ok  ' if got == want else 'FAIL', what, got, '' if got == want else f'| expected {want}')
    d = lambda v: f'${v:,.0f}'; us, cr, fr = (spend(c) for c in ('USA', 'CRI', 'FRA')); cents = [round(c) for c in M.CENTS]; n = len(M.longer()); v = lambda c: V[c, 'In-person', 2023]
    text = (H.parent / 'out/1_TEXT__post_this.txt').read_text(encoding='utf-8').split('\nReferences')[0]
    # 1. every sentence of the post with a number in it, written out from the files; afterwards no digit may be left
    for s in (f'America spent {d(us)} a person in {Y}.', f'Costa Rica spent {d(cr)},', f'has both numbers for {len(M.OTHERS)} other countries.', f'In {n} of them people live longer than we do.', 'who makes it to 65, the age', 'In 1980 she had',
              f'Today {len(M.AHEAD24)} of them do better', f'{cents[0]} cents goes to treatment', f'from the pharmacy are {cents[1]} cents.', f"went {v('USA')} times in 2023. The average French person went {v('FRA')} times",
              f'In {Y} Medicare, Medicaid and the other government programs alone spent {d(M.GOV(Y))} per American', f'France spent {d(fr)} a person on everything'):
        t(f'in the post: "{s}"', s in text); text = text.replace(s, '')
    t('no other number in the post', re.findall(r'\d[\d,.]*', re.sub(r'\[[\d,]+\]', '', text)), [])
    # 2. what the post says in words
    t('almost two years longer in Costa Rica', round(life('CRI') - life('USA'), 1), 1.9); t('a seventh as much', round(us / cr, 1), 7.2)
    t('every one of the countries that live longer pays less', all(spend(c) < us for c in M.longer())); print('     the dearest of them:', max((spend(c), NAME[c]) for c in M.longer()))
    t('women at 65 in 1980, America and France', (at65('USA', 1980), at65('FRA', 1980)), (18.3, 18.2)); t('better than America in 1980', [NAME[c] for c in M.AHEAD80], ['Canada', 'Iceland']); t('countries with a number for 1980', len(M.W80), 36)
    t('almost three years more for the French woman today', round(at65('FRA', Y) - at65('USA', Y), 1), 2.8); t('France spends half as much', round(fr / us, 2), 0.5); t('fewer visits than the French', v('USA') < v('FRA'))
    t('American programs spend enough for all of France', M.GOV(Y) >= fr); t('and we pay for a second one: the rest, too, is about as much', round((us - M.GOV(Y)) / fr, 2), 0.99)
    # 3. the card
    b = {c: M.path(c)[0][0] for c in M.BOTH}; t('countries on the card', len(M.BOTH), 44); t('the three labels', [(life(c), round(spend(c))) for c in ('CRI', 'FRA', 'USA')], [(80.9, 2058), (83.0, 7433), (79.0, 14823)]); t('first year of the lines, and of Costa Rica', (min(b.values()), b['CRI']), (1970, 2011))
    t('estimated or provisional in 2024', sorted({NAME[c] for k in ('life', 'spending') for c in M.BOTH if M.MARK[k, c, Y] in ('Estimated value', 'Provisional value')}), ['Australia', 'Finland', 'Japan', 'New Zealand', 'Norway', 'United Kingdom'])
    t('the card is the one of the post', (H.parent / 'CARD.png').read_bytes() == (H.parent / 'out/CARD.png').read_bytes()) if (H.parent / 'CARD.png').is_file() else None
    # 4. the smaller files that the post links to say the same as the long ones
    R1 = {x['REF_AREA']: float(x['OBS_VALUE']) for x in M.rows('ref1_totals_2024.csv') if x['OBS_VALUE']}; t('totals of 2024: both files agree in every country', R1 == {c: s for (c, y, p), s in T.items() if (y, p) == (Y, 'V')})
    t('purposes: both files agree', all(F[x['REF_AREA'], x['FUNCTION'], Y] == float(x['OBS_VALUE']) for x in M.rows('ref4_purpose_2024.csv'))); t('programs: both files agree', round(sum(float(x['OBS_VALUE']) for x in M.rows('ref6_payer_2024.csv')), 3), round(M.GOV(Y), 3))
    for c in ('USA', 'FRA'): t(f'{NAME[c]}: the purposes add up to the whole', abs(sum(M.part(c, ks) for _, ks in M.PARTS) - spend(c)) < 1)
    # 5. the numbers of the limits
    t('programs and all of France in 2023', (round(M.GOV(2023)), round(spend('FRA', 2023))), (7119, 7165)); t('private insurance that the OECD calls compulsory', round(S['HF122', Y]), 4837)
    t('in prices of 2020: against France, against Costa Rica', (round(T['USA', Y, 'Q'] / T['FRA', Y, 'Q'], 1), round(T['USA', Y, 'Q'] / T['CRI', Y, 'Q'], 1)), (2.1, 7.7)); t('treatment without the French ancillary services', round(100 * (F['USA', 'HC1HC2', Y] - F['FRA', 'HC1HC2', Y]) / M.GAP), 83)
    t('of the 36 countries, with a number for 2024 too', sum(at65(c, Y) is not None for c in M.W80), 33); t('visits: Costa Rica, France with video', (v('CRI'), V['FRA', 'Total', 2023]), (2.2, 5.5)); t('America and Costa Rica, women at 65, 2024', (at65('USA', Y), at65('CRI', Y)), (20.8, 22.2)); t('break in the Costa Rican spending', M.MARK['spending', 'CRI', 2018], 'Time series break')
    # 6. a second source, the World Bank
    le, pp, gov = M.wb('wb_SP.DYN.LE00.IN.json'), M.wb('wb_SH.XPD.CHEX.PP.CD.json'), M.wb('wb_SH.XPD.GHED.PP.CD.json'); w = {c for c in M.OTHERS if le[c, Y] > le['USA', Y]}
    t('World Bank: the same countries live longer, and Croatia', (sorted(NAME[c] for c in w - set(M.longer())), set(M.longer()) - w), (['Croatia'], set())); t('World Bank: Costa Rica and America in 2024', (round(le['CRI', Y], 1), round(le['USA', Y], 1)), (81.0, 78.9)); t('World Bank: times the Costa Rican spending in 2023', round(pp['USA', 2023] / pp['CRI', 2023], 1), 7.0)
    t('World Bank: Costa Rica in 2019 and 2021; OECD 2021', (round(le['CRI', 2019], 1), round(le['CRI', 2021], 2), life('CRI', 2021)), (80.3, 78.05, 80.8)); t('World Bank: American government spending and all of France in 2023', (round(gov['USA', 2023]), round(pp['FRA', 2023])), (7269, 6719))
    t('Costa Rica ahead in every year from 1990 to 2024, OECD and World Bank', all(life('CRI', y) > life('USA', y) and le['CRI', y] > le['USA', y] for y in range(1990, Y + 1)))
    # 7. the tables on this page, and controls that must fail
    t('the tables are the ones that the files give', all((H / k).read_text(encoding='utf-8') == s for k, s in M.tables().items()))
    D = dict(L); D['CRI', 'Y0', '_T', Y] = 78.0; t('control: a wrong year for Costa Rica changes the count', len(M.longer(D)) != n); t('control: a wrong number is no sentence of the post', f'America spent {d(us + 1)} a person' not in (H.parent / 'out/1_TEXT__post_this.txt').read_text(encoding='utf-8'))
    print(f'{sum(ok)} of {len(ok)}'); return 0 if all(ok) else 1
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    for k, s in M.tables().items(): (H / k).write_text(s, encoding='utf-8')
    import draw; draw.card(H.parent / 'out/CARD.png')
