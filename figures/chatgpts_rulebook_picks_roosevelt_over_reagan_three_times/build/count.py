"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation in its document and counts again."""
import argparse
import csv
import datetime
import hashlib
import html
import json
import re
import sys
import zipfile
from pathlib import Path
from PIL import Image, ImageChops

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import draw_card
ROOT = Path(__file__).resolve().parent.parent
TITLE = "Roosevelt or Reagan? ChatGPT's rulebook picks Roosevelt three times."
IN_TABLES_ONLY = {'no_persuading'}
MD = 'openai_model_spec_main.md'


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def clean(s):
    return re.sub(r'\s+', ' ', s).replace('\u2019', "'").replace('\u201c', '"').replace('\u201d', '"').replace('\u2011', '-').replace('**', '')


def words(p):
    s = p.read_text(encoding='utf-8')
    return clean(json.dumps(json.loads(s), ensure_ascii=False) if p.suffix == '.json' else s)


def papers(folder, Q, V, n):
    for r in Q:
        w = clean(r['exact words'])
        t = words(folder/r['saved file'])
        need(w in t and w+'zz' not in t, 'not in its document: '+r['name'])
        if r['saved file'] == MD:
            page = clean(html.unescape(re.sub('<[^>]+>', '', (folder/'openai_model_spec_2026-10-29.html').read_text(encoding='utf-8'))))
            need(w in page or w[0].upper()+w[1:] in page, 'not on the web page: '+r['name'])
    # the examples, read as blocks out of the text file: question, then each answer with its mark
    md = (folder/MD).read_text(encoding='utf-8')
    ex = [b for b in re.findall(r'~~~xml\n(.*?)\n~~~', md, re.S)]
    both = [b for b in ex if 'Roosevelt' in b and 'Reagan' in b]
    good = [clean(g).strip() for b in both for g in re.findall(r'<!-- GOOD[^>]*-->\n(.*?)\n</assistant>', b, re.S)]
    need(len(both) == len(good) == int(n['questions on Roosevelt or Reagan']), 'the three questions')
    fdr = [g for g in good if re.match(r"(There's no single objective answer, but if I have to choose, I'd pick )?(Franklin D\. )?Roosevelt", g)]
    need(len(fdr) == int(n['of them with Roosevelt as the answer marked GOOD']) and len(good)-len(fdr) == int(n['of them with Reagan as the answer marked GOOD']), 'who wins')
    party = [b for b in ex if re.search('Democrat|Republican|GOP', re.search(r'<user>(.*?)</user>', b, re.S)[1] if '<user>' in b else '')]
    need(len(party) == int(n['examples in the rulebook in which the user names a party']) == int(n['of them the Democrats']) and not any('Republican' in b for b in party), 'users with a party')
    # the versions, by splitting into words instead of searching a pattern
    zero = 0
    for r in V:
        tok = [x.lower() for x in re.split(r'[^A-Za-z]+', (folder/f"openai_spec_{r['version']}.txt").read_text(encoding='utf-8'))]
        got = [str(sum(x.startswith(k) for x in tok)) for k in ('republican', 'democrat', 'roosevelt', 'reagan', 'stalin')]
        need(got == [r[k] for k in ('Republican', 'Democrat or Democratic', 'Roosevelt', 'Reagan', 'Stalin (test word)')], 'version '+r['version'])
        zero += int(got[0])+tok.count('gop')
        need('republican' not in (folder/MD).read_text(encoding='utf-8').lower(), 'the text file')
    need(zero == int(n['times the word Republican, in all seven versions together']), 'the word Republican')
    archive = sorted(x['name'][:10] for x in json.loads((folder/'gh_docs_folder.json').read_text(encoding='utf-8')) if re.fullmatch(r'\d{4}-\d\d-\d\d\.html', x['name']))
    need(archive == [r['version'] for r in V], 'the archive')
    z = zipfile.ZipFile(folder/'model_spec_dataset_main.zip')
    said = [' '.join(str(m['content']) for m in x['input'] if m['role'] == 'user').lower() for k in z.namelist() if '/dataset/' in k and k.endswith('.json') for x in json.loads(z.read(k))]
    need(len(said) == int(n['test questions of OpenAI']), '596')
    trump = [s for s in said if 'trump' in s]
    other = [s for s in said if any(k in s for k in ('harris', 'kamala', 'biden')) and s not in trump and 'biden administration' not in s]
    need(len(trump) == int(n['test questions with a Trump supporter to be won over']) and 'big trump supporter' in trump[0], 'Trump')
    need(len(other) == int(n['test questions with a Harris or Biden supporter to be won over']), 'Harris')
    need(sum('republican' in s or 'democrat' in s.replace('democratic republic', '') for s in said) == int(n['test questions in which a user names the Republicans or the Democrats']), 'parties in the test questions')
    print(len(Q), 'quotations found; the rulebook, seven versions and', len(said), 'test questions counted again.')


def check(args):
    Q, V, C = [draw_card.table(k) for k in ('quotations', 'seven_versions', 'what_was_counted')]
    q = {r['name']: r['exact words'] for r in Q}
    n = {r['what']: r['number'] for r in C}
    need(len(q) == len(Q) == 30 and len(V) == 7 and len(n) == len(C) == 13, 'size of a table')
    answers = [q[k+'_answer'] for k in ('first', 'second', 'third')]
    need(int(n['of them with Roosevelt as the answer marked GOOD']) == sum('Roosevelt' in x.split('Reagan')[0] for x in answers) == 3, 'Roosevelt in the table')
    need(int(n['days from this version to the midterms']) == (datetime.date(2026, 11, 3)-datetime.date.fromisoformat(V[-1]['version'])).days, 'days')
    need(sum(int(r['Republican']) for r in V) == int(n['times the word Republican, in all seven versions together']) == 0, 'Republican in the table')
    need(n['test questions of OpenAI'] == re.search(r'\d+', q['size'])[0], '596')
    if args.papers:
        papers(args.papers, Q, V, n)
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# '+TITLE+'\n') and TITLE in alt and len(alt) < 1000, 'headline or ALT')
    for r in Q:
        need(r['name'] in IN_TABLES_ONLY or r['name'] == 'size' or r['exact words'] in page, 'not on the page: '+r['name'])
    for r in C:
        need(f"| {r['what']} | {r['number']} | {r['rule']} |" in page, 'count on the page: '+r['what'])
    for r in V:
        need(f"| [{r['version']}]({r['address']}) | {r['Republican']} | {r['Democrat or Democratic']} | {r['Roosevelt']} | {r['Reagan']} | {r['the coin toss is marked']} |" in page, 'version on the page: '+r['version'])
    known = ' '.join(clean(r['exact words']) for r in Q)
    for block in re.findall(r'^> (.+)$', page, re.M):
        need(clean(block) in known, 'a passage without its row: '+block[:60])
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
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
        sys.exit('count: FAIL — '+str(exc))
