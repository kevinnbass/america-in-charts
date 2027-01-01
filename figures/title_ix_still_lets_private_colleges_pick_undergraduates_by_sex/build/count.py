"""Check the tables, the page, the card and all pixels. --papers FOLDER counts the federal files again and finds every quotation in its source (needs pdftotext)."""
import argparse
import csv
import hashlib
import html
import io
import re
import subprocess
import sys
import zipfile
from difflib import SequenceMatcher
from fractions import Fraction
from pathlib import Path
from PIL import Image, ImageChops

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import draw_card
ROOT = Path(__file__).resolve().parent.parent
TITLE = 'Title IX still lets private colleges pick undergraduates by sex'
FOUR = ('men who applied', 'men admitted', 'women who applied', 'women admitted')
CODES = ('APPLCNM', 'ADMSSNM', 'APPLCNW', 'ADMSSNW')
COLUMNS = [('-x', str(x), '-y', '0', '-W', '182', '-H', '800') for x in (32, 200, 207, 383)]
IDS = {'Brown': '217156', 'MIT': '166683', 'Harvard': '166027'}


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def flat(t):
    return re.sub(r'[^a-z0-9$%]', '', html.unescape(re.sub(r'<[^>]+>', ' ', t)).lower())


def one_in(a, b):
    return round(int(a)/int(b))


def rounded(x, places):
    """an exact fraction, rounded once, half up"""
    n = int(x*10**places+Fraction(1, 2))
    return str(n) if not places else f'{n//10}.{n%10}'


def federal(path):
    """a federal file as {college's federal id: row}, the revised version where there is one"""
    z = zipfile.ZipFile(path)
    names = sorted((n for n in z.namelist() if n.lower().endswith('.csv')), key=lambda n: ('_rv' not in n.lower(), n))
    lines = csv.reader(io.StringIO(z.read(names[0]).decode('latin-1')))
    head = [re.sub(r'[^A-Z0-9]', '', c.upper()) for c in next(lines)]
    at = next(i for i, c in enumerate(head) if c.endswith('UNITID'))
    return {r[at].strip(): dict(zip(head, (c.strip() for c in r))) for r in lines if r}


def near(words, text):
    """how alike the quotation and the best place in a machine-read scan are, 0 to 1"""
    best = 0
    for i in range(0, max(1, len(words)-10), 5):
        for m in re.finditer(re.escape(words[i:i+10]), text):
            a = max(0, m.start()-i)
            best = max(best, SequenceMatcher(None, words, text[a:a+len(words)], autojunk=False).ratio())
            if best > .97:
                return best
    return best


def again(papers, S, C, K, Y):
    for r in Y:
        row = federal(papers/r['file'])[IDS[r['college']]]
        need([row[c] for c in CODES] == [r[k] for k in FOUR], r['college']+' in '+r['file'])
    who, adm = federal(papers/'HD2023.zip'), federal(papers/'ADM2023.zip')
    for r in K:
        code = {'public': '1', 'private nonprofit': '2', 'private for profit': '3'}[r['kind of college'].split(',')[0]]
        rows = [v for i, v in adm.items() if i in who and who[i]['CONTROL'] == code and all(v[c].isdigit() for c in CODES)]
        need(sum(i in who and who[i]['CONTROL'] == code for i in adm) == int(r['all colleges of this kind in the file']) and all(int(v['APPLCNM']) and int(v['APPLCNW']) for v in rows), 'the whole file: '+r['kind of college'])
        need([str(len(rows))]+[str(sum(int(v[c]) for v in rows)) for c in CODES] == [r['colleges']]+[r[k] for k in FOUR], r['kind of college'])
        if code == '2':
            hard = {v['UNITID'] if 'UNITID' in v else None for v in rows if v['APPLCN'].isdigit() and int(v['APPLCN']) and int(v['ADMSSN'])/int(v['APPLCN']) < .15 and min(int(v['APPLCNM']), int(v['APPLCNW'])) >= 1000}
            need(len(hard) == 46 and (None in hard or hard == {r['federal id'] for r in C}), 'which 46 colleges')
    for r in C:
        need([adm[r['federal id']][c] for c in CODES] == [r[k] for k in FOUR], r['college'])
    text, close = {}, 0
    for r in S:
        p = papers/r['saved file']
        if p.name not in text:
            if p.suffix == '.pdf':
                t = ''.join(subprocess.run(['pdftotext', *o, str(p), '-'], capture_output=True, text=True, check=True).stdout for o in ((), ('-layout',), *COLUMNS)).replace('<', ' ')
                if p.name.startswith('usccr'):
                    t = re.sub(r'(?m)^\s*(\d{1,2}\b|Page \d+|Neal R\. Gross.*|202-234-4433)', ' ', t)
            else:
                t = p.read_text(encoding='utf-8', errors='replace')
            text[p.name] = flat(t)
        if flat(r['the words']) in text[p.name]:
            continue
        need(p.name.startswith('congressional_record'), p.name+': '+r['the words'][:60])
        how = near(flat(r['the words']), text[p.name])
        need(how >= .9, f'{p.name}, {how:.2f}: '+r['the words'][:60])
        close += 1
    print(len(Y)+len(C), 'rows counted again from the federal files;', len(S)-close, 'quotations found letter for letter,', close, 'in the Congressional Record by likeness: the machine-read text of that scan is broken there.')


