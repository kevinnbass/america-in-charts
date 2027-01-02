#!/usr/bin/env python3
"""python3 build/cut.py DIARY.pdf : cuts the words of the card out of page 985 of the released diary into sources/diary_words.png and .tsv.
Needs poppler (pdftotext, pdftoppm) and Pillow. The two names are not cut out: the card prints the office in their place."""
import csv, html, io, os, re, subprocess, sys
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); DPI = 900; PAGE = '985'
PARTS = (('A', 'Kevin told me that Ashish is really trying to manipulate what Kevin says regarding the health of the president'),
         ('B', 'Ashish did not like the use of the word “malaise” which was the exact word the president used to describe how he felt. Ashish was afraid that that word would bring up recall of president Jimmy Carter'))
OFFICE = {'Kevin': 'the doctor', 'Ashish': 'the coordinator'}
def main(pdf):
    raw = subprocess.run(['pdftotext', '-f', PAGE, '-l', PAGE, '-bbox', pdf, '-'], capture_output=True, text=True, check=True).stdout
    box = [(html.unescape(m[5]), *map(float, m.groups()[:4])) for m in re.finditer(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word>', raw)]
    page = Image.open(io.BytesIO(subprocess.run(['pdftoppm', '-f', PAGE, '-l', PAGE, '-r', str(DPI), '-gray', pdf], capture_output=True, check=True).stdout))
    names = [b[0] for b in box]; k = DPI / 72; rows = []; cuts = []; x = 0
    for part, text in PARTS:
        w = text.split(); at = [i for i in range(len(names)) if names[i:i + len(w)] == w]; assert len(at) == 1, (part, at)
        for n, (t, x0, y0, x1, y1) in enumerate(box[at[0]:at[0] + len(w)]):
            if t in OFFICE: rows.append((part, n, 'office', OFFICE[t], 0, 0)); continue
            c = page.crop((round((x0 - .25) * k), round(y0 * k), round((x1 + .25) * k), round(y1 * k))); rows.append((part, n, 'scan', t, x, c.width)); cuts.append((x, c)); x += c.width
    s = Image.new('L', (x, max(c.height for _, c in cuts)), 255)
    for a, c in cuts: s.paste(c, (a, 0))
    s.save(f'{ROOT}/sources/diary_words.png', optimize=True)
    with open(f'{ROOT}/sources/diary_words.tsv', 'w', encoding='utf-8') as f: f.write('part\torder\tkind\tword\tx\twidth\n' + ''.join('\t'.join(map(str, r)) + '\n' for r in rows))
    print(s.size, len(rows), 'words')
if __name__ == '__main__': main(sys.argv[1])
