"""python3 make.py            builds tables/*.tsv and the three cards (PNG, 3000 px wide) from build/source
python3 make.py --check    computes every table again, compares it with the saved ones, and tests every number of the cards and the text
Needs: Python 3, matplotlib."""
import csv, collections, os, sys; sys.dont_write_bytecode = True
H = os.path.dirname(os.path.abspath(__file__)); S = H + '/source/'; T = H + '/../tables/'; OUT = H + '/../'
AGES = ['10-14', '15-19', '20-24', '25-29', '30-34', '35-39', '40-44', '45+']

def rates():
    """births per 1,000 women by age group: 1940-2018, 2019-2024, 2025 (all NCHS)"""
    R = collections.defaultdict(dict)
    for r in csv.DictReader(open(S + 'yt7u-eiyg.csv')):
        a = r['age_group'][:5]; R[int(r['year'])]['45+' if a == '45-49' else a] = float(r['birth_rate'])
    for r in csv.DictReader(open(S + 'daba-4vfq.csv')):
        a = r['subgroup'].replace(' years', ''); a = '45+' if a == '45-54' else a
        if r['group'] == 'Maternal age group' and a in AGES and int(r['time_period']) >= 2019:
            R[int(r['time_period'])][a] = float(r['estimate'])
    for r in csv.DictReader(open(S + 'uy5v_natality.csv')):
        a = r['indicator'].replace(' years', '')
        if r['natality_topic'] == 'Age-specific Birth Rates' and r['time_period'] == '12-month period' and r['year_and_month'][:7] == '2025-12':
            R[2025][a] = float(r['rate'])
    assert sorted(R) == list(range(1940, 2026)) and all(set(R[y]) == set(AGES) for y in R)
    return R

def records():
    """births counted from the birth records: C[year][age], F[year][age] = first children"""
    C = collections.defaultdict(collections.Counter); F = collections.defaultdict(collections.Counter)
    for r in csv.DictReader(open(S + 'record_counts.tsv'), delimiter='\t'):
        C[int(r['year'])][int(r['age_of_mother'])] += int(r['births'])
        if r['first_child'] == 'yes': F[int(r['year'])][int(r['age_of_mother'])] += int(r['births'])
    return C, F

def women():
    """women by single year of age on July 1 (Census Bureau)"""
    P = collections.defaultdict(dict)
    for y in (1957, 1970, 1977):
        for r in csv.reader(open(S + f'pe-11-{y}.csv', encoding='latin1')):
            if len(r) > 3 and r[0].strip().isdigit(): P[y][int(r[0])] = int(r[3].replace(',', ''))
    for r in csv.DictReader(open(S + 'nc-est2025-agesex-res.csv')):
        if r['SEX'] == '2' and int(r['AGE']) < 100:
            for y in range(2020, 2026): P[y][int(r['AGE'])] = int(r[f'POPESTIMATE{y}'])
    return P

def shares():
    s = collections.defaultdict(dict)
    for r in csv.DictReader(open(S + 'isx2-c2ii.csv')): s[int(r['year'])][r['age_group'][:5]] = float(r['percentage_of_birth'])
    return s

g5 = lambda d, a: sum(d.get(i, 0) for i in range(a, a + 5))

