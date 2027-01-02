#!/usr/bin/env python3
"""Cuts the nine lines with the word "men" out of the two platform PDFs and marks the word in yellow (needs PyMuPDF and Pillow).
  python3 build/crops.py DEMOCRATS.pdf REPUBLICANS.pdf   writes sources/crops/*.png"""
import os, sys
import pymupdf
from PIL import Image, ImageChops
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); Z = 9
# file, party, page of the PDF, first and last words of the piece, words to mark
CUT = [('d47', 0, 47, 'three-quarters', 'men', ['were', 'men']), ('d57', 0, 57, 'donation', 'men.', ['men.']),
       ('d76', 0, 76, 'the', 'uniform', ['men']), ('d78', 0, 78, 'the', 'women', ['men']),
       ('r02', 1, 2, 'To', 'America', ['Men']), ('r04', 1, 4, 'filled', 'who', ['men']), ('r07', 1, 7, 'KEEP', 'SPORTS', ['MEN']),
       ('r20', 1, 20, 'Our', 'women', ['men']), ('r21', 1, 21, 'We', 'sports,', ['men'])]
def run(files):
    docs = [pymupdf.open(f) for f in files]; os.makedirs(f'{ROOT}/sources/crops', exist_ok=True)
    for name, k, n, first, last, mark in CUT:
        page = docs[k][n - 1]; W = page.get_text('words'); hits = [i for i, w in enumerate(W) if w[4].strip('.,').lower() == 'men']
        assert len(hits) == 1, (name, len(hits)); h = hits[0]
        a = max(i for i in range(h + 1) if W[i][4] == first); b = min(i for i in range(h, len(W)) if W[i][4] == last); part = W[a:b + 1]
        x0, y0, x1, y1 = min(w[0] for w in part), min(w[1] for w in part), max(w[2] for w in part), max(w[3] for w in part)
        pad = 8 if name == 'r02' else 1.2; clip = pymupdf.Rect(x0 - pad, y0, x1 + pad, y1 + (pad if name == 'r02' else 0))
        p = page.get_pixmap(matrix=pymupdf.Matrix(Z, Z), clip=clip, alpha=False); im = Image.frombytes('RGB', (p.width, p.height), p.samples)
        m = [w for w in W[h - len(mark) + 1:h + 1]]; assert [w[4] for w in m] == mark, (name, m)
        box = [int((m[0][0] - clip.x0 - .8) * Z), int((m[0][1] - clip.y0 + .6) * Z), int((m[-1][2] - clip.x0 + .8) * Z), int((m[0][3] - clip.y0 - .2) * Z)]
        box = [max(0, box[0]), max(0, box[1]), min(im.width, box[2]), min(im.height, box[3])]; q = im.crop(box)
        if name == 'r02':  # white letters on a photograph: dark letters on yellow
            g = q.convert('L').point(lambda v: max(0, min(255, int((v - 200) * 255 / 45)))); q = Image.composite(Image.new('RGB', q.size, '#141413'), Image.new('RGB', q.size, '#ffe04d'), g)
        else: q = ImageChops.multiply(q, Image.new('RGB', q.size, '#ffe04d'))
        im.paste(q, box[:2]); im = im.quantize(64) if name != 'r02' else im.quantize(128)
        im.save(f'{ROOT}/sources/crops/{name}.png', optimize=True); print(name, im.size, ' '.join(w[4] for w in part))
if __name__ == '__main__': run(sys.argv[1:3])
