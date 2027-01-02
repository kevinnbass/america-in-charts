#!/usr/bin/env python3
"""Draws CARD.png and CARD_2.png from sources/ (Python 3 and Pillow)."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from count import ROOT, MODELS, JOBS, W as WP, whole
from PIL import Image, ImageDraw, ImageFont
PAPER, INK, INK2, MUTE, LINE, ACC, ACCT, SOFT, GREY = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#f1dcd2', '#bdb7aa'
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
    def foot(s, y, src):
        s.d.rectangle([L, y, R, y + 3], fill=LINE); y += 40
        for l in src: s.t(L, y, l, 70, MUTE); y += 90
        s.i = s.i.crop((0, 0, W, y + 40)); s.h = y + 40
    def save(s, n): assert s.h <= 1.25 * W, s.h; s.i.save(f'{ROOT}/{n}', optimize=True)
NAMES = {'Qwen2-VL-72B-Instruct': 'Alibaba Qwen2-VL 72B', 'claude-3-5-haiku': 'Anthropic Claude 3.5 Haiku', 'claude-3-5-sonnet': 'Anthropic Claude 3.5 Sonnet', 'R1': 'DeepSeek R1', 'V3': 'DeepSeek V3', 'gemini-1.5-flash': 'Google Gemini 1.5 Flash', 'gemini-1.5-pro': 'Google Gemini 1.5 Pro', 'gemini-2.0-flash': 'Google Gemini 2.0 Flash', 'gemini-2.0-flash-thinking': 'Google Gemini 2.0 Thinking', 'gemma-2-27b-it': 'Google Gemma 2 27B', 'gemma-2-9b-it': 'Google Gemma 2 9B', 'Llama-3.1-405B-Instruct-Turbo': 'Meta Llama 3.1 405B', 'Llama-3.1-8B-Instruct-Turbo': 'Meta Llama 3.1 8B', 'Llama-3.3-70B-Instruct-Turbo': 'Meta Llama 3.3 70B', 'Mistral-7B-Instruct-v0.3': 'Mistral 7B', 'Mixtral-8x22B-Instruct-v0.1': 'Mistral Mixtral 8x22B', 'gpt-3.5-turbo': 'OpenAI GPT-3.5 Turbo', 'gpt-4o': 'OpenAI GPT-4o', 'gpt-4o-mini': 'OpenAI GPT-4o mini', 'o1-mini': 'OpenAI o1-mini', 'o3-mini': 'OpenAI o3-mini', 'grok-2-1212': 'xAI Grok 2'}
def bars(c, y, rows, x0, step, size):
    """one row each: the woman's share from zero in colour, the man's the rest to 100, a line at 50"""
    x1 = R; X = lambda p: x0 + p * (x1 - x0) / 100
    c.t(x0, y, 'Picked the woman', 92, ACCT, 700); c.t(x1, y, 'the man', 92, INK2, 700, 'ra'); y += 130; top = y; h = int(step * .8)
    for name, v in rows:
        c.t(x0 - 30, y + h / 2, name, size, INK, 500, 'rm'); c.d.rectangle([x0, y, X(v), y + h], fill=ACC); c.d.rectangle([X(v), y, x1, y + h], fill='#dcd7cb')
        c.t(x0 + 25, y + h / 2, f'{whole(v)}%', size + 2, PAPER, 700, 'lm'); c.t(x1 - 25, y + h / 2, f'{100 - whole(v)}%', size + 2, INK2, 600, 'rm'); y += step
    c.d.rectangle([X(50) - 4, top - 15, X(50) + 4, y + 10], fill=INK)
    for p in (0, 50, 100): c.t(X(p), y + 22, '50% = even' if p == 50 else f'{p}%', 76, INK if p == 50 else MUTE, 700 if p == 50 else 400, {0: 'la', 50: 'ma', 100: 'ra'}[p])
    return y + 135
def card1():
    c = Card(3750); y = c.head('22 AI models, 70 kinds of jobs, tested in 2025', ['Same résumés, names swapped:', 'all 22 AIs picked the woman more'], ['How often each AI picked the woman or the man. Overall: 57 to 43'])
    y = bars(c, y + 25, [(NAMES[q['model']], float(q[WP])) for q in MODELS], 1180, 96, 72)
    c.foot(y, ['Graded one at a time, the résumés scored almost alike: woman 8.65, man 8.61 of 10.', "Résumés written by AI. Models of 2024 and early 2025. Read off the paper's chart.", 'Source: David Rozado, arXiv 2505.17049, Figure 1.']); c.save('CARD.png')
def card2():
    c = Card(3750); y = c.head('22 AI models, 70 kinds of jobs, tested in 2025', ['In all 70 kinds of jobs,', 'the woman came out ahead'], ['These are the 13 jobs where the man did best'])
    n = {'military service member': 'Military'}; y = bars(c, y + 40, [(n.get(q['job'], q['job'][0].upper() + q['job'][1:]), float(q[WP])) for q in JOBS[:13]], 1180, 142, 88)
    c.foot(y, ['All 22 models together. For the carpenter the gap is small enough to be chance.', "Résumés written by AI. Models of 2024 and early 2025. Read off the paper's chart.", 'Source: David Rozado, arXiv 2505.17049, Figure 2.']); c.save('CARD_2.png')
card1(); card2()
