#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/passages.tsv (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, P, straight, facts
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#ffe17a'
W, L, R = 3000, 135, 2865
F = dict(facts())
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, k='i', a='la'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b); return b
    def kick(s, txt): s.t(L, 95, txt.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE)
    def marked(s, y, text, marks, size, x0, x1=R):
        """the passage word for word, the marked words on yellow"""
        spans = [(text.index(m), text.index(m) + len(m)) for m in marks]; f = font('n', size, 500); g = font('n', size, 700); sp = s.d.textlength(' ', font=f); lines = [[]]; x = x0; p = 0
        for w in text.split(' '):
            hot = any(a <= p + (w[0] == '"') < b for a, b in spans); p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
            if x + n > x1: lines.append([]); x = x0
            lines[-1].append((x, w, n, hot)); x += n + sp
        for l in lines:
            for j, (x, w, n, hot) in enumerate(l):
                if hot: s.d.rectangle([x - 8, y - size * .02, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 8), y + size * 1.08], fill=MARK)
            for x, w, n, hot in l: s.d.text((x, y), w, font=g if hot else f, fill=INK)
            y += int(size * 1.26)
        return y
    def foot(s, y, src, n):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 36
        for l in src: s.t(L, y, l, 70, MUTE); y += 88
        i = s.i.crop((0, 0, W, y + 36)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{n}', optimize=True); print(n, i.size)
def part(key, words):
    t = straight(P[key]); assert words in t, words; return '"' + words + '"'
def card1():
    c = Card(); c.kick('FDA warning letter to Novo Nordisk, March 5, 2026')
    n = str(F['of them a death on semaglutide']); b = c.t(L - 12, 290, n, 800, ACCT, 700, 'i', 'lt'); y = 285
    for l in ('death reports got', 'stuck at the maker', 'of semaglutide'): c.t(b[2] + 90, y, l, 216, INK, 650, 'n'); y += 222
    y += 90
    for who, q, m, then in (
        ("A doctor reported a patient's suicide", part('case_1079792', 'As of the date of issuance of this letter, this case has not been submitted to FDA.'), ['this case has not been submitted to FDA'], None),
        ("A consumer reported a man's death", part('case_1342548', 'you invalidated the case because you failed to capture the patient identifier.'), ['you invalidated the case'], 'The FDA got it only after its inspectors brought it up.'),
        ("Somebody not in a health profession reported a death", part('case_1171264', 'This case was closed without your reporting it to FDA.'), ['closed without your reporting it to FDA'], None)):
        c.t(L, y, who, 98, INK, 650); y += 145; top = y; y = c.marked(y, q, m, 132, L + 75)
        if then: y += 12; c.t(L + 75, y, then, 88, INK2); y += 118
        c.d.rectangle([L, top + 8, L + 16, y - 15], fill=ACC); y += 70
    c.foot(y, ("The FDA gives these as examples, not as a count of all reports. A report doesn't", "prove that the drug caused the death. Source: FDA, warning letter 717576 to", "Novo Nordisk Inc., March 5, 2026, sections 1(b) and 2. \"You\" is Novo Nordisk."), 'CARD.png')
def card2():
    c = Card(); c.kick('FDA warning letter to Novo Nordisk, March 5, 2026'); y = 265
    for l in ('A doctor reported a suicide.', 'Novo documented 0 of 2 follow-ups'): c.t(L, y, l, 164, INK, 650, 'n'); y += 180
    y += 60; a, b = F["attempts documented for the doctor's report"], F["follow-up attempts that Novo's own procedure required when a death is reported"]
    z = c.t(L - 10, y, f'{a} of {b}', 430, ACCT, 700, 'i', 'lt')
    for j, l in enumerate(("attempts to find out more", "were documented. Novo's own", "procedure required two", "when a death is reported.")): c.t(z[2] + 90, y - 18 + j * 112, l, 90, INK2)
    y += 520; c.t(L, y, 'What the FDA wrote to Novo Nordisk', 98, INK, 650); y += 150; top = y
    t = straight(P['case_1079792']); y = c.marked(y, '"' + t[t.index('you failed to promptly'):] + '"', ['You failed to document any attempt', 'this case has not been submitted to FDA'], 124, L + 75)
    c.d.rectangle([L, top + 8, L + 16, y - 15], fill=ACC); y += 70
    c.foot(y, ("A report doesn't prove that the drug caused the death. In January 2026 the FDA found", "no higher risk of suicidal thoughts with this kind of drug. Sources: FDA, warning letter", "717576, March 5, 2026, section 2; FDA safety communication, January 13, 2026."), 'CARD_2.png')
card1(); card2()
