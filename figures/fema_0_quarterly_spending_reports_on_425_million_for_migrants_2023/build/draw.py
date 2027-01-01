#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/passages.tsv (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, COLLECTED, words, mil, show
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#ffe27a'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 3750), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, k='i', a='la'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= 3750, ('runs out', txt, b); return b
    def head(s, kick, title, z=236):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, 'n'); y += int(z * 1.05)
        return y + 50
    def marked(s, y, text, marks, size, x0, x1=R):
        spans = [(text.index(m), text.index(m) + len(m)) for m in marks]; f = font('n', size, 500); g = font('n', size, 700); sp = s.d.textlength(' ', font=f); lines = [[]]; x = x0; p = 0
        for w in text.split(' '):
            hot = any(a <= p + (w[0] == '"') < b for a, b in spans); p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
            if x + n > x1: lines.append([]); x = x0
            lines[-1].append((x, w, n, hot)); x += n + sp
        for l in lines:
            for j, (x, w, n, hot) in enumerate(l):
                if hot: s.d.rectangle([x - 8, y - size * .02, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 8), y + size * 1.12], fill=MARK)
            for x, w, n, hot in l: s.d.text((x, y), w, font=g if hot else f, fill=INK)
            y += int(size * 1.28)
        return y
    def said(s, y, who, text, marks, size):
        if who: s.t(L, y, who, 84, INK2, 600); y += 135
        top = y; y = s.marked(y, '"' + text.replace('\u2019', "'") + '"', marks, size, L + 75); s.d.rectangle([L, top + 8, L + 16, y - 15], fill=ACC); return y + 45
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 36
        for l in src: s.t(L, y, l, 70, MUTE); y += 88
        s.i = s.i.crop((0, 0, W, y + 35)); assert s.i.height <= 1.25 * W, s.i.height
    def save(s, n): s.i.save(f'{ROOT}/{n}', optimize=True); print(n, s.i.size)
def card1():
    c = Card(); y = c.head('Federal Emergency Management Agency (FEMA)', ['FEMA collected zero quarterly', 'spending reports on $425 million', 'in migrant aid'])
    y += 20; b = y + 400
    c.t(L, b, f'${show(mil("award_efsp_2023"))} million', 300, INK, 700, a='ls'); c.t(2130, b, str(COLLECTED), 480, ACCT, 700, a='ls')
    c.t(L + 8, b + 130, 'awarded for fiscal 2023', 88, INK2, 600, a='ls'); c.t(2130, b + 130, 'quarterly reports', 88, INK2, 600, a='ls'); c.t(2130, b + 232, 'collected', 88, INK2, 600, a='ls')
    y = b + 325
    y = c.said(y, "Homeland Security's inspector general, April 22, 2026:", words('zero'), ['did not collect any quarterly reports'], 124)
    y = c.said(y + 5, None, words('cannot_verify'), ['cannot verify that $425 million'], 124)
    c.foot(y + 15, ['EFSP-H: the migrant part of the Emergency Food and Shelter Program. The Board: the', 'national board that paid out the money, chaired by a FEMA official. Auditors: $425 million', 'unsupported, $0 ineligible. Final reports were due after the spending closed.', 'Source: inspector general, report OIG-26-04, pages 2, 3, 5, 17 and 20.']); c.save('CARD.png')
def card2():
    c = Card(); y = c.head('FEMA and the auditors, 2023 and 2026', ["FEMA's fix was quarterly spending", "reports, and it didn't collect one"])
    y = c.said(y + 30, "FEMA on the new quarterly reports, in the audit of March 2023:", words('promise'), ['reducing risk and increasing transparency'], 124)
    y = c.said(y + 30, "FEMA on the auditors' call for more oversight, same audit:", words('ask_close'), ['implemented and closed'], 124)
    y = c.said(y + 30, 'The auditors, April 2026:', words('zero').split('spent, ')[1], ['did not collect any quarterly reports'], 124)
    c.foot(y + 15, ['The Board: the national board that paid out the money. FEMA had one of its seven votes', 'and the chair. The recommendation was closed. Last quotation: second half of a sentence.', 'Source: inspector general, OIG-23-20, pages 18 and 19; OIG-26-04, pages 2, 4 and 5.']); c.save('CARD_2.png')
card1(); card2()
