"""draw_card.py : draws CARD.png from tables/laws_2025_2026.tsv, one square a law, and the printed words of the Congressional Record.
python3 -IB build/draw_card.py [OUT.png]   (Pillow). The numbers come out of the table, never typed."""
import csv, sys
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw, ImageFont
HERE = Path(__file__).resolve().parent
W, L, R = 3000, 110, 2890
PAPER, INK, SEC, RULE, RUST, YELLOW, GRAY, DARK = '#faf9f5', '#141413', '#4a4843', '#cfc9bb', '#9a3e20', '#ffe27a', '#c4beb0', '#7d786c'

def font(n, w, serif=False):
    f = ImageFont.truetype(str(HERE/'fonts'/('newsreader.woff2' if serif else 'inter.woff2')), n)
    f.set_variation_by_axes([w, 48] if serif else [24, w])
    return f

LABEL = {'s5985': '$135 billion Export-Import Bank', 'hr10167': 'The penny', 's222': 'School milk', 'hr8322': 'Surveillance, 12 days',
         'hr1': 'The tax law of 2025', 's1071': 'Defense', 'hr11270': 'Farm bill'}

def main(out):
    rows = [r for r in csv.DictReader(open(HERE.parent/'tables/laws_2025_2026.tsv', encoding='utf-8'), delimiter='\t') if r['naming_law'] == 'no']
    n = {k: [r['bill'] for r in rows if r['group'] == k] for k in ('neither', 'one', 'both')}
    a, b, c = (len(n[k]) for k in ('neither', 'one', 'both'))
    im = Image.new('RGB', (W, 4200), PAPER); g = ImageDraw.Draw(im)
    N = next(n for n in range(200, 100, -2) if font(n, 650, True).getlength('no recorded vote in either chamber') <= R-L)
    T = font(N, 650, True); y = 50
    # title
    for parts in ([(f'{a} of {a+b+c} new laws', RUST), (' have', INK)], [('no recorded vote in either chamber', INK)]):
        y += round(N*1.06); x = L
        for s, col in parts:
            g.text((x, y), s, font=T, fill=col, anchor='ls'); x += T.getlength(s)
    y += 116
    g.text((L, y), 'Laws of 2025 and 2026, without post offices, coins and the like. One square is one law.', font=font(68, 520), fill=SEC, anchor='ls')
    y += 84
    cols, gap = 28, 14; step = (R-L+gap)/cols; big = step-gap
    H, S = font(80, 650), font(60, 560)
    # labeled squares stand first, one a line, with their names; the rest of the field below
    def block(k, head, col, y0):
        g.text((L, y0+66), head, font=H, fill=col if col == RUST else INK, anchor='ls'); y0 += 108
        lab = [z for z in LABEL if z in n[k]]; rest = [z for z in n[k] if z not in LABEL]
        x = L
        for z in lab:
            w = big+18+S.getlength(LABEL[z])+52
            if x+w-52 > R: x = L; y0 += step+4
            g.rectangle((x, y0, x+big, y0+big), fill=col); g.text((x+big+18, y0+big/2), LABEL[z], font=S, fill=INK, anchor='lm'); x += w
        if lab: y0 += step+4
        for i, z in enumerate(rest):
            r_, c_ = divmod(i, cols)
            g.rectangle((L+c_*step, y0+r_*step, L+c_*step+big, y0+r_*step+big), fill=col)
        return y0+((len(rest)-1)//cols+1)*step+36
    y = block('neither', f'{a} with no recorded vote in either chamber', RUST, y)
    y = block('one', f'{b} with a recorded vote in one chamber', GRAY, y)
    y = block('both', f'{c} with a recorded vote in both', DARK, y)
    # the Record
    y += 10
    g.text((L, y+50), 'How the bank passed the House, Congressional Record, December 16, 2026:', font=font(66, 620), fill=INK, anchor='ls'); y += 92
    cr = Image.open(HERE/'crops/record_h7406.png').convert('RGB')
    for q in YEL:
        p = cr.crop(q); cr.paste(ImageChops.multiply(p, Image.new('RGB', p.size, YELLOW)), q[:2])
    k = (R-L-240)/cr.width; cr = cr.resize((round(cr.width*k), round(cr.height*k)), Image.Resampling.LANCZOS)
    g.rectangle((L, y, R, y+cr.height+80), fill='white', outline=RULE, width=4); im.paste(cr, ((W-cr.width)//2, round(y+40))); y += cr.height+80+30
    for s in ('Signed by December 31, 2026. A recorded vote at any stage counts. The biggest spending laws are among the gray ones.', 'Source: status files of Congress, govinfo.gov; Congressional Record, page H7406. The yellow is ours.'):
        y += 62; g.text((L, y), s, font=font(47, 500), fill=SEC, anchor='ls')
    y += 74
    im = im.crop((0, 0, W, round(y))); im.save(out)
    for w in (390, 1000): im.resize((w, round(im.height*w/W)), Image.Resampling.LANCZOS).save(Path(out).with_name(f'{Path(out).stem}_{w}.png'))
    print('ok', im.size, a, b, c)
YEL = [(126, 14, 1548, 112), (1478, 240, 2150, 338), (24, 352, 412, 450)]   # the words marked yellow, in pixels of the crop
if __name__ == '__main__':
    main(sys.argv[1] if len(sys.argv) > 1 else str(HERE.parent/'CARD.png'))
