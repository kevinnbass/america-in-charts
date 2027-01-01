#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png out of sources/passages.tsv (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, words, NEW, APRIL
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#ffe16b'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.i = Image.new('RGB', (W, 4200), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, k='i', a='la'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40, ('runs out', txt, b); return b
    def head(s, kick, title):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        return y + 75
    def passage(s, y, label, text, marks, size):
        """the words of the report, the key words marked in yellow"""
        s.t(L, y, label, 84, INK2, 600); y += 135; top = y; x0 = L + 75; f = font('n', size, 500); g = font('n', size, 700); sp = s.d.textlength(' ', font=f)
        text = '"' + text + '"'; spans = [(text.index(m), text.index(m) + len(m)) for m in marks]; lines = [[]]; x = x0; p = 0
        for w in text.split(' '):
            hot = next((i for i, (a, b) in enumerate(spans) if a < p + len(w) and p < b), None); p += len(w) + 1; n = s.d.textlength(w, font=f if hot is None else g)
            if x + n > R: lines.append([]); x = x0
            lines[-1].append((x, w, n, hot)); x += n + sp
        for l in lines:
            for j, (x, w, n, hot) in enumerate(l):
                if hot is not None: s.d.rectangle([x - 10, y + size * .02, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] == hot else 10), y + size * 1.12], fill=MARK)
            for x, w, n, hot in l: s.d.text((x, y), w, font=f if hot is None else g, fill=INK)
            y += int(size * 1.3)
        s.d.rectangle([L, top + 8, L + 18, y - 10], fill=ACC); return y + 75
    def big(s, y, num, size, l1, l2):
        b = s.t(L - 8, y + size, num, size, ACCT, 700, a='ls'); x = b[2] + 75; m = (b[1] + b[3]) // 2
        s.t(x, m - 18, l1, 124, INK, 650, a='ls'); s.t(x, m + 112, l2, 92, INK2, 400, a='ls'); return b[3] + 95
    def foot(s, y, src, name):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        i = s.i.crop((0, 0, W, y + 40)); assert i.height <= 1.25 * W, i.height; i.save(f'{ROOT}/{name}', optimize=True); print(name, i.size)
def card():
    c = Card(); y = c.head('Department of Veterans Affairs (VA), 2022 and 2023', ['The VA paid $11.2 million for', 'suicide hotline backup it never got'])
    y = c.passage(y, "The VA's inspector general, September 2026, page 6:", words('paid'), ['VA paid about $11.2 million', 'the contractor did not provide.'], 168)
    y = c.big(y, str(NEW), 620, 'calls were sent to that backup', 'in almost a year. Probably neither was answered.')
    c.foot(y, ["The Veterans Crisis Line had its own staff, and a backup of its own that wasn't finished.", 'The inspector general went through all 13 bills for the backup.', 'Source: VA Office of Inspector General, report 23-03464-146, pages 2, 6, 10 and 15.'], 'CARD.png')
def card_2():
    c = Card(); y = c.head('Backup for the Veterans Crisis Line', ['The VA knew in November 2022.', 'It renewed in April 2023.'])
    y = c.passage(y, 'The meeting of November 2, 2022, page 8:', words('notes'), ['the contractor could not provide backup responder services'], 138)
    y = c.passage(y, 'Five months later, page 11:', words('renewed').split(', meeting')[0], ['continue the contract on April 5, 2023'], 138)
    y = c.big(y, f'${APRIL / 1e6:.1f}M', 330, 'paid by the end of that April', "for backup that wasn't received")
    c.foot(y, ["Authority to operate: the VA's security approval for a system. $9.2M is rounded.", 'The VA speaks of an error on a checklist, not of a systemic breakdown.', 'Source: VA Office of Inspector General, report 23-03464-146, September 1, 2026.'], 'CARD_2.png')
card(); card_2()
