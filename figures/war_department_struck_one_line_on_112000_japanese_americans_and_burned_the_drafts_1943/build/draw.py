#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, PAS, change, plain
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f6cdb8'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
def passage(key, where, a, b):
    t = next(p['exact_words'] for p in PAS if p['source_key'] == key and p['where'] == where and a in p['exact_words']); i = t.index(a); return t[i:t.index(b, i) + len(b)]
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col); b = s.d.textbbox((x, y), txt, font=f); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b); return b
    def top(s, kicker, lines, z):
        s.t(L, 95, kicker, 74, MUTE, 500); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 250
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in lines) > R - L: z -= 2
        for l in lines: s.t(L, y, l, z, INK, 650, 'n'); y += int(z * 1.02)
        return y + 75
    def badge(s, y, word, rest, hot):
        f = font('i', 104, 800); n = s.d.textlength(word, font=f)
        s.d.rectangle([L, y, L + n + 70, y + 150], fill=ACCT if hot else INK); s.t(L + 35, y + 10, word, 104, PAPER, 800); s.t(L + n + 115, y + 26, rest, 82, INK2); return y + 195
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
def one():
    c = Card(); y = c.top("THE ARMY'S REPORT ON REMOVING JAPANESE AMERICANS, 1943", ['The War Department', 'struck this line and', 'burned the drafts'], 250)
    old = change('9', 'struck'); old = old[old.index('It was not that'):]
    new = change('iii', 'put in'); new = new[new.index('Their loyalties'):]
    y = c.badge(y, 'STRUCK', "from page 9 of the general's report", True); y = c.quote(y, old, ['It was not that there was insufficient time'], 122) + 15
    y = c.badge(y, 'PUT IN', 'by the War Department, on page iii', False); y = c.quote(y, new, ['time was of the essence'], 142) + 15
    c.t(L, y, 'June 29, 1943: a witness signs that he saw the burning.', 100, ACCT, 700); y += 165
    c.foot(y, ["As the federal court in Seattle prints both lines: Hirabayashi v. United States,", "627 F. Supp. 1445, pages 1451 and 1452 (1986). The appeals court prints them again:", "828 F.2d 591 (1987). Page 9 got a new sentence too: \u201cno ready means existed\u201d to tell."], 'CARD.png')
def two():
    c = Card(); y = c.top('THE SUPREME COURT HEARS THE KOREMATSU CASE, OCTOBER 1944', ["The government's lawyer", "didn't know there had", 'been another report'], 236); k = ('hirabayashi_1987', 'part III.A')
    c.t(L, y, 'Justice Felix Frankfurter asks: suppose the general had said', 88, INK, 650); y += 130
    y = c.quote(y, passage(*k, 'there is no danger', 'clear the Japanese from this area.'), ['under cover of war'], 122) + 10
    c.t(L, y, "The government's lawyer, on the general's report:", 88, INK, 650); y += 130
    y = c.quote(y, passage(*k, 'the report simply', 'nothing of the kind.'), ['simply does nothing of the kind.'], 142) + 10
    c.t(L, y, 'The Supreme Court, December 18, 1944, on what the Army considered:', 80, INK, 650); y += 130
    y = c.quote(y, passage('korematsu_1944', 'pp. 223-224', 'the need for action', 'time was short.'), ['time was short.'], 142) + 10
    c.foot(y, ["The appeals court of 1987: both spoke \u201cwithout knowledge of the existence of the original", "version\u201d. The first report didn't say what the Justice supposed: it said that nobody could", "tell who was loyal. Sources: 828 F.2d 591, part III.A; 323 U.S. 214, pages 223 and 224."], 'CARD_2.png')
if __name__ == '__main__': one(); two()
