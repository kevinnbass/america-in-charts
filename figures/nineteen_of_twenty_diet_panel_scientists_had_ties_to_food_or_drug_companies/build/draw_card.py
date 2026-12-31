"""draw_card.py OUT.png : five rows of seats from tables/PANELS.tsv, a filled seat = a tie, and one cut of the Senate's second edition of 1977. Needs Pillow; the same table gives the same picture."""
import csv
import sys
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFont, ImageOps
HERE = Path(__file__).resolve().parent
W, L, R = 3000, 110, 2890
PAPER, INK, SEC, RUST, YELLOW, RULE, GRAY = '#faf9f5', '#141413', '#4a4843', '#9a3e20', '#ffe27a', '#cfc9bb', '#c4beb0'
FOOT = ['A tie is a grant, consulting work, a board seat or the like, no matter how old. It doesn\u2019t make a rule wrong.',
        '1995 to 2010: Food and Drug Law Journal, 2010. 2020: Public Health Nutrition, 2024, a separate study.',
        'It searched deeper, so the rows are no trend. The Nutrition Coalition campaigns to reform these rules.',
        'The passage: U.S. Senate, Dietary Goals, second edition, December 1977, page XXXIX. The yellow is ours, the pencil isn\u2019t.']


def font(n, w, serif=False):
    f = ImageFont.truetype(str(HERE/'fonts'/('newsreader.woff2' if serif else 'inter.woff2')), n)
    f.set_variation_by_axes([w, 48] if serif else [24, w])
    return f


def main(out):
    rows = list(csv.DictReader((HERE.parent/'tables'/'PANELS.tsv').open(encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE))
    cut = ImageOps.grayscale(Image.open(HERE/'crops'/'goals_1977.png')).point(lambda v: max(0, min(255, round((v-60)*255/140)))).convert('RGB')
    marks = [tuple(int(x) for x in s.split(',')) for s in (HERE/'crops'/'goals_1977.txt').read_text().split()]
    for b in marks:
        part = cut.crop(b)
        cut.paste(ImageChops.multiply(part, Image.new('RGB', part.size, YELLOW)), b)
    k = (R-L-80)/cut.width
    cut = cut.resize((R-L-80, round(cut.height*k)), Image.Resampling.LANCZOS)
    top, step = 730, 262
    y2 = top+len(rows)*step+190
    H = y2+110+cut.height+80+60+len(FOOT)*66+50
    im = Image.new('RGB', (W, H), PAPER)
    g = ImageDraw.Draw(im)
    tf = font(178, 650, True)
    g.text((L, 230), '19 of 20', font=tf, fill=RUST, anchor='ls')
    g.text((L+tf.getlength('19 of 20 '), 230), 'diet-panel scientists had', font=tf, fill=INK, anchor='ls')
    g.text((L, 415), 'ties to food or drug companies', font=tf, fill=INK, anchor='ls')
    g.text((L, 550), 'The 2020 panel that advised on America\u2019s food rules, and four before it.', font=font(76, 520), fill=SEC, anchor='ls')
    g.text((L, 652), 'Each square is a scientist. Filled: had a tie.', font=font(76, 520), fill=SEC, anchor='ls')
    seat, gap, x0 = 74, 9, 480
    for i, r in enumerate(rows):
        n, t, last = int(r['members']), int(r['with_a_tie']), i == len(rows)-1
        y = top+i*step+step/2+(130 if last else 0)
        if last:
            g.line((L, y-222, R, y-222), fill=RULE, width=5)
            g.text((L, y-128), 'A separate study over whole careers, paid for by the Nutrition Coalition', font=font(66, 520), fill=SEC, anchor='ls')
        g.text((L, y), r['year'], font=font(122, 650), fill=RUST if last else INK, anchor='lm')
        for j in range(n):
            x = x0+j*(seat+gap)
            b = (x, y-seat*0.95, x+seat, y+seat*0.95)
            if j < t:
                g.rectangle(b, fill=RUST)
            else:
                g.rectangle(b, fill='white', outline=GRAY, width=7)
        g.text((R, y), f'{t} of {n}', font=font(170, 650, True), fill=RUST if last else INK, anchor='rm')
    g.text((L, y2+30), '1977: a Senate committee drops \u201cdecrease consumption of meat\u201d', font=font(76, 620), fill=INK, anchor='ls')
    y3 = y2+75
    g.rectangle((L, y3, R, y3+cut.height+80), fill='white', outline=RULE, width=4)
    im.paste(cut, (L+40, y3+40))
    for i, s in enumerate(FOOT):
        g.text((L, y3+cut.height+80+80+i*66), s, font=font(50, 500), fill=SEC, anchor='ls')
    im.save(out)
    for w, n in ((390, 'preview390.png'), (1000, 'preview1000.png')):
        im.resize((w, round(H*w/W)), Image.Resampling.LANCZOS).save(Path(out).with_name(n))
    print(im.size, round(H/W, 3))


if __name__ == '__main__':
    main(sys.argv[1])
