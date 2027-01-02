#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, WITH, STATES, SAID, years
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f6cdb8', '#e1dcd0'
W, L, R = 3000, 135, 2865
GRID = '''AK . . . . . . . . . ME
. . . . . . . . . VT NH
WA ID MT ND MN IL WI MI NY RI MA
OR NV WY SD IA IN OH PA NJ CT .
CA UT CO NE MO KY WV VA MD DE .
. AZ NM KS AR TN NC SC DC . .
. . . OK LA MS AL GA . . .
HI . . TX . . . . FL . .'''
ABBR = dict(x.split('=') for x in 'AL=Alabama AK=Alaska AZ=Arizona AR=Arkansas CA=California CO=Colorado CT=Connecticut DE=Delaware FL=Florida GA=Georgia HI=Hawaii ID=Idaho IL=Illinois IN=Indiana IA=Iowa KS=Kansas KY=Kentucky LA=Louisiana ME=Maine MD=Maryland MA=Massachusetts MI=Michigan MN=Minnesota MS=Mississippi MO=Missouri MT=Montana NE=Nebraska NV=Nevada NH=New_Hampshire NJ=New_Jersey NM=New_Mexico NY=New_York NC=North_Carolina ND=North_Dakota OH=Ohio OK=Oklahoma OR=Oregon PA=Pennsylvania RI=Rhode_Island SC=South_Carolina SD=South_Dakota TN=Tennessee TX=Texas UT=Utah VT=Vermont VA=Virginia WA=Washington WV=West_Virginia WI=Wisconsin WY=Wyoming'.split())
ABBR = {k: v.replace('_', ' ') for k, v in ABBR.items()}
assert set(ABBR.values()) == set(STATES) and sorted(x for x in GRID.split() if x != '.') == sorted(list(ABBR) + ['DC'])
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b); return b
    def head(s, kick, title, sub=()):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        y += 30
        for l in sub: s.t(L, y, l, 84, INK2); y += 108
        return y
    def foot(s, y, src, n):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        i = s.i.crop((0, 0, W, y + 40)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{n}', optimize=True); print(n, i.size)
    def said(s, y, text, mark, size):
        x0 = L + 75; a = text.index(mark); b = a + len(mark); f = font('n', size, 500); g = font('n', size, 700); sp = s.d.textlength(' ', font=f); lines = [[]]; x = x0; p = 0; top = y
        for w in text.split(' '):
            hot = a <= p + (w[0] == '"') < b; p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
            if x + n > R: lines.append([]); x = x0
            lines[-1].append((x, w, n, hot)); x += n + sp
        for l in lines:
            for j, (x, w, n, hot) in enumerate(l):
                if hot: s.d.rectangle([x - 8, y - size * .02, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 8), y + size * 1.08], fill=MARK)
            for x, w, n, hot in l: s.d.text((x, y), w, font=g if hot else f, fill=ACCT if hot else INK)
            y += int(size * 1.26)
        s.d.rectangle([L, top + 8, L + 16, y - 15], fill=ACC); return y + 55
def card():
    c = Card(); y = c.head('Suing your boss for job discrimination', [f'In {len(WITH)} states, federal judges', 'wanted extra proof from men'], ['Where federal appeals courts had backed the rule by June 4, 2025,', 'the day before the Supreme Court threw it out']) + 45
    for col, num, words in ((ACC, f'{len(WITH)} states and Washington, D.C.', 'extra proof'), (GREY, f'{len(STATES) - len(WITH)} states', 'same proof for everybody')):
        c.d.rectangle([L, y + 4, L + 84, y + 88], fill=col); b = c.t(L + 120, y, num, 84, ACCT if col == ACC else INK, 700); c.t(b[2] + 35, y, words, 84, INK2); y += 118
    y += 40; s = 234; g = 14; x0 = (W - 11 * s - 10 * g) / 2
    for r, row in enumerate(GRID.split('\n')):
        for k, a in enumerate(row.split()):
            if a == '.': continue
            hot = a == 'DC' or ABBR[a] in WITH; x = x0 + k * (s + g); yy = y + r * (s + g) * .93; h = s * .93
            c.d.rounded_rectangle([x, yy, x + s, yy + h], 18, fill=ACC if hot else GREY); c.t(x + s / 2, yy + h / 2, a, 104, '#ffffff' if hot else INK2, 700, 'mm')
    y += int(8 * (s + g) * .93) + 35
    c.foot(y, ['The rule hit workers from a "majority" group: men, white and straight workers. On the', 'usual route they needed signs of an unusual boss. These courts "held or suggested" it.', 'Sources: Supreme Court, Ames v. Ohio, June 5, 2025, note 1; 28 U.S.C. 41. Our count.'], 'CARD.png')
def card_2():
    c = Card(); y = c.head('Job discrimination law, 1964 to 2025', [f'It took {years()} years to read', 'two words: any individual']) + 25; q = lambda k: SAID[k]['exact_words']
    law = q('law'); law = '"' + law.replace(' with respect to his compensation, terms, conditions, or privileges of employment,', ' ...') + '"'
    c.t(L, y, 'Congress, the Civil Rights Act of 1964', 96, INK, 650); y = c.said(y + 140, law, 'any individual', 120)
    c.t(L, y, 'Federal appeals court in Washington, April 16, 1981', 96, INK, 650); y = c.said(y + 140, '"... ' + q('dc1981') + '."', 'that unusual employer who discriminates against the majority', 120)
    m = f'{years()} years later'; f = font('i', 104, 700); n = c.d.textlength(m, font=f); x = (W - n) / 2; c.d.rectangle([L, y + 62, x - 50, y + 66], fill=MUTE); c.d.rectangle([x + n + 50, y + 62, R, y + 66], fill=MUTE); c.t(x, y, m, 104, ACCT, 700); y += 195
    c.t(L, y, 'Supreme Court, June 5, 2025, 9 to 0', 96, INK, 650); y = c.said(y + 140, '"... ' + q('ames_room') + '."', 'Congress left no room', 120)
    c.foot(y + 10, ['In 1981 a white railroad worker had sued. In 2025 it was a straight woman in Ohio. Her', 'case went back to the lower courts. "Majority-group plaintiffs": workers from a majority', 'group who sue. Sources: 42 U.S.C. 2000e-2; 652 F.2d 1012, 1017; Ames v. Ohio, p. 6.'], 'CARD_2.png')
card(); card_2()
