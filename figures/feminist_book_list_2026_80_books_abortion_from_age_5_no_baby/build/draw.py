#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, BOOKS, QUO, has, quote
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#ffe27a'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col); b = s.d.textbbox((x, y), txt, font=f); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b); return b[2]
    def rule(s, y): s.d.rectangle([L, y, R, y + 3], fill=LINE)
    def title(s, head, lines, z):
        s.t(L, 105, head, 72, MUTE, 500); s.rule(205); y = 245
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in lines) > R - L: z -= 2
        for l in lines: s.t(L, y, l, z, INK, 650, 'n'); y += int(z * 1.02)
        return y + 80
    def marked(s, y, text, mark, size, x0, x1=R):
        a = text.index(mark) if mark else 0; b = a + len(mark or ''); f = font('n', size, 500); sp = s.d.textlength(' ', font=f); lines = [[]]; x = x0; p = 0
        for w in text.split(' '):
            hot = a <= p + (w[0] == '"') < b; p += len(w) + 1; n = s.d.textlength(w, font=f)
            if x + n > x1: lines.append([]); x = x0
            lines[-1].append((x, w, n, hot)); x += n + sp
        for l in lines:
            for j, (x, w, n, hot) in enumerate(l):
                if hot: s.d.rectangle([x - 8, y - size * .02, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 8), y + size * 1.1], fill=MARK)
            for x, w, n, hot in l: s.d.text((x, y), w, font=f, fill=INK)
            y += int(size * 1.28)
        return y
    def foot(s, y, lines):
        s.rule(y); y += 38
        for l in lines: s.t(L, y, l, 70, MUTE); y += 90
        return y
    def save(s, y, n):
        i = s.i.crop((0, 0, W, y + 40)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{n}', optimize=True); print(n, i.size)
def card():
    c = Card(); b = has('abortion')[0]
    y = c.title('FEMINIST BOOKS FOR CHILDREN, LIST FOR 2026', ['A five-year-old needs a', 'bedtime story, not a movement'], 236)
    c.t(L, y, 'A committee of the American Library Association picked:', 92, INK, 650); y += 165; top = y
    c.t(L + 10, y, 'for ages', 130, INK2, 500); c.t(L, y + 100, b['age_from'] + '-' + b['age_to'], 470, ACCT, 700); c.t(L + 15, y + 640, "the committee's own ages", 84, INK2); x = 1290
    c.d.rectangle([x - 75, top + 12, x - 59, top + 770], fill=ACC)
    y = c.marked(y, '"' + b['title'] + '"', b['title'], 158, x) + 45
    y = c.marked(y, '"' + quote(b['order']) + '"', 'conversations with children about abortions.', 104, x); y = max(y, top + 790) + 85
    c.t(L, y, "The committee's rule for feminist books for children:", 92, INK, 650); y += 150; top = y
    q = next(q['exact_words'] for q in QUO if q['source_key'] == 'criteria')
    y = c.marked(y, '"' + q + '"', "they don't leave the reader to guess.", 128, L + 75); c.d.rectangle([L, top + 8, L + 16, y - 15], fill=ACC)
    y = c.foot(y + 60, ("One committee's list, 80 books for ages 0 to 18. No library has to buy them.", "Sources: American Library Association, 2026 Rise: A Feminist Book Project List;", "Rise Book Criteria, updated March 4, 2026."))
    c.save(y, 'CARD.png')
def card2():
    c = Card(); y = c.title('FEMINIST BOOKS FOR CHILDREN, LIST FOR 2026', ['80 book descriptions for', 'children, not a single baby'], 250)
    c.t(L, y - 15, "What the committee's 80 descriptions mention, one square a book", 84, INK2); y += 150
    for w, name, say in (('abortion', 'Abortion', 'for ages 5 to 10'), ('pregnancy', 'Pregnancy', '"devastated", "ruins her plans", "a plot involving pregnant girls"'), ('marriage', 'Marriage', '"forced", "arranged", "instead of marriage"'), ('baby', 'A baby', 'not in any of the 80')):
        n = len(has(w)); f = font('i', 250, 700); c.t(L, y - 40, str(n), 250, ACCT if n else INK, 700)
        c.t(L + 290, y - 5, name, 118, INK, 700); c.t(L + 290, y + 137, say, 84, INK2)
        s, g = 27.2, 7
        for k in range(len(BOOKS)):
            x = L + k * (s + g); c.d.rectangle([x, y + 270, x + s, y + 330], fill=ACCT if k < n else '#e4ddcf')
        y += 470
    y = c.foot(y, ("Counted in the list's short descriptions, not in the books themselves. The list", "for 2022 had a mother who gets ready for her new baby. Source: American Library", "Association, 2026 Rise: A Feminist Book Project List."))
    c.save(y, 'CARD_2.png')
card(); card2()
