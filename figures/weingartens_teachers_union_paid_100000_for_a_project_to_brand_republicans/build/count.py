"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its document and counts again."""
import argparse
import csv
import hashlib
import html
import re
import subprocess
import sys
from pathlib import Path
from PIL import Image, ImageChops

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import draw_card
ROOT = Path(__file__).resolve().parent.parent
SIDE = r'\b(gop|republican|conservative|maga|democrat|dems\b|liberal|progressive)'


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def flat(s):
    return re.sub(r'\s+', ' ', s).replace('\u2019', "'").strip()


def text(p, page=None, layout=False):
    if p.suffix == '.pdf':
        cmd = ['pdftotext']+(['-layout'] if layout else [])+(['-f', str(page), '-l', str(page)] if page else [])
        return subprocess.run(cmd+[str(p), '-'], check=True, capture_output=True, text=True).stdout
    s = re.sub(r'(?s)<(script|style)\b.*?</\1>', ' ', p.read_text(encoding='utf-8', errors='replace'))
    return html.unescape(re.sub('<[^>]+>', ' ', s))


def found(r, papers):
    words, page = flat(r['exact words']), re.match(r'page (\d+)', r['place'])
    s = flat(text(papers/r['file'], page and page[1]))
    if words in s:
        return True
    if r['file'].startswith('gop_branding'):  # the machine text of a slide mixes its lines: every word must stand on that page
        have = re.findall(r"[\w'-]+", s)
        return all(w in have for w in re.findall(r"[\w'-]+", words))
    if r['file'].endswith('.pdf'):  # two columns on a page: the left one alone
        cut = ['pdftotext', '-x', '0', '-y', '0', '-W', '300', '-H', '2000', str(papers/r['file']), '-']
        return words in flat(subprocess.run(cut, check=True, capture_output=True, text=True).stdout)
    return False


def check(args):
    Q, V, U, B, N = [draw_card.table(n) for n in ('quotations', 'would_you_vote_for_a_maga_republican', 'who_paid_into_the_fund_2022', 'all_103_brand_lines', 'what_was_counted')]
    n = [int(r['number']) for r in N]
    kinds = [sum(r['what we read'].startswith(k) for r in B) for k in ("a person's name", 'branding', 'names a side')]
    need(n[0] == 7889199 and n[1:5] == [len(B)]+kinds == [103, 48, 54, 1] and n[5:] == [7506278, 6437521], 'the brand lines')
    one = [r for r in B if r['what we read'].startswith('names a side')]
    need([(r['day'], r['political fund'], r['dollars'], r['purpose as reported']) for r in one] == [('2022-10-05', 'AFT SOLIDARITY 527', '100000', 'GOP Branding Project')], 'the one line')
    need(sum(int(r['dollars']) for r in U) == 18189231 and len(U) == 6 and all(r['giver'].startswith('American Federation of Teachers') for r in U), "the fund's money")
    page, limits = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md')]
    need(page.startswith("# Weingarten's teachers' union paid $100,000 for a project to brand Republicans\n") and len((ROOT/'ALT.txt').read_text(encoding='utf-8')) < 1000, 'headline or ALT')
    for r in V:
        need(f"| {r['less likely before the messages']}% | {r['less likely after them']}% |" in page, 'the voters on the page: '+r['voters'])
        for k in ('before', 'after'):
            less = r['less likely before the messages' if k == 'before' else 'less likely after them']
            need(98 <= int(less)+int(r['more likely '+k])+int(r['no difference '+k]) <= 101, 'the answers do not add up: '+r['voters'])
    need('$18,189,231' in page and '7,889,199' in page and all(w in limits for w in ('7,889,199', '7,506,278', '6,437,521')), 'numbers on the page')
    have = {flat(r['exact words']) for r in Q}
    for block in re.findall(r'^> (.+)$', page, re.M):
        need(flat(block) in have, 'not in the table of quotations: '+block)
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        for r in Q:
            need(found(r, args.papers), 'not found: '+r['exact words'])
            need(not found({**r, 'exact words': r['exact words']+' zzqx'}, args.papers), 'the search finds everything')
        deck = args.papers/'gop_branding_project_20220425.pdf'
        for r in V:
            for pg, keys in ((17, ('more likely before', 'no difference before', 'less likely before the messages')), (18, ('more likely after', 'no difference after', 'less likely after them'))):
                nums = re.findall(r'\d+', text(deck, pg, True))
                need(all(r[k] in nums for k in keys), f'page {pg}: '+r['voters'])
        lines = [s.split('\t') for s in (args.papers/'brand_lines_export.tsv').read_text(encoding='utf-8').splitlines()]
        hit = [s for s in lines if re.search(r'\bbrand', s[7], re.I)]
        need(len(hit) == 103 and [s[7] for s in hit if re.search(SIDE, s[7], re.I)] == ['GOP Branding Project'], 'the brand lines, counted again')
        need((args.papers/'whole_set_count.txt').read_text().split()[0] == '7889199', 'the whole set')
        gave = [s.split('\t') for s in (args.papers/'aft_527_schedule_a_2022.tsv').read_text().splitlines() if s.startswith('AFT SOL')]
        need([s[5] for s in gave] == [r['dollars'] for r in U], 'the six forms')
        print(len(Q), 'quotations found, 103 brand lines counted again.')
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
