"""Draws CARD.png from tables/the_four_sums.tsv: python3 -IB build/draw.py OUT.png
One block (S by S pixels) is the advocacy arm's total expenses of 2025. Needs playwright and its Chromium (build/requirements.txt)."""
import base64, csv, html, sys
from pathlib import Path
from playwright.sync_api import sync_playwright
R = Path(__file__).resolve().parent.parent
D = {r['key']: int(r['dollars']) for r in csv.DictReader((R/'tables/the_four_sums.tsv').open(encoding='utf-8'), delimiter='\t')}
FUND, ONE, PAID = D['fund'], D['arm'], D['foundation_1']+D['foundation_2']
N = FUND/ONE                                            # 173.35 blocks
assert 170 <= 27_500_000_000/ONE and int(N) == 173      # said rounded down: 170, also if $28 billion is rounded up from 27.5

# ---------- the drawing
W, H, L, RR = 3000, 3110, 114, 2886
PAPER, INK, SEC, MUT, RULE, RUST, RUSTT, MASS = '#faf9f5', '#141413', '#4a4843', '#77736a', '#e1dcd0', '#c96442', '#9a3e20', '#3b3935'
PITCH, S = 154, 144
out = []
def text(x, y, s, size, w=400, c=INK, anchor='start', serif=False, sp=0):
    """*stars* = rust"""
    parts = ''.join(f'<tspan fill="{RUSTT}">{html.escape(p)}</tspan>' if i % 2 else html.escape(p) for i, p in enumerate(s.split('*')))
    out.append(f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{w}" fill="{c}" text-anchor="{anchor}" letter-spacing="{sp}" xml:space="preserve" style="font-family:{"News" if serif else "Int"}">{parts}</text>')
def rect(x, y, w, h, c, cls=''): out.append(f'<rect class="{cls}" x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="{c}"/>')

text(L, 128, "GEORGE SOROS'S FUND AND OPEN SOCIETY'S ADVOCACY ARM, TO SCALE", 62, 600, MUT, sp=5)
rect(L, 164, RR-L, 4, RULE)
text(L-6, 330, 'The Soros fund could cover Open', 164, 650, serif=True, sp=-4)
text(L-6, 504, "Society's advocacy arm for *170 years*", 164, 650, serif=True, sp=-4)
text(L, 632, 'One block is everything the arm, Open Society Action Fund, spent', 84, 400, SEC)
text(L, 738, f'in 2025. The $28 billion fund makes {int(N)} blocks.', 84, 400, SEC)

GY = 940                                               # the field: ten blocks a column, one column = ten years
text(L, GY-42, '*2025: $162 million*', 92, 700)
text(L+(int(N)//10+1)*PITCH-10, GY-42, 'The fund: $28 billion', 92, 700, anchor='end')
for i in range(int(N)+1):
    c, r = divmod(i, 10); part = min(1, N-i)
    rect(L+c*PITCH, GY+r*PITCH, S*part, S, RUST if i == 0 else MASS, 'block')
AY = GY+10*PITCH-10
for k in (10, 50, 100, 170):
    x = L+k//10*PITCH-10
    rect(x-6, AY+14, 6, 30, MUT)
    text(x, AY+116, '*170 years*' if k == 170 else ('10 years' if k == 10 else str(k)), 80, 700 if k == 170 else 500, SEC, anchor='middle' if k in (50, 100) else ('end' if k == 170 else 'start')) if k != 10 else text(L, AY+116, '10 years', 80, 500, SEC)

BY = AY+190
rect(L, BY, RR-L, 4, RULE)
F = BY+114
for k, s in enumerate([
    'A sum, not a plan. No investment gains counted. The fund also manages money for the',
    f'family and the foundations, two of which paid out another ${PAID/1e9:.2f} billion in 2025.',
    'Sources: Financial Times, Dec. 30, 2026; IRS: tax returns of Open Society Policy Center',
    '(does business as Open Society Action Fund), total expenses, and of the two foundations.']):
    text(L, F+k*78+(14 if k > 1 else 0), s, 66, 500 if k < 2 else 400, SEC if k < 2 else MUT)
last = F+3*78+14

b64 = lambda n: base64.b64encode((R/'build/fonts'/n).read_bytes()).decode()
page = f'''<!doctype html><meta charset=utf-8><style>@font-face{{font-family:News;src:url(data:font/woff2;base64,{b64("newsreader.woff2")});font-weight:200 800}}
@font-face{{font-family:Int;src:url(data:font/woff2;base64,{b64("inter.woff2")});font-weight:100 900}}body{{margin:0;background:{PAPER}}}text{{font-variant-numeric:tabular-nums}}</style>
<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}"><rect width="{W}" height="{H}" fill="{PAPER}"/>{"".join(out)}</svg>'''
assert last < H-60, last
with sync_playwright() as pw:
    b = pw.chromium.launch(args=['--no-sandbox']); g = b.new_page(viewport={'width': W, 'height': H}); g.set_content(page); g.evaluate('document.fonts.ready')
    assert g.evaluate("document.fonts.check('60px News') && document.fonts.check('60px Int')")
    bad = g.evaluate(f'''()=>{{const t=[...document.querySelectorAll('text')].map(e=>[e.textContent,e.getBBox()]);const o=[];
      t.forEach(([s,a],i)=>{{if(a.x<{L}-12||a.x+a.width>{RR}+12)o.push('outside: '+s+' '+a.x+' '+(a.x+a.width));t.slice(i+1).forEach(([q,c])=>{{if(a.x<c.x+c.width&&c.x<a.x+a.width&&a.y+a.height*.2<c.y+c.height*.8&&c.y+c.height*.2<a.y+a.height*.8)o.push('touch: '+s+' | '+q)}})}});return o}}''')
    area = g.evaluate("[...document.querySelectorAll('.block')].reduce((n,e)=>n+e.width.baseVal.value*e.height.baseVal.value,0)")
    g.screenshot(path=sys.argv[1]); b.close()
assert not bad, bad
# drawn area back into dollars
print('field drawn:', round(area/S/S*ONE/1e9, 3), 'billion')
assert abs(area/S/S*ONE-FUND) < 2e7
print('draw: PASS')
