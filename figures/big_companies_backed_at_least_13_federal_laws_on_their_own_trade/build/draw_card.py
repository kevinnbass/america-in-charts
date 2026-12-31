"""draw_card.py OUT.png : draws every ask of tables/WHOLE.tsv as one mark on a time line, oldest first. Filled: became law. Open: did not. Below the first column the words of the commissioner of 1905. Needs Pillow; the same table gives the same picture."""
import csv
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
HERE = Path(__file__).resolve().parent
W, L, R = 3000, 110, 2890
PAPER, INK, SEC, RUST, YELLOW, RULE = '#faf9f5', '#141413', '#4a4843', '#9a3e20', '#ffe27a', '#cfc9bb'
STEP, X2 = 122, 1640
QUOTE = ['\u201c\u2026 a railroad measure,', '=conceived by the railroads,', '=passed by the railroads,', '=and in the interest', '=of the railroads\u201d']


def font(n, w, serif=False):
    f = ImageFont.truetype(str(HERE/'fonts'/('newsreader.woff2' if serif else 'inter.woff2')), n)
    f.set_variation_by_axes([w, 48] if serif else [24, w])
    return f


def main(out):
    rows = list(csv.DictReader((HERE.parent/'tables'/'WHOLE.tsv').open(encoding='utf-8'), delimiter='\t', quoting=csv.QUOTE_NONE))
    laws = len({r['law_or_bill'] for r in rows if r['result'] == 'law'})
    right = [r for r in rows if int(r['year']) >= 2000]
    left = [r for r in rows if int(r['year']) < 2000]
    top = 760
    bottom = top+(len(right)+1)*STEP
    H = bottom+70+3*62+60
    im = Image.new('RGB', (W, H), PAPER)
    g = ImageDraw.Draw(im)
    tf = font(176, 650, True)
    g.text((L, 220), 'Big companies backed at least', font=tf, fill=INK, anchor='ls')
    g.text((L, 420), f'{laws} federal laws on their own trade', font=tf, fill=RUST, anchor='ls')
    g.text((L, 540), 'One mark is one time that an industry\u2019s leaders asked for or backed rules.', font=font(68, 520), fill=SEC, anchor='ls')
    kf, x = font(72, 640), L
    for full, s in ((True, 'became law'), (False, 'did not')):
        g.ellipse((x, 610, x+58, 668), fill=RUST if full else PAPER, outline=RUST, width=9)
        g.text((x+82, 640), s, font=kf, fill=INK, anchor='lm')
        x += 82+kf.getlength(s)+90
    yf, lf = font(88, 520), font(88, 640)
    for x0, part in ((L, left), (X2, right)):
        n = len(part)+(x0 == X2)
        g.line((x0+36, top+STEP/2, x0+36, top+(n-0.5)*STEP), fill=RULE, width=8)
        for i, r in enumerate(part):
            y = top+(i+0.5)*STEP
            g.ellipse((x0, y-36, x0+72, y+36), fill=RUST if r['result'] == 'law' else PAPER, outline=RUST, width=9)
            g.text((x0+116, y), r['year'], font=yf, fill=SEC, anchor='lm')
            name = r['label']+(f" ({r['who_asked']})" if r['trade'] == 'AI' else '')
            g.text((x0+116+256, y), name, font=lf, fill=INK, anchor='lm')
    y = top+(len(right)+0.5)*STEP
    g.ellipse((X2, y-36, X2+72, y+36), fill=PAPER, outline=INK, width=9)
    g.text((X2+116, y), 'Now', font=yf, fill=INK, anchor='lm')
    g.text((X2+372, y), 'AI asks again', font=lf, fill=INK, anchor='lm')
    y = top+len(left)*STEP+60
    g.rectangle((L, y, X2-130, bottom), fill='white', outline=RULE, width=4)
    qf = font(82, 500, True)
    room = bottom-y
    yy = y+(room-(5*98+3*64+34))/2+70
    for s in QUOTE:
        mark, s = s[0] == '=', s.lstrip('=')
        if mark:
            g.rectangle((L+50, yy-66, L+70+qf.getlength(s), yy+23), fill=YELLOW)
        g.text((L+60, yy), s, font=qf, fill=INK, anchor='ls')
        yy += 98
    yy += 14
    for s in ('A federal railroad commissioner in 1905,', 'on the railroad law of 1903.', 'He praised the law, too.'):
        g.text((L+60, yy), s, font=font(56, 560), fill=SEC, anchor='ls')
        yy += 64
    y = bottom+50
    for s in ('Asked for or backed, whole or in part, by leading companies or the association that speaks for them. Trucks and buses: one law.',
              'Laws are easier to trace than failed bills, so this is no success rate. Year of the law, or of the ask where none followed.',
              'Quotation: Frank Parsons, \u201cThe Heart of the Railroad Problem\u201d, 1906, page 112, set in our type. The yellow is ours.'):
        y += 62
        g.text((L, y), s, font=font(46, 500), fill=SEC, anchor='ls')
    im.save(out)
    for w, n in ((1000, 'preview1000.png'), (390, 'preview390.png')):
        im.resize((w, round(H*w/W)), Image.Resampling.LANCZOS).save(Path(out).parent/n)
    print(im.size, round(H/W, 3), laws)


if __name__ == '__main__':
    main(sys.argv[1])
