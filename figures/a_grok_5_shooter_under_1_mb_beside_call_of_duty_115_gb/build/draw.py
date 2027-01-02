"""draw.py OUT.png : two squares to one scale, the space that Call of Duty asks for and the size of the game that Grok 5 built; letters and colors of bigcard.py"""
import csv, math, sys
from pathlib import Path
sys.dont_write_bytecode = True
H = Path(__file__).resolve().parent; sys.path.insert(0, str(H))
from PIL import Image, ImageDraw
from bigcard import font, PAPER, INK, SEC, RUST, GRAY, W, L
V = {r['what']: int(r['bytes']) for r in csv.DictReader(open(H.parent/'sources/sizes.tsv', encoding='utf-8'), delimiter='\t')}
SIDE = 1900; small = SIDE*math.sqrt(V['grok_5_game']/V['call_of_duty'])      # one scale: area is size
def card():
    im = Image.new('RGB', (W, 3180), PAPER); d = ImageDraw.Draw(im); t = lambda x, y, s, f, c, a='ls': d.text((x, y), s, font=f, fill=c, anchor=a)
    f = font(196, 650, True); t(L, 260, 'A Grok 5 shooter: ', f, INK); t(L+f.getlength('A Grok 5 shooter: '), 260, 'under 1 MB.', f, RUST); t(L, 464, 'Call of Duty: 115 GB.', f, INK)
    t(L, 590, 'Two video games, drawn to one scale: the area is the size', font(78, 520), SEC)
    y = 720; d.rectangle([L, y, L+SIDE, y+SIDE], fill=GRAY); t(L+SIDE/2, y+SIDE/2-20, '115 GB', font(330, 650, True), INK, 'mm'); t(L+SIDE/2, y+SIDE/2+220, 'the space Call of Duty asks for', font(84, 600), INK, 'mm')
    cx, cy = 2480, y+SIDE-330; d.ellipse([cx-120, cy-120, cx+120, cy+120], outline=RUST, width=8); s = small/2; d.rectangle([cx-s, cy-s, cx+s, cy+s], fill=RUST)
    t(cx, cy-420, '0.87 MB', font(170, 650, True), RUST, 'mm'); t(cx, cy-280, "the dot in the ring:", font(76, 600), RUST, 'mm'); t(cx, cy-190, "Grok 5\u2019s game", font(76, 600), RUST, 'mm')
    k = font(56, 500)
    for i, s in enumerate(('The games are of different kinds: a big modern production, and a small one for the browser with 4 missions and',
        '9 weapons. Only the size is compared, and it differs 132,000 times. Sources: Steam, \u201c115 GB available space\u201d;', "the game\u2019s own page, all its files together 870,336 bytes, measured January 2, 2027.")): t(L, 2800+76*i, s, k, SEC)
    return im.crop((0, 0, W, 3030))
if __name__ == '__main__': im = card(); im.save(sys.argv[1], optimize=True); print(im.size, 'small square', round(small, 2))