def check(args):
    S, C, K, Y, V = [draw_card.table(n) for n in ('the_sentences', 'the_46_colleges', 'all_colleges_by_kind', 'brown_mit_harvard_2001_to_2023', 'the_votes')]
    page, limits, alt = [(ROOT/n).read_text(encoding='utf-8') for n in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need((len(S), len(C), len(K), len(Y), len(V)) == (45, 46, 3, 69, 2), 'a row is missing')
    for r in C+Y+K:
        m, w = [100*int(r[b])/int(r[a]) for a, b in (FOUR[:2], FOUR[2:])]
        need(abs(m-float(r['men admitted, percent'])) < .051 and abs(w-float(r['women admitted, percent'])) < .051, 'a rate: '+str(list(r.values())[:3]))
        if 'who had the better odds' in r:
            need(r['who had the better odds'] == ('men' if m > w else 'women'), 'the better odds: '+str(list(r.values())[:3]))
        if 'how much more often they got in, percent' in r:
            need(abs(100*(max(m, w)/min(m, w)-1)-float(r['how much more often they got in, percent'])) < .051, 'how much more often: '+r['college'])
            need(int(r['all admitted'])/int(r['all who applied']) < .15 and min(int(r[FOUR[0]]), int(r[FOUR[2]])) >= 1000, 'not one of the 46: '+r['college'])
    for r in C:
        a, b, c, d = [Fraction(r[k]) for k in FOUR]
        m, w = 100*b/a, 100*d/c
        v = 100*(max(m, w)/min(m, w)-1)
        want = ('+'+rounded(v, 0 if v >= 1 else 1)+'%', rounded(m, 1)+' / '+rounded(w, 1)+'%')
        need(draw_card.figures(r)[1:] == want, 'a label on the card is not rounded from the counts: '+r['college'])
    need([sum(r['who had the better odds'] == x for r in C) for x in ('men', 'women')] == [24, 22], '24 and 22')
    for name, men, odds in (('Brown', 23, (15, 24)), ('MIT', 0, (28, 14)), ('Harvard', 14, (29, 29))):
        rows = [r for r in Y if r['college'] == name]
        need([int(r['file of']) for r in rows] == list(range(2001, 2024)) and sum(r['who had the better odds'] == 'men' for r in rows) == men, name+' in 23 files')
        z = rows[-1]
        need((one_in(z[FOUR[0]], z[FOUR[1]]), one_in(z[FOUR[2]], z[FOUR[3]])) == odds, name+', one of every')
        line = f"| {name} | {int(z[FOUR[1]]):,} of {int(z[FOUR[0]]):,} | 1 of {odds[0]} | {int(z[FOUR[3]]):,} of {int(z[FOUR[2]]):,} | 1 of {odds[1]} | {men} of 23 |"
        need(line in page, 'the row of '+name+' on the page')
    for v, (a, b) in zip(V, ((194, 189), (186, 181))):
        need((int(v['for']), int(v['against'])) == (a, b) and a-b == 5 and f'{a} to {b}' in page, 'a vote')
    need(page.startswith('# '+TITLE+'\n') and alt.startswith('Title: '+TITLE+'.') and len(alt) < 1300, 'headline or description')
    said = [flat(r['the words']) for r in S]
    for name, words in (('the page', page), ('the limits', limits), ('the description', alt)):
        for quoted in re.findall(r'"([^"]+)"', words):
            need(any(flat(quoted) in w for w in said), name+' quotes what is in no table: '+quoted[:60])
        for bad in ('illegal', 'secret', 'buried', 'because of Harvard', 'discriminates'):
            need(bad not in words, name+' says: '+bad)
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE):
            if not r['address'].startswith('https:'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        again(args.papers, S, C, K, Y)
    for link in re.findall(r'\]\((?!https?:)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    for n, im in draw_card.pictures():
        with Image.open(ROOT/n) as saved:
            need(saved.size == im.size and ImageChops.difference(saved.convert('RGB'), im).getbbox() is None, 'Image differs: '+n)
    for line in (ROOT/'MANIFEST.sha256').read_text().splitlines():
        a, n = line.split('  ', 1)
        need(digest(ROOT/n) == a, n)
    print('Card, previews and manifest match.')
    print('count: PASS')


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--check', action='store_true')
    p.add_argument('--papers', type=Path)
    try:
        check(p.parse_args())
    except (ValueError, KeyError) as exc:
        sys.exit('count: FAIL — '+str(exc))
