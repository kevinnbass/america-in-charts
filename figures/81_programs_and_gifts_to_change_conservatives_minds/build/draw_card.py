"""draw_card.py OUT.png : the 81 programs and gifts aimed at the right by who paid, one square each, counted from tables/WHOLE.tsv; the look is bigcard.py's."""
import csv, sys
from pathlib import Path
from PIL import Image, ImageDraw
from bigcard import Card, words, lines, even, font, curl, W, L, R, INK, SEC, RUST, YELLOW, PAPER
HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE.parent/'tables'/'WHOLE.tsv', encoding='utf-8'), delimiter='\t'))
hit = [r for r in rows if r['counted_as'] == 'for']
kind = lambda *k: sum(r['kind_of_payer'] in k for r in hit)
gov, gift = kind('federal', 'state'), kind('gift on a tax return')
other = len(hit)-gov-gift
walton = sum(float(r['dollars']) for r in rows if r['counted_as'] == 'left' and r['who_did_it'] == 'Education Reform Now Inc')/1e6
GRAY = '#8d8778'
TITLE = f'*{len(hit)} programs and gifts* aimed at the right, *{gov}* from governments'
SUB = 'The papers name conservatives, Republicans, evangelicals, Trump voters or Fox News viewers. One square is one program or gift.'
SIDES = [('Federal government and two states', gov, RUST, [('"Reaching ==politically conservative residents== in rural counties"', 'Michigan\'s vaccine commission, 1,286,540 mailers, 2021')]),
         ('Foundations, groups and companies', other, GRAY, [('"more ==Republicans that needed to be convinced=="', 'Robert Wood Johnson Foundation, guide on health and poverty, 2010')]),
         ('Gifts on donors\' tax returns', gift, GRAY, [('"SUPPORTING SUBSTANTIVE OUTREACH TO ==CONSERVATIVE VOTERS=="', 'American Future Republic, $500,000, 2020')])]
FOOT = [f'Donors work on Democrats, too: one foundation paid a single group ${walton:.1f} million. The yellow is ours.']


def typo(s):                                                   # straight marks become the printer's, also beside a yellow mark
    return '\u201c'+s.strip('"')+'\u201d'


def main(out):
    for _, _, _, q in SIDES:                                   # every quotation stands in the table
        for s, who in q:
            assert any(s.replace('==', '').strip('"').lower() == r['exact_words_that_decide'].lower() for r in hit) or any(s.replace('==', '').strip('"').lower() in r['exact_words_that_decide'].lower() for r in hit), s
    c = Card({})
    c.y = 60
    f = font(208, 650, True)
    for part in TITLE.replace('* aimed', '*|aimed').replace(', ', ',|').split('|'):   # three short lines
        c.rows(lines(words(part, '*'), f, R-L), f, L, 216, red=RUST)
    c.y += 34
    f = font(68, 520)
    c.rows(lines(words(SUB, '\0'), f, R-L), f, L, 88, SEC)
    c.y += 70
    n, gap = 17, 20
    a = (R-L-gap*(n-1))/n
    for name, k, col, quotes in SIDES:
        c.y += 20
        f = font(84, 650, True)
        c.rows(lines(words(f'{curl(name)}: {k}', '\0'), f, R-L), f, L, 84, col if col == RUST else INK)
        c.y += 34
        for i in range(k):
            x, y = L+(i % n)*(a+gap), c.y+(i//n)*(a+gap)
            c.ops.append(('box', (x, y, x+a, y+a), col))
        c.y += ((k-1)//n+1)*(a+gap)+24
        for s, who in quotes:
            f = font(92, 520, True)
            c.rows(even(words(typo(s), '=='), f, R-L), f, L, 112, mark=True)
            f = font(56, 520)
            c.rows(lines(words(curl(who), '\0'), f, R-L), f, L, 76, SEC)
            c.y += 40
        c.y += 34
    for s in FOOT:
        f = font(54, 500)
        c.rows(lines(words(curl(s), '\0'), f, R-L), f, L, 72, SEC)
    c.y += 74
    im = Image.new('RGB', (W, round(c.y)), PAPER)
    g = ImageDraw.Draw(im)
    for o in [o for o in c.ops if o[0] == 'box']+[o for o in c.ops if o[0] == 'text']:
        g.rectangle(o[1], fill=o[2]) if o[0] == 'box' else g.text(o[1], o[2], font=o[3], fill=o[4], anchor='ls')
    out = Path(out)
    im.save(out)
    for w in (390, 1000):
        im.resize((w, round(im.height*w/W)), Image.Resampling.LANCZOS).save(out.with_name(f'{out.stem}_{w}.png'))
    alt = [TITLE.replace('*', '')+'.', SUB]
    for name, k, _, quotes in SIDES:
        alt.append(f'{name}: {k} squares. '+' '.join(f'{s.replace("==", "")}, {who}.' for s, who in quotes))
    out.with_name('ALT.txt').write_text('\n'.join(alt+FOOT)+'\n', encoding='utf-8')
    print(im.size, round(im.height/W, 2))


main(sys.argv[1])
