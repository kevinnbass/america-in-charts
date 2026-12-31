"""draw_card.py OUT.png : 133 cases, one square each, the bans red, counted from tables/the_years.tsv; below, the office's own tables of both years. The look is bigcard.py's."""
import csv, sys
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw
sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from bigcard import words, lines, font, curl, Card, W, L, R, INK, SEC, RUST, YELLOW, PAPER, RULE
HERE = Path(__file__).resolve().parent
rows = [r for r in csv.DictReader(open(HERE.parent/'tables'/'the_years.tsv', encoding='utf-8'), delimiter='\t') if r['period'] in ('2024', '2025')]
GRAY = '#b9b3a4'
CASES = sum(int(r['decline_to_pursue'])+int(r['federal_findings']) for r in rows)
BANS = sum(int(r['bans']) for r in rows)
NONE = sum(int(r['decline_to_pursue']) for r in rows)
WORD = {4: 'Four'}[BANS]
TITLE = [f'{CASES} cases of research misconduct.', f'*{WORD} people banned* from federal money.']
SUB = 'Federal health research, cases closed in 2024 and 2025. One square is one case. Red: a ban.'
TABLES = [("The office's table for 2024", 'ori_2024_page3.png', (345, 459.5), ((445, 471, 509, 506), (463, 549, 495, 573))),
          ("The office's table for 2025", 'ori_2025_page4.png', (278, 458), ((285, 473, 350, 505), (304, 553, 333, 573)))]
QUOTE = '\u201ca case in which an institution ==found that research misconduct occurred==\u201d'
WHO = 'What the office means by "Decline to Pursue"'
FOOT = [f'{NONE} of the {CASES} were closed without a federal finding. The institutions may have punished people themselves.',
        'Source: Office of Research Integrity, annual reports for 2024 (pages 3, 4) and 2025 (page 4). The yellow is ours.']


def picture():
    c = Card({})
    c.y = 60
    n = next(k for k in range(200, 120, -2) if all(sum(font(k, 650, True).getlength(w[0]) for w in words(t, '*'))+font(k, 650, True).getlength(' ')*(len(words(t, '*'))-1) <= R-L for t in TITLE))
    f = font(n, 650, True)
    for t in TITLE:
        c.rows(lines(words(t, '*'), f, R-L), f, L, round(n*1.1), red=RUST)
    c.y += 40
    f = font(62, 520)
    c.rows(lines(words(SUB, '\0'), f, R-L), f, L, 84, SEC)
    c.y += 60
    k, gap = 19, 22
    a = (R-L-gap*(k-1))/k
    for i in range(CASES):
        x, y = L+(i % k)*(a+gap), c.y+(i//k)*(a+gap)
        c.ops.append(('box', (x, y, x+a, y+a), RUST if i < BANS else GRAY))
    c.y += ((CASES-1)//k+1)*(a+gap)+70
    s, gap = 600/72, 60
    w = (R-L-gap)//2
    top, frames = c.y, []
    for n, (label, name, (x0, y0), marks) in enumerate(TABLES):
        im = Image.open(HERE/'crops'/name).convert('RGB')
        for m in marks:
            q = tuple(round((v-o)*s) for v, o in zip(m, (x0, y0, x0, y0)))
            p = im.crop(q)
            im.paste(ImageChops.multiply(p, Image.new('RGB', p.size, YELLOW)), q)
        im = im.resize((980, round(im.height*980/im.width)), Image.Resampling.LANCZOS)
        x = L+n*(w+gap)
        f = font(60, 620)
        c.rows(lines(words(curl(label), '\0'), f, w), f, x, 60, SEC, top=top)
        box = (x, top+96, x+w, top+96+780)
        frames.append((box, im, (x+(w-im.width)//2, round(top+96+(780-im.height)/2))))
    c.y = top+96+780+66
    f = font(60, 620)
    c.rows(lines(words(curl(WHO), '\0'), f, R-L), f, L, 60, SEC)
    c.y += 26
    f = font(112, 520, True)
    c.rows(lines(words(QUOTE, '=='), f, R-L), f, L, 142, mark=True)
    c.y += 66
    f = font(52, 500)
    for t in FOOT:
        c.rows(lines(words(curl(t), '\0'), f, R-L), f, L, 70, SEC)
    c.y += 74
    out = Image.new('RGB', (W, round(c.y)), PAPER)
    g = ImageDraw.Draw(out)
    for box, im, at in frames:
        g.rectangle(box, fill='white', outline=RULE, width=4)
        out.paste(im, at)
    for o in [o for o in c.ops if o[0] == 'box']+[o for o in c.ops if o[0] == 'text']:
        g.rectangle(o[1], fill=o[2]) if o[0] == 'box' else g.text(o[1], o[2], font=o[3], fill=o[4], anchor='ls')
    return out


def alt():
    return '\n'.join([' '.join(TITLE).replace('*', ''), SUB, f'{CASES} squares, {BANS} of them red, {CASES-BANS} gray.',
                      "The office's table for 2024: Findings of Research Misconduct 6, Decline to Pursue 43. Marked yellow: Decline to Pursue, 43.",
                      "The office's table for 2025: Decline to Pursue 82, Findings of Research Misconduct 2. Marked yellow: Decline to Pursue, 82.",
                      WHO+': "'+QUOTE.strip('\u201c\u201d').replace('==', '')+'". Marked yellow: "found that research misconduct occurred".']+FOOT)+'\n'


if __name__ == '__main__':
    out = Path(sys.argv[1])
    im = picture()
    im.save(out)
    for w in (390, 1000):
        im.resize((w, round(im.height*w/W)), Image.Resampling.LANCZOS).save(out.with_name(f'{out.stem}_{w}.png'))
    out.with_name('ALT.txt').write_text(alt(), encoding='utf-8')
    print(im.size, round(im.height/W, 2))
