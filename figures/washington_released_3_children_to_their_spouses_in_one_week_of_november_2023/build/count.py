#!/usr/bin/env python3
"""Three children released to their spouses: takes every number out of the passages in sources/ and makes the tables.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, writes nothing; exit 1 on any difference
  python3 build/count.py --check AUDIT=FILE PROPOSAL=FILE RULE=FILE   also looks up each passage, and counts the words of the rule, in the text of the official PDF that you saved yourself (pdftotext FILE.pdf)
Needs Python 3 and nothing else."""
import csv, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/{n}.tsv', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
ROWS = {r['key']: r for r in tsv('sources/passages')}
WORDS = {r['word']: int(r['times']) for r in tsv('sources/words_in_the_2024_rule')}
def say(k): return ROWS[k]['exact_words']
def one(k, rx):
    m = re.findall(rx, say(k))
    if len(m) != 1: sys.exit(f'BAD {k}: {rx} fits {len(m)} times')
    return m[0]
def num(s): return int(s.replace(',', ''))
ALL = num(one('WEEK', r'of more than ([\d,]+) UACs released to sponsors over 1 week in November 2023'))
PARENT = num(one('WEEK', r'released more than ([\d,]+) UACs to their parent or legal guardian'))
OTHER = num(one('WEEK', r'released approximately ([\d,]+) UACs to unrelated sponsors or distant family members'))
SPOUSE = {'Three': 3}.get(one('SPOUSES', r'^(\w+) UACs were released to their spouses'), -1)
AGE = num(one('SPOUSES', r'one spouse who was (\d+) years old'))
def tables():
    T = {'1_who_took_the_children_one_week_november_2023.tsv': [['released_to', 'children', 'how_the_report_puts_it', 'page'], ['all sponsors', ALL, f'more than {ALL:,}', 8], ['a parent or legal guardian', PARENT, f'more than {PARENT:,}', 8], ['unrelated sponsors or distant family members', OTHER, f'approximately {OTHER}', 8], ['their spouses', SPOUSE, 'Three', 8]],
         '2_words_in_the_2024_rule.tsv': [['word', 'times_in_234_pages']] + [[w, n] for w, n in WORDS.items()]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def flat(s): return re.sub(r'[\s-]+', '', s)
def check(files):
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    ok('children released that week, to a parent or guardian, to unrelated or distant, to spouses', [ALL, PARENT, OTHER, SPOUSE], [2400, 1000, 300, 3]); ok('age of one spouse', AGE, 40)
    ok('the inspector general on the policy', 'these relatives may have been appropriately qualified based on ORR’s policy' in say('QUALIFIED'))
    ok('under 18 in the law', 'has not attained 18 years of age' in say('DEFINITION')); ok('who decides', say('WHO_DECIDES').startswith('HHS is responsible'))
    ok('relationship is part of the check', 'the proposed sponsor’s relationship to the child' in say('CHECK_2023')); ok('close relative', 'immediate relative through legal marriage' in say('CLOSE_RELATIVE'))
    ok('spouse, husband, wife, married in the rule', [WORDS[w] for w in ('spouse', 'husband', 'wife', 'married')], [0, 0, 0, 0]); ok('marriage and sibling in the rule', [WORDS['marriage'], WORDS['sibling']], [6, 22])
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read()
    ok('the numbers in the README', all(x in page for x in (f'| more than {ALL:,} |', f'| more than {PARENT:,} |', f'| about {OTHER} |', f'| {SPOUSE} |', f'| {AGE} |')))
    for k, p in files:
        with open(p, encoding='utf-8') as f: t = f.read()
        for r in ROWS.values():
            if r['source'] == k: ok(f'{r["key"]} is in the saved text', flat(r['exact_words']) in flat(t))
        if k == 'RULE': u = re.sub(r'\s+', ' ', re.sub(r'-\s*\n\s*', '', t)); ok('words of the rule', {w: len(re.findall(r'\bwife' if w == 'wife' else w, u, re.I)) for w in WORDS}, WORDS)
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    a = sys.argv[1:]
    if '--check' in a: sys.exit(check([x.split('=', 1) for x in a if '=' in x]))
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