def tables():
    R, (C, F), P, s = rates(), records(), women(), shares()
    t = {}
    t['1_rates_by_age_1940_2025'] = [['year'] + AGES + ['children_per_woman']] + [[y] + [R[y][a] for a in AGES] + [f'{5*sum(R[y].values())/1000:.2f}'] for y in sorted(R)]
    order = lambda y: sorted(AGES[1:7], key=lambda a: -R[y][a])
    t['2_rank_of_each_age_1940_2025'] = [['year'] + AGES[1:7]] + [[y] + [order(y).index(a) + 1 for a in AGES[1:7]] for y in sorted(R)]
    t['3_rates_by_single_year_1970_2025'] = [['age', 'births_1970', 'women_1970', 'rate_1970', 'births_2025', 'women_2025', 'rate_2025']] + [
        [a, C[1970][a], P[1970][a], f'{1000*C[1970][a]/P[1970][a]:.1f}', C[2025][a], P[2025][a], f'{1000*C[2025][a]/P[2025][a]:.1f}'] for a in range(15, 50)]
    t['4_babies_20_24_and_35_39'] = [['year', 'share_20_24', 'share_35_39', 'babies_at_20_24_per_baby_at_35_39', 'babies_20_24', 'babies_35_39']] + \
        [[y, f"{100*s[y]['20-24']:.2f}", f"{100*s[y]['35-39']:.2f}", f"{s[y]['20-24']/s[y]['35-39']:.2f}", '', ''] for y in sorted(s) if y < 2019] + \
        [[y, f'{100*g5(C[y],20)/sum(C[y].values()):.2f}', f'{100*g5(C[y],35)/sum(C[y].values()):.2f}', f'{g5(C[y],20)/g5(C[y],35):.2f}', g5(C[y], 20), g5(C[y], 35)] for y in range(2019, 2026)]
    t['5_first_babies_1970_2025'] = [['year', 'first_babies', 'mean_age', 'percent_mother_under_25', 'percent_mother_30_or_older']] + [
        [y, sum(F[y].values()), f'{sum(a*n for a,n in F[y].items())/sum(F[y].values()):.1f}', f'{100*sum(n for a,n in F[y].items() if a<25)/sum(F[y].values()):.1f}',
         f'{100*sum(n for a,n in F[y].items() if a>=30)/sum(F[y].values()):.1f}'] for y in (1970, 2025)]
    t['6_second_count_2020_2025'] = [['year', 'women_20_24', 'women_35_39', 'own_rate_20_24', 'own_rate_35_39', 'NCHS_rate_20_24', 'NCHS_rate_35_39']] + [
        [y, g5(P[y], 20), g5(P[y], 35), f'{1000*g5(C[y],20)/g5(P[y],20):.1f}', f'{1000*g5(C[y],35)/g5(P[y],35):.1f}', R[y]['20-24'], R[y]['35-39']] for y in range(2020, 2026)]
    d = lambda a: R[2025][a] - R[1970][a]
    t['7_children_per_woman_lost_and_gained_1970_2025'] = [['ages', 'rate_1970', 'rate_2025', 'children_per_woman']] + [[a, R[1970][a], R[2025][a], f'{5*d(a)/1000:+.3f}'] for a in AGES] + [
        ['under 30', '', '', f'{5*sum(map(d,AGES[:4]))/1000:+.3f}'], ['30 and older', '', '', f'{5*sum(map(d,AGES[4:]))/1000:+.3f}']]
    t['8_states_2024'] = [['state', 'rate_20_24', 'rate_35_39', 'late_thirties_ahead_by']] + [[k, a, b, f'{b-a:+.1f}'] for k, (a, b) in sorted(states().items(), key=lambda x: x[1][0]-x[1][1])]
    return t

