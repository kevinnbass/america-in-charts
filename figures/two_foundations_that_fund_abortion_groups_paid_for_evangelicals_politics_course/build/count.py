"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation and sum in its document again."""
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
R23, R24, FETZER = '202403169349102865.xml', '202523189349102727.xml', '202243199349109384.xml'


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def clean(s):
    for a, b in (('\u2019', "'"), ('\u2018', "'"), ('\u201c', '"'), ('\u201d', '"')):
        s = s.replace(a, b)
    return re.sub(r'\s+', ' ', s)


def text(p):
    s = re.sub(r'</?(?:a|em|strong|i|b|span|sup)(?: [^>]*)?>', '', p.read_text(encoding='utf-8', errors='replace'))
    return clean(html.unescape(re.sub('<[^>]+>', ' ', s)))


def gifts(p):
    """Every gift paid: receiver, dollars, purpose; read as plain text, without an XML program."""
    out = []
    for b in re.findall(r'(?s)<GrantOrContributionPdDurYrGrp>(.*?)</GrantOrContributionPdDurYrGrp>', p.read_text(encoding='utf-8')):
        one = [re.search(rf'<{k}>(.*?)</{k}>', b) for k in ('BusinessNameLine1Txt', 'Amt', 'GrantOrContributionPurposeTxt')]
        out.append(tuple(html.unescape(m[1]) if m else '' for m in one))
    return out


def check(args):
    Q, M, G, C = [draw_card.table(n) for n in ('quotations', 'money_for_the_group', 'hewlett_planned_parenthood', 'what_was_counted')]
    n = {r['what']: int(r['count']) for r in C}
    page, limits = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md')]
    need(page.startswith("# Two foundations that fund abortion groups paid for evangelicals' politics course\n"), 'headline')
    for r in M:
        need(f"| {r['giver']} | ${int(r['dollars']):,} | {r['approved or paid']} | {r['when']} |" in page, 'sum on the page: '+r['giver'])
    for r in G:
        need(f"| {r['year']} | {r['receiver']} | ${int(r['dollars']):,} | {r['purpose in the tax return']} |" in page, 'gift on the page: '+r['receiver'])
    for r in Q:
        w = r['exact words']
        need(f"[{r['paper']}]({r['address']}) | "+(w if w[0] == '"' else '"'+w+'"') in page, 'on the page: '+r['what'])
    for r in C:
        need(f"| {r['what']} | {int(r['count']):,} | {r['rule']} |" in page, 'count on the page: '+r['what'])
    need(sum(int(r['dollars']) for r in M if r['subject'] == 'politics') == n['dollars for the course'], 'the course')
    need((len(G), sum(int(r['dollars']) for r in G)) == (n['gifts to Planned Parenthood groups'], n['dollars to Planned Parenthood groups']), 'Planned Parenthood')
    for k, w in (('abroad', 'for work abroad or to the international federation'), ('general', 'general support of Planned Parenthood of America'), ('staff', 'matching gifts of staff and board members')):
        need(sum(int(r['dollars']) for r in G if r['group'] == k) == n['of these, '+w], w)
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t'):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        T = {k: text(args.papers/k) for k in {r['file'] for r in Q}}
        for r in Q:
            need(r['exact words'] in T[r['file']], 'not in the document: '+r['exact words'][:60])
        need('zebra crossing' not in ' '.join(T.values()), 'control')
        P = {y: gifts(args.papers/f) for y, f in (('2023', R23), ('2024', R24), ('Fetzer', FETZER))}
        found = sorted((y, a, p) for y in ('2023', '2024') for w, a, p in P[y] if 'PLANNED PARENTHOOD' in w.upper())
        need(found == sorted((r['year'], r['dollars'], r['purpose in the tax return']) for r in G), 'the gifts, counted again')
        for y in ('2023', '2024'):
            need(len(P[y]) == n[f"gifts paid in Hewlett's return for {y}"], 'all gifts of '+y)
        paid = [int(a) for y in ('2023', '2024', 'Fetzer') for w, a, p in P[y] if 'REDEEMING BABEL' in w]
        need(paid == [int(r['dollars']) for r in M if r['approved or paid'] == 'paid'], 'paid to the group')
        need(f"1 Grants / ${int(M[0]['dollars']):,}" in T['packard_rb.html'], "Packard's sum")
        need(f"${M[4]['dollars']} " in T['avdf_g4.html'], "Davis's sum")
        need(re.search(r'Abortion Action Missouri Foundation .{0,40}3 grants .{0,40}\$([\d,]+)', T['packard_db.html'])[1] == f"{n['dollars from Packard to Abortion Action Missouri']:,}", 'Missouri')
        print(len(Q), 'quotations,', len(M), 'sums and', len(G), 'gifts found again among', len(P['2023'])+len(P['2024']), 'gifts of Hewlett.')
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
