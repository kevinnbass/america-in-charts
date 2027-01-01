"""Draws CARD.png: the two groups in four falls, from tables/full_time_jobs.tsv and tables/all_people_1976_and_2011.tsv.
python3 -IB build/draw.py OUT.png      (needs pillow; the fonts lie in build/fonts)"""
import csv
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
ROOT = Path(__file__).resolve().parents[1]
PAPER, INK, INK2, MUTED, LINE, ACC, ACCT = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20'
W, M, CW = 2000, 90, 1820
TOP = 'Managers and other professionals overtook professors in full-time college jobs'
BELOW = 'Full-time jobs at American colleges, in the fall of each year'
FOOT = '\u201cProfessors\u201d here are all faculty. Not shown: nonprofessional staff, {rest:,} full-time jobs in 2011. Counting part-timers too, professors were still ahead in 2011: {p:,} to {m:,} people. The count is of accredited colleges in 1976, of colleges that grant degrees in 2011. Source: U.S. Department of Education, Digest of Education Statistics 2005, table 222, and 2013, table 314.20.'
YEARS = ('1976', '1991', '2001', '2011')



def font(name, size, *axes):
    f = ImageFont.truetype(str(ROOT/'build/fonts'/name), size)
    f.set_variation_by_axes(list(axes))
    return f


def inter(size, weight=400):
    return font('inter.woff2', size, min(32, max(14, size)), weight)


def wrap(text, f, width):
    out, cur = [], ''
    for w in text.split():
        t = (cur+' '+w).strip()
        if f.getlength(t) <= width:
            cur = t
        else:
            out.append(cur)
            cur = w
    return out+[cur]


def even(text, f):
    """as few lines as fit, and those as even as they get"""
    best = wrap(text, f, CW)
    lo, hi = CW*.5, CW
    for _ in range(10 if len(best) > 1 else 0):
        mid = (lo+hi)/2
        q = wrap(text, f, mid)
        if len(q) <= len(best) and max(f.getlength(x) for x in q) <= mid:
            hi, best = mid, q
        else:
            lo = mid
    return best


def table(name):
    with (ROOT/'tables'/name).open(encoding='utf-8', newline='') as f:
        return {r['year']: r for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE)}


jobs, people = table('full_time_jobs.tsv'), table('all_people_1976_and_2011.tsv')['2011']
rows = [(y, k, int(jobs[y][c])) for y in YEARS for k, c in (('professors', 'professors'), ('managers and other professionals', 'managers_and_other_professionals'))]
im = Image.new('RGB', (W, 9000), PAPER)
d = ImageDraw.Draw(im)
y = 78


def text(t, f, fill, lh):
    global y
    for x in even(t, f):
        d.text((M, y), x, font=f, fill=fill)
        y += round(f.size*lh)


def rule():
    global y
    d.rectangle([M, y, W-M, y+3], fill=LINE)
    y += 4


text(TOP, font('newsreader.woff2', 104, 650, 72), INK, 1.08)
y += 16
text(BELOW, inter(50), INK2, 1.3)
y += 24
rule()
y += 28
fv = inter(58, 700)
room = max(fv.getlength(f'{n:,}') for _, _, n in rows)+30
most = max(n for _, _, n in rows)
for year, group, n in rows:
    red = group != 'professors'
    text(f'{year}: {group}', inter(54, 600 if red else 500), ACCT if red else INK, 1.25)
    y += 4
    w = (CW-room)*n/most
    d.rectangle([M, y, M+w, y+74], fill=ACC if red else INK2)
    d.text((M+w+22, y+37), f'{n:,}', font=fv, fill=INK, anchor='lm')
    y += 108
rule()
y += 22
text(FOOT.format(rest=int(jobs['2011']['nonprofessional_staff']), p=int(people['professors']), m=int(people['managers_and_other_professionals'])), inter(48), MUTED, 1.32)
im.crop((0, 0, W, y+66)).save(sys.argv[1])