# ---------------------------------------------------------------- the look (one table)
PAPER, INK, INK2, MUTED, LINE, PANEL, ACC, ACCT = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#eeebe2', '#c96442', '#9a3e20'
W = 3000
def start(h, kicker, title, sub):
    import matplotlib; matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    from matplotlib.font_manager import FontProperties as FP
    fig = plt.figure(figsize=(W/100, h/100), dpi=100, facecolor=PAPER); fig.words = []
    fonts = {k: FP(fname=f'{H}/fonts/{v}') for k, v in dict(serif='Newsreader-650.ttf', r='Inter-Regular.otf', s='Inter-SemiBold.otf', b='Inter-Bold.otf').items()}
    def tx(x, y, s, px, f='r', c=INK, ax=None, **k):
        assert px >= 70, s
        p = fonts[f].copy(); p.set_size(px*.72)
        t = ax.text(x, y, s, fontproperties=p, color=c, **k) if ax else fig.text(x/W, 1-y/h, s, fontproperties=p, color=c, va=k.pop('va', 'top'), **k)
        fig.words.append(t); return t
    def rule(y): fig.add_artist(plt.Line2D([135/W, 1-135/W], [1-y/h]*2, color=LINE, lw=3))
    tx(135, 105, kicker, 70, 's', MUTED); rule(215)
    tx(128, 265, title, 182, 'serif', linespacing=1.0)
    tx(135, 715, sub, 86, 'r', INK2)
    def axes(x0, y0, x1, y1):
        ax = fig.add_axes([x0/W, 1-y1/h, (x1-x0)/W, (y1-y0)/h]); ax.set_facecolor('none')
        for q in ax.spines.values(): q.set_visible(False)
        ax.tick_params(length=0, labelbottom=False, labelleft=False); return ax
    def foot(bold, small, y):
        rule(y); tx(135, y+45, bold, 74, 's', INK2); line, k = '', 0
        for w in small.split() + [None]:                      # breaks the small line at the margin by its measured width
            if w is not None:
                q = tx(0, 0, (line+' '+w).strip(), 70); wide = q.get_window_extent(fig.canvas.get_renderer()).width; q.remove(); fig.words.pop()
            if w is None or wide > W-270: tx(135, y+150+k*94, line, 70, 'r', MUTED); line = w; k += 1
            else: line = (line+' '+w).strip()
    def save(name):
        r = fig.canvas.get_renderer(); B = [(t.get_text(), t.get_window_extent(r)) for t in fig.words]
        for i, (s, b) in enumerate(B):
            assert b.x0 >= 90 and b.x1 <= W-90 and b.y0 >= 60 and b.y1 <= h-60, ('outside the margin', name, s, b)
            for s2, b2 in B[i+1:]: assert not (b.x0 < b2.x1-4 and b2.x0 < b.x1-4 and b.y0 < b2.y1-14 and b2.y0 < b.y1-14), ('two texts touch', name, s, s2)
        fig.savefig(OUT + name, facecolor=PAPER)
    return fig, tx, axes, foot, save

def card1(R):
    fig, tx, axes, foot, save = start(3600, 'UNITED STATES, 1940 TO 2025', 'Women now have more babies\nin their late 30s than early 20s', 'Births a year per 1,000 women of that age')
    Y = sorted(R); a, b = [R[y]['20-24'] for y in Y], [R[y]['35-39'] for y in Y]
    ax = axes(300, 930, 2330, 2920); ax.set_xlim(1940, 2025); ax.set_ylim(0, 275)
    for v in (0, 50, 100, 150, 200, 250):
        ax.axhline(v, color=LINE if v else INK2, lw=3, zorder=0); tx(1938, v, str(v), 76, 'r', MUTED, ax, ha='right', va='center')
    for v in (1940, 1960, 1980, 2000, 2025): tx(v, -7, str(v), 76, 'r', MUTED, ax, ha='center', va='top')
    ax.plot(Y, a, color=INK2, lw=13, solid_capstyle='round', clip_on=False, zorder=3); ax.plot(Y, b, color=ACC, lw=16, solid_capstyle='round', clip_on=False, zorder=4)
    tx(1973.5, 142, 'Ages 20 to 24', 108, 'b', INK2, ax, va='center'); tx(1957, 265, '261 in 1957', 84, 's', INK2, ax, ha='center', va='bottom')
    tx(1941, 20, 'Ages 35 to 39', 98, 'b', ACCT, ax, va='center')
    ax.plot([2025], [a[-1]], 'o', ms=24, color=INK2, clip_on=False, zorder=5); ax.plot([2025], [b[-1]], 'o', ms=27, color=ACC, clip_on=False, zorder=6)
    tx(2027.2, 66, '55.2', 150, 'serif', ACCT, ax, va='center'); tx(2027.2, 83, 'late 30s', 80, 's', ACCT, ax, va='center')
    tx(2027.2, 43, '52.3', 150, 'serif', INK2, ax, va='center'); tx(2027.2, 27, 'early 20s', 80, 's', INK2, ax, va='center')
    p = axes(1480, 960, 2865, 1690); p.set_facecolor(PANEL); p.set_xlim(2012.0, 2027.9); p.set_ylim(38, 90)   # the last ten years close up
    q = [y for y in Y if y >= 2015]
    p.plot(q, [R[y]['20-24'] for y in q], color=INK2, lw=13, solid_capstyle='round'); p.plot(q, [R[y]['35-39'] for y in q], color=ACC, lw=16, solid_capstyle='round')
    tx(2012.5, 85.5, 'The last ten years, close up', 80, 's', INK2, p, va='center')
    tx(2014.6, 76.8, '76.8', 80, 'b', INK2, p, ha='right', va='center'); tx(2014.6, 51.8, '51.8', 80, 'b', ACCT, p, ha='right', va='center')
    tx(2025.4, 57.4, '55.2', 80, 'b', ACCT, p, va='center'); tx(2025.4, 50.4, '52.3', 80, 'b', INK2, p, va='center')
    tx(2015, 40, '2015', 72, 'r', MUTED, p, ha='center', va='bottom'); tx(2025, 40, '2025', 72, 'r', MUTED, p, ha='center', va='bottom')
    foot('In 2025: 641,300 babies at ages 35 to 39, and 586,771 at 20 to 24.', 'Source: CDC, National Center for Health Statistics, births by age of mother. The 2025 rates use new Census counts of women. On those, the lines cross in 2024.', 3110)
    save('card_1_two_lines.png')

