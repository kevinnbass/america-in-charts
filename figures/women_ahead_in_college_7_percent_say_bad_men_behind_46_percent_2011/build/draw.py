#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, ROWS, WORDS
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, BAD, GOOD, PALE, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#9a3e20', '#8f897c', '#e6e1d6', '#bdb7aa'
W, L, R = 3000, 135, 2865
def font(kind, size, wt=400):
    f = ImageFont.truetype(os.path.join(ROOT, 'build', 'fonts', ('newsreader' if kind == 'n' else 'inter') + '.woff2'), size); f.set_variation_by_axes([wt, 60] if kind == 'n' else [28, wt]); return f
class Card:
    def __init__(s, h): s.i = Image.new('RGB', (W, h), PAPER); s.d = ImageDraw.Draw(s.i); s.h = h
    def t(s, x, y, txt, size, col=INK, wt=400, a='la', k='i'):
        f = font(k, size, wt); s.d.text((x, y), txt, font=f, fill=col, anchor=a); b = s.d.textbbox((x, y), txt, font=f, anchor=a); assert b[0] >= 40 and b[2] <= W - 40 and b[3] <= s.h, ('runs out', txt, b); return b
    def head(s, kick, title, sub):
        s.t(L, 95, kick.upper(), 72, MUTE, 600); s.d.rectangle([L, 205, R, 208], fill=LINE); y = 255; z = 236
        while max(s.d.textlength(l, font=font('n', z, 650)) for l in title) > R - L: z -= 2
        for l in title: s.t(L, y, l, z, INK, 650, k='n'); y += int(z * 1.05)
        y += 30
        for l in sub: s.t(L, y, l, 84, INK2); y += 108
        return y
    def words(s, y, txt, strong, size=118, lead=150):
        """a sentence word for word, wrapped, with one run of words in bold"""
        i = txt.index(strong); part = [(w, False) for w in txt[:i].split()] + [(w, True) for w in strong.split()] + [(w, False) for w in txt[i + len(strong):].split()]; x = L; gap = size * .27
        for w, b in part:
            f = font('i', size, 750 if b else 400); n = s.d.textlength(w, font=f)
            if x + n > R: x = L; y += lead
            s.d.text((x, y), w, font=f, fill=INK if b else INK2, anchor='la'); x += n + gap
        return y + lead
    def bar(s, y, h, label, v, col, ink, size, x0=700, full=64):
        s.t(x0 - 40, y + h / 2, label, min(size, 118), ink, 700 if size > 110 else 400, 'rm'); x = x0 + v / full * (R - x0); s.d.rectangle([x0, y, x, y + h], fill=col); s.t(x + 34, y + h / 2, f'{v}%', size, ink, 700 if size > 110 else 400, 'lm'); return y + h
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        s.i = s.i.crop((0, 0, W, y + 40)); s.h = y + 40
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True)
ASK = (('women_ahead', 'women are more likely than men'), ('men_behind', 'men are less likely than women'))
def card1():
    c = Card(4200); y = c.head('College degrees, United States, March 2011', ['Women ahead: 7% called it bad.', 'Men behind: 46% did.'], ['Two groups of people, a week apart. Each heard one of these sentences', 'and was asked if this is "a good thing for our society, a bad thing,', 'or doesn\'t it make much difference?"']) + 50
    for q, strong in ASK:
        c.d.rectangle([L, y, R, y + 3], fill=LINE); y += 55; y = c.words(y, '"' + WORDS['question_' + q].split('. ')[0] + '."', strong) + 35; g, b, n = ROWS[q, 'All']; top = y
        y = c.bar(y, 180, 'Good', g, GOOD, INK2, 170) + 24; y = c.bar(y, 180, 'Bad', b, BAD, BAD, 170) + 24; y = c.bar(y, 64, 'No difference', n, PALE, MUTE, 76); c.d.rectangle([697, top - 10, 700, y + 10], fill=GREY); y += 75
    c.foot(y, ['1,374 people were asked March 15-22, 768 others March 23-29, by phone. The few', 'who didn\'t know or didn\'t answer are left out. Pew: "the two questions have the', 'same meaning". Source: Pew Research Center, August 17, 2011.']); c.save('CARD.png')
def card2():
    c = Card(4200); y = c.head('College degrees, United States, March 2011', ['Even among men, "bad" was 5%', 'one way, 43% the other'], ['Share who called it a bad thing for our society, by the sentence', 'that they heard. Two groups of people, a week apart.']) + 50
    for g in ('Men', 'Women'):
        c.d.rectangle([L, y, R, y + 3], fill=LINE); y += 55; c.t(L, y, f'{g} who were asked', 118, INK, 700); y += 190; top = y
        for (q, _), lab, col, ink in zip(ASK, ('Women ahead', 'Men behind'), ('#e9b9a5', BAD), (INK2, BAD)): y = c.bar(y, 200, lab, ROWS[q, g][1], col, ink, 170, 985) + 28
        c.d.rectangle([982, top - 10, 985, y - 18], fill=GREY); y += 50
    c.foot(y, ['"Women ahead": "women are more likely than men these days to get a college degree".', '"Men behind": "men are less likely than women these days to get a college degree".', 'Source: Pew Research Center, August 17, 2011, pages 7 and 8.']); c.save('CARD_2.png')
card1(); card2()
