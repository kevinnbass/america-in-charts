"""Cuts the three passages out of the saved slides and marks them. python3 -IB build/crops.py SLIDES.pdf (needs pdftoppm)"""
import io
import subprocess
import sys
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw
OUT = Path(__file__).resolve().parent/'crops'
# points of the slide drawn at 300 dots an inch: cut-out, how many times enlarged, marks, white covers (logo, web address, slide number, a corner of the pyramid)
CUTS = {'pyramid.png': (17, (566, 388, 2018, 1160), 2, [(586, 1097, 860, 1124), (586, 1125, 730, 1153)], [(1870, 1090, 2018, 1164), (566, 1154, 838, 1164), (1200, 1159, 1340, 1164)]),
        'voters.png': (17, (576, 1004, 868, 1155), 6, [(586, 1097, 860, 1123), (586, 1125, 730, 1151)], [(834, 1125, 868, 1155), (861, 1097, 868, 1155)]),
        'maralago.png': (16, (676, 536, 1690, 624), 4, [(754, 584, 1680, 621)], [])}


def cut(pdf):
    pages = {}
    for name, (n, box, k, marks, covers) in CUTS.items():
        if n not in pages:
            raw = subprocess.run(['pdftoppm', '-r', '300', '-f', str(n), '-l', str(n), '-png', str(pdf)], capture_output=True, check=True).stdout
            pages[n] = Image.open(io.BytesIO(raw)).convert('RGB')
        im = pages[n].copy()
        d = ImageDraw.Draw(im)
        for c in covers:
            d.rectangle(c, fill='white')
        im = im.crop(box)
        im = im.resize((im.width*k, im.height*k), Image.Resampling.BICUBIC)
        tint = Image.new('RGB', im.size, 'white')
        d = ImageDraw.Draw(tint)
        m = [tuple((v-box[i % 2])*k for i, v in enumerate(r)) for r in marks]
        for r in m:
            d.rectangle(r, fill=(247, 205, 186))
        im = ImageChops.multiply(im, tint)
        d = ImageDraw.Draw(im)
        for a, _, c, e in m:
            d.rectangle((a, e-k, c, e), fill='#b23a14')
        yield name, im


if __name__ == '__main__':
    OUT.mkdir(exist_ok=True)
    for name, im in cut(sys.argv[1]):
        im.save(OUT/name)
        print(name, im.size)