def card2(t4):
    fig, tx, axes, foot, save = start(3600, 'UNITED STATES, 1933 TO 2025', 'Young moms led late-30s moms\n9 to 1. Now they trail.', 'Babies born to women 20-24 for every one born to women 35-39')
    Y = [r[0] for r in t4[1:]]; v = [float(r[3]) for r in t4[1:]]
    ax = axes(230, 930, 2860, 2900); ax.set_xlim(1932.3, 2025.7); ax.set_ylim(0, 10.6)
    ax.bar(Y, v, width=.74, color=[ACC if x < 1 else INK2 for x in v], lw=0, zorder=2)
    for k in (2, 4, 6, 8): ax.axhline(k, color=LINE, lw=3, zorder=0); tx(1931.2, k, str(k), 76, 'r', MUTED, ax, ha='right', va='center')
    ax.axhline(1, color=ACC, lw=7, zorder=3); ax.axhline(0, color=INK2, lw=3)
    for k in (1933, 1950, 1977, 2000, 2025): tx(k if k < 2025 else 2025.7, -.25, str(k), 76, 'r', MUTED, ax, ha={1933: 'left', 2025: 'right'}.get(k, 'center'), va='top')
    tx(1977, 9.62, '9.5 in 1977', 100, 'b', INK2, ax, ha='center', va='bottom'); tx(1932.6, 4.45, '2.8 in 1933', 84, 's', INK2, ax, ha='left', va='bottom'); ax.plot([1933, 1933], [2.95, 4.35], color=INK2, lw=4)
    tx(2025.7, 5.15, '0.9', 210, 'serif', ACCT, ax, ha='right', va='center'); tx(2025.7, 4.35, 'in 2025', 84, 's', ACCT, ax, ha='right', va='center')
    tx(2025.7, 3.35, 'Under the red line:\nmore babies to\nthe late 30s', 74, 's', ACCT, ax, ha='right', va='center', linespacing=1.15)
    ax.plot([2024.5, 2024.5], [1.25, 2.55], color=ACC, lw=6, solid_capstyle='butt')
    foot('In 2025: 586,771 babies at ages 20 to 24, and 641,300 at 35 to 39.', 'Source: CDC, National Center for Health Statistics, births by age of mother, 1933 to 2018. For 2019 to 2025, CDC birth records, counted by age of mother.', 3110)
    save('card_2_every_year.png')

