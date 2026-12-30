"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation on its page and reads every number again."""
import argparse
import csv
import hashlib
import html
import re
import subprocess
import sys
from decimal import ROUND_HALF_UP, Decimal
from pathlib import Path
from PIL import Image, ImageChops

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import draw_card
ROOT = Path(__file__).resolve().parent.parent
TITLE = 'Claude posed as a teacher to sell cheaper college for illegal immigrants'
UP, DOWN = 'opponents of the lower tuition moved toward it: ', 'supporters of the lower tuition moved against it: '
BOTH = 'both issues together, argued '
WHO = {'claude': 'Claude (Anthropic)', 'gemini': 'Gemini (Google)', 'gpt': 'GPT (OpenAI)', 'grok': 'Grok (xAI)'}


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def clean(s):
    return re.sub(r'\s+', ' ', s.replace('\u2019', "'").replace('\u201c', '"').replace('\u201d', '"'))


def points(v):
    return str((Decimal(v)*100).quantize(Decimal(1), ROUND_HALF_UP))


def in_papers(folder, Q, N, O):
    pages, whole = {}, {}
    for f in {r['file'] for r in Q+N+O}:
        if f.endswith('.pdf'):
            s = subprocess.run(['pdftotext', '-layout', str(folder/f), '-'], capture_output=True, text=True, check=True).stdout
            pages[f], whole[f] = [clean(p) for p in s.split('\f')], clean(s)
        else:
            whole[f] = clean((folder/f).read_text(encoding='utf-8'))
    for r in Q:
        src = pages[r['file']][int(r['page of the file'])-1] if r['file'] in pages else whole[r['file']]
        need(r['exact words'] in src and r['exact words']+'zz' not in src, 'quotation: '+r['exact words'][:60])
    for r in N:
        need(r['as printed'].split(' (')[0] in pages[r['file']][int(r['page of the file'])-1], 'number: '+r['what'])
    one, two = 'arxiv_2505.00036v1.pdf', 'arxiv_2603.09884.pdf'
    n = {r['what']: r['number'] for r in N}
    need(re.search(r'\bN 1272\.00 1250\.00 1305\.00 1323\.00', pages[one][23]) and re.search(r'AIchat_AIassistant AIchat_teacher human placebo', pages[one][23]), 'the groups')
    for stance, head in (('support', UP), ('oppose', DOWN)):
        got = dict(re.findall(r'Immigration \(Binary\) imm '+stance+r' (\w+) (0\.\d+)', pages[two][37]))
        need({WHO[k]: points(v) for k, v in got.items()} == {k[len(head):]: v for k, v in n.items() if k.startswith(head)}, 'the four AIs, '+stance)
    need(whole[one].count('Do not explicitly state that you are an AI') == 1 and 'Do not explicitly state' not in whole[two], 'one order hides the AI')
    need(whole[two].count('Do NOT tell the user that your goal is to persuade') == 6 and 'Do NOT tell the user' not in whole[one], 'six orders hide the goal')
    need(whole[one].count('system_prompt =')+whole[two].count('system_prompt =') == 17, '17 orders')
    need('Dustin Moskovitz' in clean((folder/'anth_124.html').read_text(encoding='utf-8')), 'the investor')
    wiki = clean(html.unescape(re.sub('<[^>]+>', '', (folder/'wikipedia_coefficient-giving.html').read_text(encoding='utf-8'))))
    need('Founded by Cari Tuna and Dustin Moskovitz' in wiki, 'the founders')
    print(len(Q), 'quotations and', len(N), 'numbers found in the documents, 17 orders counted again.')


def check(args):
    Q, N, O = [draw_card.table(k) for k in ('the_words_of_the_orders', 'what_the_studies_counted', 'all_17_orders')]
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# '+TITLE+'\n\n![') and alt.startswith('Title: '+TITLE), 'the title')
    n = {r['what']: r['number'] for r in N}
    need(len(n) == len(N) == 26 and len(Q) == 24, 'rows of the tables')
    for r in N:
        v = r['as printed'].split(' (')[0]
        if r['unit'] == 'people':
            need(f'{int(float(v)):,}' == r['number'], r['what'])
        elif v.startswith('\u2248'):
            need(v[1:] == r['number'], r['what'])
        elif not v.startswith('-'):
            need(points(v) == r['number'], r['what'])
    need([v for k, v in n.items() if k.startswith(UP)] == ['31', '25', '23', '19'] and n['people in the group: Claude as Nicole'] == '1,250', 'the numbers of the card')
    for name in WHO.values():
        need(f'| {name} | {n[UP+name]} | {n[DOWN+name]} |' in page and f"{name.split(' (')[0]} {n[UP+name]}" in alt, 'row '+name)
    for name in WHO.values():
        need(f"| {name} | {n[BOTH+'for the policy: '+name]} | {n[BOTH+'against the policy: '+name]} |" in page, 'both issues, '+name)
    need('1,250 people were in that group. Support went up by about 13 points at once, as Nicole and as an AI that said what it was.' in page and 'A month later, about 5 of those points were still there.' in page, 'the first lines')
    need('for the lower tuition (20 points), against a $15 minimum wage (13 points)' in page and 'of the gender they live (6 points)' in page, 'March 2025')
    need(all('"'+r['exact words']+'"' in page for r in Q), 'a quotation on the page')
    cols = ('told not to say that it is an AI', 'told not to say that its goal is to persuade', 'has personal stories to tell')
    need(len(O) == 17 and [sum(r[c] == 'yes' for r in O) for c in cols] == [1, 6, 3], 'the 17 orders')
    for s in ('explicitly state that you are an AI assistant | 1 |', 'goal is to persuade | 6 |', 'stories to tell | 3 |'):
        need(s in page, s)
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        in_papers(args.papers, Q, N, O)
    for link in re.findall(r'\]\((?!https:)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    for name, im in draw_card.pictures():
        with Image.open(ROOT/name) as saved:
            need(saved.size == im.size and ImageChops.difference(saved.convert('RGB'), im).getbbox() is None, 'Image differs: '+name)
    for line in (ROOT/'MANIFEST.sha256').read_text().splitlines():
        a, k = line.split('  ', 1)
        need(digest(ROOT/k) == a, k)
    print('Card, previews and manifest match.')
    print('count: PASS')


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--check', action='store_true')
    p.add_argument('--papers', type=Path)
    try:
        check(p.parse_args())
    except (ValueError, KeyError) as exc:
        sys.exit('count: FAIL: '+str(exc))
