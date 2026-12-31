"""draw_card.py OUT.png : Harvard as three fields of dots, one dot for ten people, read from tables/UNIVERSITIES.tsv; under it what the whole country's colleges added, read from tables/STAFF_1976_2011.tsv."""
import csv
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
HERE = Path(__file__).resolve().parent
W, L, R = 3000, 110, 2890
PAPER, INK, SEC, RULE, RUST, GRAY, BLUE = '#faf9f5', '#141413', '#4a4843', '#cfc9bb', '#9a3e20', '#b9b3a4', '#2f6b8f'


def font(n, w, serif=False):
    f = ImageFont.truetype(str(HERE/'fonts'/('newsreader.woff2' if serif else 'inter.woff2')), n)
    f.set_variation_by_axes([w, 48] if serif else [24, w])
    return f


def table(name):
    return list(csv.DictReader((HERE.parent/'tables'/name).open(encoding='utf-8', newline=''), delimiter='\t'))


H = next(r for r in table('UNIVERSITIES.tsv') if r['university'] == 'Harvard')
n = [int(H[k]) for k in ('managers_and_professionals_2023', 'undergraduates_2023', 'professors_and_researchers_2023')]
S = {r['kind']: int(r['full_time_2011'])-int(r['full_time_1976']) for r in table('STAFF_1976_2011.tsv')}
two = [S['managers']+S['other professionals'], S['professors']]
assert n == [9952, 9095, 3721] and two == [684147, 327548], (n, two)
im = Image.new('RGB', (W, 4000), PAPER)
d = ImageDraw.Draw(im)


def put(x, y, parts, f):
    for s, c in parts:
        d.text((x, y), s, font=f, fill=c, anchor='ls')
        x += f.getlength(s)
    assert x <= R, x


y = 210
put(L, y, [('Harvard has more ', INK), ('managers and', RUST)], font(172, 650, True))
put(L, y+184, [('professionals', RUST), (' than undergraduates.', INK)], font(172, 650, True))
put(L, y+322, [('Without the medical school, fall 2023. One dot is ten people.', SEC)], font(80, 520))
top, P, C = y+668, 38, 22
gap = (R-L-3*C*P+(P-28))/2
low = 0
for i, (v, c, a, b) in enumerate(((n[0], RUST, 'managers and', 'professionals'), (n[1], GRAY, 'undergraduates', ''), (n[2], BLUE, 'professors and', 'researchers'))):
    x0 = L+i*(C*P+gap)
    d.text((x0-6, top), f'{v:,}', font=font(230, 700), fill=INK if c == GRAY else c, anchor='ls')
    for k, s in enumerate((a, b)):
        d.text((x0, top+136+k*100), s, font=font(92, 620), fill=INK, anchor='ls')
    y0 = top+300
    for k in range(round(v/10)):
        px, py = x0+(k % C)*P, y0+(k//C)*P
        d.ellipse((px, py, px+28, py+28), fill=c)
        low = max(low, py+28)
y = low+90
d.line((L, y, R, y), fill=RULE, width=4)
put(L, y+130, [('All American colleges, 1976 to 2011: ', INK), ('two for one.', RUST)], font(116, 650, True))
y += 190
vf = font(88, 680)
x0 = L
for v, c, s in ((two[0], RUST, 'managers and other professionals'), (two[1], BLUE, 'professors')):
    w = (R-L)*v/two[0]
    d.rectangle((x0, y, x0+w, y+128), fill=c)
    d.text((x0+34, y+66), f'+{v:,} {s}', font=font(74, 640), fill='white', anchor='lm')
    y += 146
y += 66
for s in ('Managers and professionals: also finance, computer and lab staff, librarians, coaches, counselors.', 'Harvard also has 21,291 graduate students. Bars: full-time jobs added. Source: U.S. Department of Education.'):
    f = font(54, 500)
    assert f.getlength(s) <= R-L, s
    d.text((L, y), s, font=f, fill=SEC, anchor='ls')
    y += 72
im = im.crop((0, 0, W, y+20))
assert im.height <= 1.25*W, im.size
im.save(sys.argv[1], optimize=True)
print(im.size)