GRID = '''AK.........ME
.........VTNH
WAIDMTNDMNILWIMINYRIMA
ORNVWYSDIAINOHPANJCT.
CAUTCONEMOKYWVVAMDDE.
.AZNMKSARTNNCSCDC..
...OKLAMSALGA...
HI..TX....FL..'''
NAMES = dict(x.split('=') for x in 'AL=Alabama,AK=Alaska,AZ=Arizona,AR=Arkansas,CA=California,CO=Colorado,CT=Connecticut,DE=Delaware,DC=District of Columbia,FL=Florida,GA=Georgia,HI=Hawaii,ID=Idaho,IL=Illinois,IN=Indiana,IA=Iowa,KS=Kansas,KY=Kentucky,LA=Louisiana,ME=Maine,MD=Maryland,MA=Massachusetts,MI=Michigan,MN=Minnesota,MS=Mississippi,MO=Missouri,MT=Montana,NE=Nebraska,NV=Nevada,NH=New Hampshire,NJ=New Jersey,NM=New Mexico,NY=New York,NC=North Carolina,ND=North Dakota,OH=Ohio,OK=Oklahoma,OR=Oregon,PA=Pennsylvania,RI=Rhode Island,SC=South Carolina,SD=South Dakota,TN=Tennessee,TX=Texas,UT=Utah,VT=Vermont,VA=Virginia,WA=Washington,WV=West Virginia,WI=Wisconsin,WY=Wyoming'.split(','))

def states():
    return {r['state']: (float(r['rate_20_24']), float(r['rate_35_39'])) for r in csv.DictReader(open(S + 'state_rates_2024.tsv'), delimiter='\t')}

def card3():
    from matplotlib.patches import Rectangle
    D = states(); fig, tx, axes, foot, save = start(3600, 'EVERY STATE, 2024', 'In 20 states, women have more\nbabies at 35-39 than at 20-24', 'Which age has more births per 1,000 women, state by state')
    ax = axes(135, 1010, 2865, 2950); ax.set_xlim(0, 11); ax.set_ylim(8*1940/2730*11/8, 0); n = 0; u = ax.get_ylim()[0]/8
    for r, row in enumerate(GRID.split('\n')):
        c = i = 0
        while i < len(row):
            if row[i] == '.': c += 1; i += 1; continue
            k = row[i:i+2]; a, b = D[NAMES[k]]; lead = b > a; n += 1
            ax.add_patch(Rectangle((c+.035, r*u+.035), .93, u-.07, color=ACC if lead else '#d8d3c6', lw=0))
            tx(c+.5, r*u+u*.36, k, 92, 'b', PAPER if lead else INK, ax, ha='center', va='center')
            tx(c+.5, r*u+u*.73, f'{int(b+.5)}:{int(a+.5)}', 70, 's' if lead else 'r', PAPER if lead else INK2, ax, ha='center', va='center'); c += 1; i += 2
    assert n == 51
    x, y = 1.28, .12
    ax.add_patch(Rectangle((x, y+.05), .3, .3, color=ACC, lw=0)); tx(x+.42, y+.2, 'More births at 35-39', 88, 's', ACCT, ax, va='center')
    ax.add_patch(Rectangle((x, y+.60), .3, .3, color='#d8d3c6', lw=0)); tx(x+.42, y+.75, 'More births at 20-24', 88, 's', INK2, ax, va='center')
    m, w = D['Massachusetts'], D['Mississippi']
    foot(f'Massachusetts: {m[1]:.0f} births at 35-39, {m[0]:.0f} at 20-24. Mississippi: {w[1]:.0f} and {w[0]:.0f}.', 'In each box, births per 1,000 women at 35-39, then at 20-24. Florida: 53.2 and 52.7. Source: CDC, National Center for Health Statistics, Births: Final Data for 2024, Table 6.', 3110)
    save('card_3_every_state.png')

