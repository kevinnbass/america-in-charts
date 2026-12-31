"""draw_card.py OUT.png : one dot an official, read from tables/WHOLE.tsv. Red: both readers say that the official paid for the failure. Ringed: one of the two says so. Gold: the mark is rose. Gray: the rest (stayed, left, not settled)."""
import csv
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
HERE = Path(__file__).resolve().parent
W, L, R = 3000, 100, 2900
PAPER, INK, SEC, RUST, GRAY, GOLD, RULE = '#faf9f5', '#141413', '#4a4843', '#b03a1c', '#cbc6b9', '#e0a81f', '#cfc9bb'


def font(n, w, serif=False):
    f = ImageFont.truetype(str(HERE/'fonts'/('newsreader.woff2' if serif else 'inter.woff2')), n)
    f.set_variation_by_axes([w, 48] if serif else [24, w])
    return f


def kind(r):
    a, b = r['first_reader'], r['second_reader']
    if a == b == 'paid':
        return 'red'
    if 'paid' in (a, b):
        return 'ring'
    return 'gold' if r['mark'] == 'rose' else 'gray'


rows = [r for r in csv.DictReader((HERE.parent/'tables'/'WHOLE.tsv').open(encoding='utf-8', newline=''), delimiter='\t') if r['mark'] != 'not counted']
order = ['red', 'ring', 'gray', 'gold']
F = {k: sorted((kind(r) for r in rows if r['rank'] == k), key=order.index) for k in ('head', 'below')}
n = {k: {c: v.count(c) for c in order} for k, v in F.items()}
assert (len(F['head']), n['head']['red'], n['head']['ring'], n['head']['gold']) == (44, 9, 3, 10), n
assert (len(F['below']), n['below']['red'], n['below']['ring'], n['below']['gold']) == (63, 36, 7, 4), n
im = Image.new('RGB', (W, 4000), PAPER)
d = ImageDraw.Draw(im)


def dot(cx, cy, r, k):
    big = Image.new('RGB', (8*r+8, 8*r+8), PAPER)
    q = ImageDraw.Draw(big)
    c = {'red': RUST, 'ring': RUST, 'gold': GOLD, 'gray': GRAY}[k]
    q.ellipse((4, 4, 8*r+4, 8*r+4), fill=c)
    if k == 'ring':
        m = round(1.25*r)
        q.ellipse((4+m, 4+m, 8*r+4-m, 8*r+4-m), fill=PAPER)
    im.paste(big.resize((2*r+2, 2*r+2), Image.Resampling.LANCZOS), (cx-r, cy-r))


f = font(176, 650, True)
y = 215
for line in ((('1 in 5 bosses', RUST), (' paid for the failure.', INK)), (('Below them, ', INK), ('over half.', RUST))):
    x = L
    for s, c in line:
        d.text((x, y), s, font=f, fill=c, anchor='ls')
        x += f.getlength(s)
    assert x <= R+20, x
    y += 190
f = font(72, 500)
y -= 72
d.text((L, y), '30 big U.S. government failures, 2001 to mid-2014. One dot: one official, one failure.', font=f, fill=SEC, anchor='ls')
y += 270
X2, P, RAD, COLS = 1580, 146, 58, 9
top = y
for x0, k, name in ((L, 'head', 'heads of agencies'), (X2, 'below', 'officials below them')):
    lo, hi = n[k]['red'], n[k]['red']+n[k]['ring']
    s = f'{lo} to {hi}'
    g = font(210, 720)
    d.text((x0-8, top), s, font=g, fill=RUST, anchor='ls')
    d.text((x0+g.getlength(s)+26, top), f'of {len(F[k])}', font=font(110, 620), fill=INK, anchor='ls')
    d.text((x0, top+104), name, font=font(84, 640), fill=INK, anchor='ls')
    for i, c in enumerate(F[k]):
        dot(x0+RAD+(i % COLS)*P, top+230+(i//COLS)*P, RAD, c)
y = top+230+7*P+34
g = font(70, 540)
for key in ((('red', 'out of the job, moved or censured over it'), ('ring', 'only one of two readers says so')), (('gold', 'higher office, new term or high medal'), ('gray', 'stayed, left, or not settled'))):
    for x, (c, s) in zip((L, X2+80), key):
        dot(x+32, y-24, 30, c)
        d.text((x+88, y), s, font=g, fill=INK, anchor='ls')
        assert x+88+g.getlength(s) <= (X2+60 if x == L else R+40), s
    y += 104
y += 10
d.line((L, y, R, y), fill=RULE, width=5)
y += 128
top11 = sorted((kind(r) for r in rows if r['failure'] in ('September 11', 'Financial collapse') and r['rank'] == 'head'), key=order.index)
assert top11 == ['gray']*6+['gold']*3, top11
d.text((L, y), 'September 11 and the crash of 2008: 9 heads, not one fired', font=font(92, 700), fill=INK, anchor='ls')
y += 128
for i, (a, b) in enumerate((('CIA', 'Medal of Freedom'), ('NSA', 'later ran the CIA'), ('Federal Reserve', 'new term'), ('The other six', 'left later'))):
    x0, yy = (L, X2)[i % 2], y+(i//2)*116
    dot(x0+38, yy-28, 36, 'gray' if a == 'The other six' else 'gold')
    d.text((x0+100, yy), a, font=font(82, 680), fill=INK, anchor='ls')
    d.text((x0+100+font(82, 680).getlength(a)+26, yy), b, font=font(82, 460), fill=SEC, anchor='ls')
y += 2*116+18
d.line((L, y-40, R, y-40), fill=RULE, width=5)
y += 66
u = [r for r in csv.DictReader((HERE.parent/'tables'/'ONE_RULE.tsv').open(encoding='utf-8', newline=''), delimiter='\t') if r['faulted_by_a_report'] == r['faulted_by_a_report_blind_reader'] == 'yes']
v = {k: (sum(r['first_reader'] == r['second_reader'] == 'paid' for r in u if r['rank'] == k), sum(r['rank'] == k for r in u)) for k in ('head', 'below')}
assert v == {'head': (4, 12), 'below': (18, 27)}, v
s = 'Only those whom a report faults: 4 of 12 heads paid, 18 of 27 below them.'
assert L+font(76, 640).getlength(s) <= R+20
d.text((L, y), s, font=font(76, 640), fill=INK, anchor='ls')
y += 96
d.text((L, y), 'List of failures: Paul C. Light, Brookings, 2014.', font=font(62, 480), fill=SEC, anchor='ls')
im = im.crop((0, 0, W, y+70))
out = Path(sys.argv[1])
im.save(out)
im.resize((390, round(im.height*390/W)), Image.Resampling.LANCZOS).save(out.with_name(out.stem+'_390.png'))
im.resize((1000, round(im.height*1000/W)), Image.Resampling.LANCZOS).save(out.with_name(out.stem+'_1000.png'))
print(im.size, im.height/im.width)
