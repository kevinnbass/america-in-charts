#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/passages.tsv (Python 3 and Pillow)."""
import os, sys
sys.dont_write_bytecode = True
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, N, words
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, GREY, MARK = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#bdb7aa', '#fbe17a'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s): s.h = 3750; s.i = Image.new('RGB', (W, s.h), PAPER); s.d = ImageDraw.Draw(s.i)
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.h, ('runs out', txt, b); return b
    def head(s, kick, title, sub):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        y += 30
        for l in sub: s.t(L, y, l, 84, INK2); y += 108
        return y
    def marked(s, y, text, mark, size, x0, x1=R):
        a = text.index(mark); b = a + len(mark); f = font('n', size, 500); g = font('n', size, 700); sp = s.d.textlength(' ', font=f); lines = [[]]; x = x0; p = 0
        for w in text.split(' '):
            hot = a <= p < b; p += len(w) + 1; n = s.d.textlength(w, font=g if hot else f)
            if x + n > x1: lines.append([]); x = x0
            lines[-1].append((x, w, n, hot)); x += n + sp
        for l in lines:
            for j, (x, w, n, hot) in enumerate(l):
                if hot: s.d.rectangle([x - 8, y - size * .02, x + n + (sp + 1 if j + 1 < len(l) and l[j + 1][3] else 8), y + size * 1.1], fill=MARK)
            for x, w, n, hot in l: s.d.text((x, y), w, font=g if hot else f, fill=INK)
            y += int(size * 1.26)
        return y
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        s.i = s.i.crop((0, 0, W, y + 40)); s.h = y + 40
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True); print(n, s.i.size)
KICK = 'Omaha VA Medical Center, March 7 to April 11, 2024'
def card1():
    c = Card(); y = c.head(KICK, [f"The limit was {N['limit_specialty']} days.", f"Omaha's VA filled in day {N['day_filled_in']}."], ["If a veterans hospital couldn't see a veteran within 28 days, the veteran", 'could choose an outside specialist. Day 29 on the referral shut that door.']) + 80
    c.t(L, y, "The VA's inspector general:", 92, INK, 700); y += 145; top = y
    y = c.marked(y, '"' + words('restriction') + '"', "an artificial restriction on veterans' access to community care", 142, L + 75); c.d.rectangle([L, top + 8, L + 16, y - 25], fill=ACC)
    c.t(L + 75, y + 15, 'Community care: an outside doctor, paid by the VA.', 76, INK2); y += 230
    b = c.t(L - 10, y, f"{N['veterans']:,}", 400, ACCT, 700); x = b[2] + 80; m = b[1] - 5
    for i, (l, w, k) in enumerate((('veterans had a referral', 700, INK), ('with day 29 on it', 700, INK), (f"{N['veterans_other_way']:,} of them could go", 400, INK2), ('outside for another reason', 400, INK2))): c.t(x, m + 88 * i, l, 82, k, w)
    c.foot(y + 530, ["Day 29 is the requested date, not the appointment. Some doctors may have", "chosen it themselves. The hospital's review of 489 patients found no harm from delay.", 'Source: VA Office of Inspector General, 24-02356-58, April 10, 2025, pp. 14, 21, 34.']); c.save('CARD.png')
def card2():
    c = Card(); y = c.head('Omaha VA Medical Center, 2024', ['Day 29 on referrals: 1.6% before,', '28.7% with the setting'], ['Share of referrals with day 29 as the requested date. The limit for', 'specialty care was 28 days.']) + 110
    for l, sub, p, hot in (('Before March 7', 'The doctor had to enter a date', N['share_before'], False), ('March 7 to April 11', 'The computer filled in day 29', N['share_during'], True)):
        c.t(L, y, l, 104, INK, 700); c.t(L, y + 130, sub, 84, INK2); y += 270; x = L + p / 30 * (R - L); c.d.rectangle([L, y, x, y + 330], fill=ACCT if hot else GREY)
        c.t(x - 50 if hot else x + 50, y + 165, f'{p}%', 250, PAPER if hot else INK, 700, 'rm' if hot else 'lm'); y += 470
    c.foot(y + 10, ["Bars start at zero. Doctors could overwrite the date, and some did. The report doesn't", 'give the share after April 11, or the number of all referrals.', 'Source: VA Office of Inspector General, review 24-02356-58, April 10, 2025, pp. 19, 21.']); c.save('CARD_2.png')
card1(); card2()
