"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its document and counts the words again."""
import argparse
import csv
import hashlib
import html
import re
import sys
from pathlib import Path
from PIL import Image, ImageChops

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import draw_card
ROOT = Path(__file__).resolve().parent.parent
TITLE = '# Waymos burned. A health foundation blamed "right-wing accounts" for the story.\n'


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def flat(p):
    return re.sub(r' ([,.])', r'\1', re.sub(r'\s+', ' ', p.read_text(encoding='utf-8')))


def tight(p):
    """the saved page itself, without tags and spaces"""
    s = re.sub(r'(?s)<(script|style)\b.*?</\1>', ' ', p.read_text(encoding='utf-8'))
    return re.sub(r'\s+', '', html.unescape(re.sub(r'<[^>]+>', '', s)))


def papers(folder, Q, C):
    texts = {r['saved file']: flat(folder/r['saved file']) for r in Q}
    pages = {f: tight(folder/f.replace('.txt', '.html')) for f in texts}
    for r in Q:
        w, f = r['exact words'], r['saved file']
        need(w in texts[f] and re.sub(r'\s+', '', w) in pages[f] and w+'zz' not in texts[f], 'quotation: '+w[:60])
    entry, report = texts['shorty_10th-impact_labubu-for-los-angeles.txt'], texts['fortune_ap.txt']
    entry = entry[entry.index('Objectives The mission'):entry.index(' Media Video for')]
    report = report[report.index('Tensions in Los Angeles escalated Sunday'):report.index('Fortune Daily breaks')]
    for r in C:
        for col, s in (('award entry', entry), ('Associated Press report', report)):
            words = re.findall(r'\w+(?:-\w+)*', s.lower())
            n = len(s.split()) if r['word'] == 'all words' else words.count(r['word'].lower())
            need(n == int(r[col]), f"counted again: {r['word']}, {col}: {n}")
    print(len(Q), 'quotations found in their documents, words counted again.')


def check(args):
    Q, C = [draw_card.table(n) for n in ('quotations', 'words_counted')]
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith(TITLE+'\n![') and len(alt) < 1000, 'headline or ALT')
    need(all(f"| {r['key']} | {r['whose words']} | \"{r['exact words']}\" |" in page for r in Q), 'the quotations on the page')
    need(all(f"| {r['word']} | {r['award entry']} | {r['Associated Press report']} |" in page for r in C), 'the counts on the page')
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        papers(args.papers, Q, C)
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
    except (ValueError, KeyError, OSError) as exc:
        sys.exit('count: FAIL: '+str(exc))
