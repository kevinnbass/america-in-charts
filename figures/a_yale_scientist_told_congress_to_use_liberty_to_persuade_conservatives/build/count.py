"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its document and counts the words and the ads again."""
import argparse
import csv
import hashlib
import re
import sys
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
ROOT = Path(__file__).resolve().parent.parent
WORDS = ('liberty', 'conservative or conservatives', 'purity', 'choice', 'mandatory', 'fine, fines, penalty or penalties')
RULE = {'conservative or conservatives': r'\bconservatives?\b', 'fine, fines, penalty or penalties': r'\b(?:fines?|penalty|penalties)\b'}
ADS = (('Safe and effective', 'Campaign 1 (FIL)', 'Filipino'), ('Vaccines ease your worry', 'Campaign 2 (FIL)', 'Filipino'), ('Liberty', 'Campaign 3 (FIL)', 'Filipino'),
       ('Stories of health workers and parents', 'Campaign 4a (FIL)', 'Filipino'), ('Stories of health workers and parents', 'Campaign 4b (ENG)', 'English'))


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def clean(s):
    s = re.sub('[\u2018\u2019]', "'", re.sub('[\u201c\u201d]', '"', s))
    return re.sub(r'\s+', ' ', s)


def text(folder, name):
    return (folder/name).read_text(encoding='utf-8', errors='replace')


def words(folder):
    """whole words, large and small letters alike, in the full text with notes and references"""
    t = text(folder, 'omer_u1.raw.txt')
    cut = t.index('A P P E N D IX')
    docs = {'testimony, 4 pages': t[:cut], 'its appendix, 89 pages': t[cut:], 'guide of December 2020': text(folder, 'unicef_guide.raw.txt'), 'newer guide': text(folder, 'unicef_guide_2023.raw.txt'),
            'page on the Philippine ads': text(folder, 'unicef_phil.txt'), 'law of 2011': text(folder, 'ra10152.txt')}
    return [{'word': w, **{k: str(len(re.findall(RULE.get(w, rf'\b{w}\b'), v, re.I))) for k, v in docs.items()}} for w in WORDS]


def ads(folder):
    """table 1 of UNICEF's page: the lift in percentage points, people shown the ads against people not shown them"""
    t = text(folder, 'unicef_phil.txt')
    t = t[t.index('Table 1: Campaign Results'):]
    rows = []
    for name, key, tongue in ADS:
        v = [x.strip() for x in t[t.index(key):].splitlines()[1:]]
        v = [x for x in v if x][:3]
        need(all(re.fullmatch(r'\+\d\.\d\*?|No lift', x) for x in v), key)
        rows.append({'kind of ad': name, 'language': tongue, 'name in the table': key, 'remember a post': v[0], 'vaccinating children is important': v[1], 'would advise a friend to vaccinate a child': v[2]})
    return rows


def check(args):
    from PIL import Image, ImageChops
    import draw_card
    Q, A, B = [draw_card.table(n) for n in ('quotations', 'the_ads_in_the_philippines', 'words_counted')]
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# Yale scientist to Congress: use "liberty" to persuade conservatives on the shot\n') and len(alt) < 1000, 'headline or ALT')
    for r in Q:
        need(clean(r['exact words']) in clean(page), 'not on the page: '+r['exact words'][:60])
    for r in A:
        need('| '+' | '.join(list(r.values())[:2]+list(r.values())[3:])+' |' in page, 'ads on the page: '+r['name in the table'])
    for r in B:
        need('| '+' | '.join(r.values())+' |' in page, 'words on the page: '+r['word'])
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        for r in Q:
            t = clean(text(args.papers, r['file']))
            need(clean(r['exact words']) in t and clean(r['exact words'])+'zz' not in t, 'not in the document: '+r['exact words'][:60])
        need(ads(args.papers) == A, 'the ads, read again')
        need(words(args.papers) == B, 'the words, counted again')
        print(len(Q), 'quotations found,', len(A), 'rows of ads and', len(B), 'rows of words counted again.')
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
