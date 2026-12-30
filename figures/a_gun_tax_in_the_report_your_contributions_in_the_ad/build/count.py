"""Check the tables, the page, the card and all pixels. --papers FOLDER finds every quotation and number in its saved document again."""
import argparse
import csv
import hashlib
import io
import json
import re
import sys
from pathlib import Path
from PIL import Image, ImageChops, ImageDraw

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import draw_card
ROOT = Path(__file__).resolve().parent.parent
TITLE = 'A gun tax in the report. "Your contributions" in the ad.'


def need(ok, what):
    if not ok:
        raise ValueError(what)


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def clean(s):
    for a, b in (('\ufb01', 'fi'), ('\ufb00', 'ff'), ('\u2019', "'"), ('\uf0b7', ' '), ('\uf0d8', ' ')):
        s = s.replace(a, b)
    return re.sub(r'\s+', ' ', s)


def ad_crop(pdf):
    """The words of the Texas ad at the lower left of page 13, out of the picture inside the PDF, with our mark."""
    data, hits = pdf.read_bytes(), []
    for m in re.finditer(b'stream\r?\n(?=\xff\xd8\xff)', data):
        with Image.open(io.BytesIO(data[m.end():data.index(b'endstream', m.end())])) as z:
            if z.size == (428, 752):
                hits.append(z.convert('RGB'))
    need(len(hits) == 1, 'the picture of the Texas ad')
    k, x, y = 6, 40, 79
    z = hits[0].crop((x, y, 382, 179))
    z = z.resize((z.width*k, z.height*k), Image.Resampling.LANCZOS)
    box = [round(v) for v in ((148.5-x)*k, (81.5-y)*k, (278.5-x)*k, (97.5-y)*k)]
    m = Image.new('RGB', z.size, 'white')
    ImageDraw.Draw(m).rectangle(box, fill='#f5cfc0')
    z = ImageChops.multiply(z, m)
    ImageDraw.Draw(z).rectangle((box[0], box[3]-5, box[2], box[3]), fill='#b23a14')
    return z


def check(args):
    Q, A, S, C = [draw_card.table(n) for n in ('quotations', 'the_six_ads', 'survey_numbers', 'campaign_numbers')]
    need(len(A) == 6 and all(r['the word tax can be read'] == 'no' and 'tax' not in r['words on the money'].lower() for r in A), 'tax in the six ads')
    need([r['place on page 13'] for r in A if r['contributions can be read'] == 'yes'] == ['lower left'], 'contributions in one ad')
    need(sum(r['a firearm is named'] == 'yes' for r in A) == 5 and sum(r['cut off by See more'] == 'yes' for r in A) == 1, 'firearms in five ads')
    v = {r['id']: (int(r['percent']), int(r['people asked'])) for r in S}
    need(v == {'knew': (34, 2919), 'waste': (17, 1343), 'self': (76, 2919), 'support': (86, 2919), 'oppose': (3, 2919)}, 'the survey numbers')
    n = {r['id']: [float(r[k].strip('$').replace(',', '')) for k in ('Google', 'Facebook', 'together')] for r in C}
    need(all(abs(a+b-c) < .005 for a, b, c in n.values()) and n['shown'][2] == 37913986, 'the ad numbers add up')
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# '+TITLE+'\n\n![') and len(alt) < 1000, 'headline or ALT')
    for r in S:
        need(r['percent']+'%' in page, 'on the page: '+r['id'])
    for r in C:
        need(r['together'] in page, 'on the page: '+r['id'])
    for q in re.findall(r'^> (.+)$', page, re.M):
        need(any(q in r['exact words'] for r in Q), 'a passage of the page: '+q)
    with (ROOT/'sources.tsv').open(encoding='utf-8', newline='') as f:
        for r in csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE):
            if r['address'].startswith('tables/'):
                need(digest(ROOT/r['address']) == r['sha256'], r['file'])
            elif args.papers:
                need(digest(args.papers/r['file']) == r['sha256'], r['file'])
    if args.papers:
        text = {k: (args.papers/k).read_text(encoding='utf-8') for k in {r['file'] for r in Q if r['file'].endswith('.txt')}}
        seen = 0
        for r in Q:
            if r['how read'] == 'read in the picture':
                continue
            m = re.fullmatch(r'(?:PDF )?page (\d+)', r['place'])
            s = clean(text[r['file']].split('\f')[int(m[1])-1] if m else text[r['file']])
            need(r['exact words'] in s, 'not in its document: '+r['what'])
            need(r['exact words']+'zz' not in s, 'control')
            seen += 1
        pages = [clean(s) for s in text['survey.txt'].split('\f')]
        for r in S:
            s = pages[int(r['PDF page'])-1]
            need(r['words that must stand on that page'] in s and re.search(r'\b'+r['percent']+r'\b', s), 'survey: '+r['id'])
        need('Waste / general anti-gov sentiment 17' in pages[55] and 'n=1343' in pages[55] and 'n=202' in pages[80], 'the 17% and its graph')
        s = clean(text['campaign.txt'].split('\f')[5])
        for r in C:
            need(all(r[k] in s for k in ('Google', 'Facebook', 'together')), 'campaign: '+r['id'])
        need('tax' not in clean(text['campaign.txt'].split('\f')[12]).lower() and 'taxes' in clean(text['campaign.txt'].split('\f')[2]), 'tax in the report')
        j = json.loads((args.papers/'award_F23AP00486_014.json').read_text(encoding='utf-8'))
        need(j['total_obligation'] == 274985 and j['date_signed'] == '2023-02-24' and j['awarding_agency']['toptier_agency']['name'] == 'Department of the Interior', 'the award')
        with Image.open(ROOT/'build/crops/texas_ad.png') as z:
            need(ImageChops.difference(z.convert('RGB'), ad_crop(args.papers/'campaign.pdf')).getbbox() is None, 'the Texas ad')
        print(seen, 'quotations found as text;', len(Q)-seen, 'stand in the pictures of page 13; the Texas ad cut out again and equal.')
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
