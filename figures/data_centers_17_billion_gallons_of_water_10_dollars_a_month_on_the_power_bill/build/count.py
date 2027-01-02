#!/usr/bin/env python3
"""Data centers, question by question: every number of this page.
  python3 build/count.py           writes tables/*.tsv from sources/papers.tsv
  python3 build/count.py --check   makes the tables again, compares them and tests the numbers of README.md
Needs nothing but Python."""
import os, sys
sys.dont_write_bytecode = True
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); GAL = 3.785411784
read = lambda p: open(f'{ROOT}/{p}', encoding='utf-8').read()
P = {r.split('\t')[0]: float(r.split('\t')[1]) for r in read('sources/papers.tsv').split('\n')[1:] if r}
site = P['water_on_site_2023'] / GAL; plants = P['water_power_plants_2023'] / GAL; both = site + plants; day = P['withdrawals_three_uses']
WATER = [("Data centers, in their own buildings, 2023", site), ("Data centers with their power plants, 2023", both), ("Leaks in American homes, a year", P['home_leaks']), ("Water used outdoors at American homes, a year", P['home_outdoor'] * 365)]
def tables():
    w = [['what', 'billion_gallons_a_year']] + [[a, f'{b:.1f}'] for a, b in WATER]
    a = [['what', 'number'],
         ['hours in which America draws the water used in the buildings', f'{24 * site / day:.2f}'], ['the same, fresh water only', f"{24 * site / P['withdrawals_three_uses_fresh']:.2f}"], ['the same, all uses of 2015', f"{24 * site / P['withdrawals_all_2015']:.2f}"],
         ['hours in which America draws the water with power plants', f'{24 * both / day:.1f}'], ['the same, fresh water only', f"{24 * both / P['withdrawals_three_uses_fresh']:.1f}"],
         ['hours in which American crops use up the water used in the buildings', f"{24 * site / P['crop_irrigation_used_up']:.1f}"], ['days in which American crops use up the water with power plants', f"{both / P['crop_irrigation_used_up']:.1f}"],
         ['power plants counted by liters per kilowatt-hour, billion gallons', f"{P['power_2023'] * P['water_per_kwh'] / GAL:.1f}"],
         ['home leaks for each gallon of data centers with power plants', f"{P['home_leaks'] / both:.1f}"],
         ['dollars added to 1,000 kilowatt-hours at wholesale', f"{P['pjm_with'] - P['pjm_without']:.2f}"], ['percent added', f"{100 * (P['pjm_with'] / P['pjm_without'] - 1):.1f}"],
         ['percent of sites in Virginia with noise that neighbors call a problem', f"{100 * P['noise_sites'] / P['sites']:.0f}"],
         ['acres of farmland in Virginia for each acre of data centers', f"{P['farmland_virginia'] / P['land_sites']:.0f}"], ["acres of American farmland for each acre of data centers, a think tank's higher estimate", f"{P['farmland_us'] / P['land_us_high']:.0f}"],
         ['percent change of the tax rate on homes in Loudoun County, 2016 to 2026', f"{100 * (P['loudoun_rate_2026'] / P['loudoun_rate_2016'] - 1):.1f}"],
         ['percent of local governments with secrecy agreements', f"{100 * P['nda_signed'] / P['nda_all']:.0f}"]]
    return {'1_water.tsv': w, '2_every_answer.tsv': a}
text = lambda t: '\n'.join('\t'.join(r) for r in t) + '\n'
def check():
    bad = [n for n, t in tables().items() if read(f'tables/{n}') != text(t)]; m = read('README.md')
    for s in (f'{site:.1f} billion', f'{both:.0f} billion', f"${P['pjm_with'] - P['pjm_without']:.2f}", f"${P['pjm_without']:.2f}", f"${P['pjm_with']:.2f}", f"{P['land_sites']:,.0f} acres", f"{P['farmland_virginia'] / 1e6:.1f} million acres", f"{P['share_2024']}%", f"{P['share_2030']}%", f"{P['share_2030_low']}% to {P['share_2030_high']}%", f"${P['loudoun_rate_2016']}", f"${P['loudoun_rate_2026']}", f"{P['nda_signed']:.0f} of {P['nda_all']:.0f}", f"{24 * site / day:.1f} hours", f"{24 * both / day:.0f} hours", f"{both / P['crop_irrigation_used_up']:.0f} days", f"{P['dalles_2024']} million"):
        if s not in m: bad.append(f'README.md lacks {s}')
    print('ok, every table and number' if not bad else 'FAULT ' + '; '.join(bad)); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    for n, t in tables().items(): open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8').write(text(t))