def card4(t3):
    fig, tx, axes, foot, save = start(3600, 'UNITED STATES, 1970 AND 2025', 'The baby years moved from\nthe early 20s to the early 30s', 'Births a year per 1,000 women, at each single age')
    A = [int(r[0]) for r in t3[1:] if int(r[0]) <= 45]; o = [float(r[3]) for r in t3[1:]][:len(A)]; n = [float(r[6]) for r in t3[1:]][:len(A)]
    ax = axes(300, 900, 2830, 2800); ax.set_xlim(15, 45); ax.set_ylim(0, 197)
    for v in (0, 50, 100, 150):
        ax.axhline(v, color=LINE if v else INK2, lw=3, zorder=0); tx(14.5, v, str(v), 76, 'r', MUTED, ax, ha='right', va='center')
    ax.fill_between(A, 0, o, color='#d8d3c6', lw=0, zorder=1); ax.plot(A, o, color=INK2, lw=11, zorder=3)
    ax.fill_between(A, 0, n, color=ACC, alpha=.30, lw=0, zorder=2); ax.plot(A, n, color=ACC, lw=16, zorder=4)
    for v in range(15, 46, 5): tx(v, -5, str(v), 80, 'r', MUTED, ax, ha='center', va='top')
    tx(30, -16, 'Age of the mother', 80, 's', INK2, ax, ha='center', va='top')
    tx(25.8, 181, '1970', 180, 'serif', INK2, ax, va='center'); tx(26.0, 167.5, 'peak at age 24', 84, 's', INK2, ax, va='center')
    tx(33.4, 121, '2025', 180, 'serif', ACCT, ax, va='center'); tx(33.6, 107.5, 'peak at age 31', 84, 's', ACCT, ax, va='center')
    tx(37.6, 78, 'From 30 on:\nmore births\nat every age', 84, 's', ACCT, ax, va='center', linespacing=1.2)
    tx(14.6, 195, 'Under 30:\nfewer births\nat every age', 78, 's', INK2, ax, va='top', linespacing=1.2)
    foot(f'Per 1,000 women at 22: {o[7]:.0f} births, now {n[7]:.0f}. At 35: {o[20]:.0f}, now {n[20]:.0f}.', 'Sources: CDC birth records of 1970 and 2025, counted by age of mother. Census Bureau, women by single year of age, July 1 of each year.', 3110)
    save('card_4_spare_two_hills.png')

