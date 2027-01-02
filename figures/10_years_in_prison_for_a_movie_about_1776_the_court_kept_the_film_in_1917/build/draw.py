#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/passages.tsv (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, said
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f6cdb8'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col); b = s.d.textbbox((x, y), txt, font=f); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b); return b
    def top(s, kicker, lines, z):
        s.t(L, 95, kicker, 74, MUTE, 500); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 250
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in lines) > R - L: z -= 2
        for l in lines: s.t(L, y, l, z, INK, 650, 'n'); y += int(z * 1.02)
        return y + 75
    def quote(s, y, text, marks, size):
        """The words of text in quotation marks, the parts in marks on color, a bar at the left."""
        text = '\u201c' + text + '\u201d'; spans = [(text.index(m), text.index(m) + len(m)) for m in marks]
        x0 = L + 75; top = y; f = font('n', size, 500); g = font('n', size, 700); sp = s.d.textlength(' ', font=f); rows = [[]]; x = x0; p = 0
        for w in text.split(' '):
            a = p + (w[0] == '\u201c'); hot = any(i <= a < j for i, j in spans); p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
            if x + n > R: rows.append([]); x = x0
            rows[-1].append((x, w, n, hot)); x += n + sp
        for l in rows:
            for j, (x, w, n, hot) in enumerate(l):
                if hot: s.d.rectangle([x - 8, y - size * .02, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 8), y + size * 1.08], fill=MARK)
            for x, w, n, hot in l: s.d.text((x, y), w, font=g if hot else f, fill=ACCT if hot else INK)
            y += int(size * 1.26)
        s.d.rectangle([L, top + 8, L + 16, y - 15], fill=ACC); return y + 45
    def foot(s, y, lines, name):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 32
        for l in lines: s.t(L, y, l, 68, MUTE); y += 86
        i = s.i.crop((0, 0, W, y + 35)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True); print(name, i.size)
def curl(x): return x.replace("'", '\u2019')
def one():
    c = Card(); y = c.top("A FEDERAL JUDGE ON THE MOVIE \u201cTHE SPIRIT OF \u201976\u201d, 1917", ['Ten years in prison', 'for a movie about 1776'], 290)
    y = c.quote(y, curl(said('the sentence on history')), ['History is history, and fact is fact.', 'the greatest emergency'], 133) - 10
    c.t(L + 75, y, 'He kept the movie. The man who made it was sentenced to:', 88, INK2); y += 120
    b = c.t(L - 12, y, '10 years', 480, ACCT, 800); x = b[2] + 110; m = (b[1] + b[3]) // 2
    c.t(x, m - 205, 'in prison,', 128, INK, 650); c.t(x, m - 50, 'later cut', 128, INK, 650); c.t(x, m + 105, 'to three', 128, INK, 650); y = b[3] + 75
    c.foot(y, ["The judge's words are from his ruling on the movie, not from the sentencing. The maker", "had left out the killing of women and children at the officials' preview and put it back", "for the public. Sources: 252 F. 946, page 947 (1917), for the judge; Zechariah Chafee,", "Freedom of Speech (1920), pages 60 and 61, for the sentence."], 'CARD.png')
def two():
    c = Card(); y = c.top('GOLDSTEIN V. UNITED STATES, APPEALS COURT, MAY 26, 1919', ['To the appeals court,', "the truth wasn't the point"], 290)
    c.t(L, y, 'On whether what the movie showed was true:', 92, INK, 650); y += 140
    y = c.quote(y, said('truth'), ['The question of the truth or falseness', 'is not the essence of the inquiry.'], 122) + 20
    c.t(L, y, 'On such a movie without a war:', 92, INK, 650); y += 140
    y = c.quote(y, said('in time of peace'), ['In time of peace,', 'might arouse but ordinary interest.'], 122) + 20
    c.t(L, y, 'The conviction stood.', 132, ACCT, 700); y += 205
    c.foot(y, ["The maker was convicted of trying to stir up disobedience in the armed forces.", "The ruling doesn't say that the scenes were true. He had left them out at a preview for", "officials. Sources: 258 F. 908, the passage before page 911; 252 F. 946, page 947."], 'CARD_2.png')
if __name__ == '__main__': one(); two()
