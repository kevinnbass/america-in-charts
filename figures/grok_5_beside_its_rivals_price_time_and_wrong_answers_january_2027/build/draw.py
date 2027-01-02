"""draw.py card.json OUT.png : the four later cards of this page, in the look and with the letters of bigcard.py.
 title, sub, foot   as in bigcard.py
 bars     {"head": "", "rows": [{"name": "", "note": "small words under the name", "value": 1.0, "label": "59%", "red": true, "thin": true}]}   one scale from zero
 dots     {"from": 1400, "rows": [as in bars]}   for points without a zero of their own: a dot on a line, no bar
 panels   [{"head": "", "rows": [{"name": "", "value": 2.1, "label": "2.1", "red": true}]}]   two, side by side, each with its own scale from zero
The same file always gives the same picture, 3000 pixels wide and at most 1.1 times as tall."""
import json, sys
from pathlib import Path
from PIL import Image, ImageDraw
sys.path.insert(0, str(Path(__file__).resolve().parent))
from bigcard import Card, curl, even, font, lines, words, W, L, R, PAPER, INK, SEC, RULE, RUST, GRAY

def longest(fs, texts, width):
    return next((f for f in fs if max(f.getlength(t) for t in texts) <= width), None) or sys.exit('TOO LONG: '+str(texts))

class Later(Card):
    def head(self):
        d = self.d; self.ops, self.y = [], 60
        f, rs, n = self.fit(d['title'], '*', range(216, 155, -4), 650, True, R-L, 3)
        self.rows(even(words(d['title'], '*'), f, R-L), f, L, round(n*1.04), red=RUST)
        f, rs, n = self.fit(d['sub'], '\0', range(84, 65, -2), 520, False, R-L, 2)
        self.y += 40; self.rows(rs, f, L, round(n*1.3), SEC); self.y += 90
    def bars(self, B):
        rs = B['rows']; nf = longest([font(n, 620) for n in range(104, 69, -2)], [r['name'] for r in rs], 960)
        tf = longest([font(n, 500) for n in range(78, 63, -2)], [r.get('note', '') for r in rs], 960)
        big = font(190, 650, True); low = font(120, 650, True)
        x0 = L+max([nf.getlength(r['name']) for r in rs]+[tf.getlength(r.get('note', '')) for r in rs])+44
        top = max(r['value'] for r in rs); room = R-x0-34-max((low if r.get('thin') else big).getlength(r['label']) for r in rs)
        if B.get('head'):
            f, q, n = self.fit(B['head'], '\0', range(78, 65, -2), 620, False, R-L, 1)
            self.rows(q, f, L, round(n*1.28)); self.y += 50
        for r in rs:
            h = 210 if r.get('thin') else 370; c = RUST if r.get('red') else GRAY; t = RUST if r.get('red') else INK
            x1 = x0+room*r['value']/top; m = self.y+h/2; up = 48 if r.get('note') else 0
            self.ops += [('box', (x0, self.y, x1, self.y+h), c), ('mid', (x0-44, m-up), r['name'], nf, t, 'rm'), ('mid', (x1+34, m), r['label'], low if r.get('thin') else big, t, 'lm')]
            if up: self.ops.append(('mid', (x0-44, m+up), r['note'], tf, SEC, 'rm'))
            self.y += h+80
        self.ops.append(('box', (x0-3, self.y-80-sum((210 if r.get('thin') else 370)+80 for r in rs)+80-20, x0+3, self.y-60), INK)); self.y += 10
    def dots(self, B):
        rs = B['rows']; nf = longest([font(n, 620) for n in range(104, 69, -2)], [r['name'] for r in rs], 960); big = font(170, 650, True)
        x0 = L+max(nf.getlength(r['name']) for r in rs)+70; lo = B['from']; top = max(r['value'] for r in rs)
        room = R-x0-110-max(big.getlength(r['label']) for r in rs)
        for r in rs:
            h = 270; c = RUST if r.get('red') else GRAY; t = RUST if r.get('red') else INK; m = self.y+h/2; x = x0+room*(r['value']-lo)/(top-lo)
            self.ops += [('box', (x0, m-4, R, m+4), RULE), ('dot', (x-62, m-62, x+62, m+62), c), ('mid', (x0-44, m), r['name'], nf, t, 'rm'), ('plate', (x+90, m-20, x+130+big.getlength(r['label']), m+20), PAPER), ('mid', (x+110, m), r['label'], big, t, 'lm')]
            self.y += h
        self.y += 50
    def panels(self, P):
        gap = 200; pw = (R-L-gap)/2; H = 1000; f = longest([font(n, 620) for n in range(84, 65, -2)], [p['head'] for p in P], pw)
        nf = font(100, 620); vf = font(210, 650, True); t = self.y
        for i, p in enumerate(P):
            x = L+i*(pw+gap); self.ops.append(('text', (x, t+84), p['head'], f, INK)); base = t+84+290+H; top = max(r['value'] for r in p['rows']); bw = (pw-120)/2
            for k, r in enumerate(p['rows']):
                a = x+k*(bw+120); h = H*r['value']/top; c = RUST if r.get('red') else INK
                self.ops += [('box', (a, base-h, a+bw, base), RUST if r.get('red') else GRAY), ('mid', (a+bw/2, base-h-28), r['label'], vf, c, 'ms'), ('mid', (a+bw/2, base+112), r['name'], nf, c, 'ms')]
            self.ops.append(('box', (x, base-3, x+pw, base+3), INK))
        self.y = base+190
    def draw(self):
        self.head(); self.bars(self.d['bars']) if self.d.get('bars') else self.dots(self.d['dots']) if self.d.get('dots') else self.panels(self.d['panels'])
        for s in self.d['foot']: self.rows(lines(words(s, '\0'), font(56, 500), R-L), font(56, 500), L, 74, SEC)
        self.y += 74
        if self.y > 1.1*W: sys.exit(f'TOO TALL: {self.y}')
        im = Image.new('RGB', (W, round(self.y)), PAPER); g = ImageDraw.Draw(im)
        for o in sorted(self.ops, key=lambda o: {'box': 0, 'plate': 1, 'dot': 2}.get(o[0], 3)):
            if o[0] in ('box', 'plate'): g.rectangle(o[1], fill=o[2])
            elif o[0] == 'dot': g.ellipse(o[1], fill=o[2])
            else: g.text(o[1], o[2], font=o[3], fill=o[4], anchor='ls' if o[0] == 'text' else o[5])
        return im

if __name__ == '__main__':
    d = json.loads(Path(sys.argv[1]).read_text(encoding='utf-8'))
    if len(d['title'].replace('*', '').split()) > 12: sys.exit('the title has more than 12 words')
    im = Later(curl(d)).draw(); im.save(sys.argv[2]); print('ok', im.size)