def check(t):
    ok = True
    def say(b, m):
        nonlocal ok; ok &= bool(b); print('ok   ' if b else 'WRONG', m)
    for k, v in t.items():
        say(open(T + k + '.tsv').read() == ''.join('\t'.join(map(str, r)) + '\n' for r in v), 'table ' + k + ' comes out the same')
    R, (C, F), P, s = rates(), records(), women(), shares(); Y = sorted(R)
    say([y for y in Y if R[y]['35-39'] > R[y]['20-24']] == [2025], '35-39 above 20-24 in 2025 and in no year from 1940 to 2024 (rates as published)')
    say(all(s[y]['20-24'] > s[y]['35-39'] for y in s) and min(s) == 1933 and max(s) == 2018, 'more babies at 20-24 than at 35-39 in every year 1933 to 2018 (shares)')
    say([y for y in range(2019, 2026) if g5(C[y], 35) > g5(C[y], 20)] == [2024, 2025], 'more babies at 35-39 in 2024 and 2025 only (records)')
    say((g5(C[2025], 35), g5(C[2025], 20), sum(C[2025].values())) == (641300, 586771, 3612012), '641,300 and 586,771 of 3,612,012 babies in 2025 = table of the 2025 user guide')
    for a, x in ((20, '20-24'), (25, '25-29'), (30, '30-34'), (35, '35-39'), (40, '40-44')):
        say(abs(1000*g5(C[2025], a)/g5(P[2025], a) - R[2025][x]) < .05+1e-9, f'2025 {x}: own division of records by Census women gives the published {R[2025][x]}')
    say(round(1000*g5(C[2024],35)/g5(P[2024],35),1) > round(1000*g5(C[2024],20)/g5(P[2024],20),1) and 1000*g5(C[2023],35)/g5(P[2023],35) < 1000*g5(C[2023],20)/g5(P[2023],20), 'on the updated Census counts the lines cross in 2024, not in 2023')
    say(max(Y, key=lambda y: R[y]['20-24']) == 1957 and R[1957]['20-24'] == 260.6, '260.6 at 20-24 in 1957, the highest')
    r = {y: sorted(AGES, key=lambda a: -R[y][a]).index('20-24') + 1 for y in Y}
    say(all((r[y] == 1) == (y <= 1982) for y in Y) and r[2025] == 4 and r[2024] == 3, '20-24 first from 1940 to 1982, third in 2024, fourth in 2025')
    m = max(s, key=lambda y: s[y]['20-24']/s[y]['35-39']); say(s[1977]['20-24']/s[1977]['35-39'] > 9 and abs(s[m]['20-24']/s[m]['35-39'] - s[1977]['20-24']/s[1977]['35-39']) < .01, 'nine babies at 20-24 for one at 35-39 in 1977, the widest')
    o = {a: 1000*C[1970][a]/P[1970][a] for a in range(15, 50)}; n = {a: 1000*C[2025][a]/P[2025][a] for a in range(15, 50)}
    say(all(o[a] > n[a] for a in range(15, 30)) and all(o[a] < n[a] for a in range(30, 46)), 'single ages: 1970 higher at 15 to 29, 2025 higher at 30 to 45')
    say((max(o, key=o.get), max(n, key=n.get)) == (24, 31), 'peak at 24 in 1970, at 31 in 2025')
    say(all(len(set(R[y][a] for a in AGES[1:7])) == 6 for y in Y), 'no two of the six ranked ages tie in any year')
    say(abs(100*g5(C[1970],20)/sum(C[1970].values()) - 100*s[1970]['20-24']) < .1 and abs(100*g5(C[1970],35)/sum(C[1970].values()) - 100*s[1970]['35-39']) < .1, '1970: shares counted from the records equal the published shares')
    N = {int(r['year']): int(r['birth_number']) for r in csv.DictReader(open(S + 'e6fc-ccez.csv'))}
    for y in (1957, 1977):
        for a, x in ((20, '20-24'), (35, '35-39')):
            own = 1000*N[y]*s[y][x]/g5(P[y], a); say(abs(own/R[y][x] - 1) < .03, f'{y} {x}: births times share by Census women = {own:.1f}, published {R[y][x]} (within 3 percent: the old Census table also counts forces abroad)')
    t7 = {r[0]: float(r[3]) for r in t['7_children_per_woman_lost_and_gained_1970_2025'][1:]}
    say((t7['under 30'], t7['30 and older']) == (-1.163, .259) and t7['30 and older']/-t7['under 30'] < .25 and .23 < t7['15-19']/t7['under 30'] < .26, 'since 1970: 1.16 children a woman lost under 30, 0.26 gained from 30 on, less than a quarter; teenagers a quarter of the loss')
    t5 = t['5_first_babies_1970_2025']; say((t5[1][4], t5[2][4], t5[1][2], t5[2][2]) == ('4.0', '39.2', '21.4', '27.8'), 'first babies with a mother of 30 or older: 4 of 100 in 1970, 39 of 100 in 2025; mean age 21.4 and 27.8')
    q = {r['indicator']: r['rate'] for r in csv.DictReader(open(S + 'uy5v_natality.csv')) if r['time_period'] == '12-month period' and r['year_and_month'][:7] == '2026-10'}
    say((q['35-39 years'], q['20-24 years']) == ('55.4', '49.9'), 'twelve months through October 2026, provisional: 55.4 at 35-39, 49.9 at 20-24')
    import read_ms2; m = read_ms2.brides(S + 'ms2.xls'); say((m[1970], m['2025']) == (20.8, 28.4), 'typical first-time bride: 20.8 in 1970, 28.4 in 2025')
    D = states(); L = [k for k, (a, b) in D.items() if b > a and k != 'District of Columbia']
    say(len(D) == 52 and len(L) == 20 and D['District of Columbia'][1] > D['District of Columbia'][0], '20 states and the District of Columbia have the higher rate at 35-39 in 2024')
    say(D['United States'] == (R[2024]['20-24'], R[2024]['35-39']) and D['Massachusetts'] == (24.6, 68.9) and D['Mississippi'] == (87.0, 35.9), 'the national line of the state table equals the national series; Massachusetts 69 to 25, Mississippi 36 to 87')
    print('ALL GOOD' if ok else 'FAILED'); return 0 if ok else 1

if __name__ == '__main__':
    t = tables()
    if '--check' in sys.argv: sys.exit(check(t))
    os.makedirs(T, exist_ok=True)
    for k, v in t.items(): open(T + k + '.tsv', 'w').write(''.join('\t'.join(map(str, r)) + '\n' for r in v))
    R = rates(); card1(R); card2(t['4_babies_20_24_and_35_39']); card3(); card4(t['3_rates_by_single_year_1970_2025']); print('built')
