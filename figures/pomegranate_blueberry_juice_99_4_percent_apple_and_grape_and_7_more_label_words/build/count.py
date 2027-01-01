#!/usr/bin/env python3
"""Eight words on food labels and what federal rules let them mean (Python 3 alone).
  python3 build/count.py           reads the official rules in sources/ and writes tables/*.tsv
  python3 build/count.py --check   reads them again, compares with the tables and the page; exit 1 on any difference"""
import csv, os, re, sys
import xml.etree.ElementTree as ET
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def rule(name):
    """the whole text of a rule as the Government Publishing Office prints it, spaces made even"""
    t = ' '.join(''.join(ET.parse(f'{ROOT}/sources/cfr2026_{name}.xml').getroot().itertext()).split())
    return re.sub(r'\s+([,.;])', r'\1', t.replace('\u00ad', ''))
def rows(name):
    with open(f'{ROOT}/sources/{name}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t', quoting=csv.QUOTE_NONE))
def said(what): return [r['words'] for r in rows('passages.tsv') if r['what'] == what]
# word on the label, what the rule lets it mean, what the label must still say, place, file, the rule's words
WORDS = [
 ('Pomegranate Blueberry', 'a drink can be named after a juice that is only a small part of it', 'that the named juice is a flavor, or its share', '21 CFR 102.33(d)', '21_102_33',
  'where the named juice is not the predominant juice, the common or usual name for the product shall: (1) Indicate that the named juice is present as a flavor or flavoring'),
 ('Nondairy', 'a creamer can contain sodium caseinate, an ingredient made from milk', 'a note such as "a milk derivative" in the ingredient list', '21 CFR 101.4(d)', '21_101_4',
  'if the manufacturer uses the term “nondairy” on a creamer that contains sodium caseinate, it shall include a parenthetical term such as “a milk derivative” after the listing of sodium caseinate in the ingredient list.'),
 ('Fresh', 'a raw food can have been treated with radiation, up to 1 kilogray', 'a logo and "Treated with radiation" or "Treated by irradiation"', '21 CFR 101.95(c)(1)(iv) and 179.26(c)', '21_101_95',
  'The treatment of raw foods with ionizing radiation not to exceed the maximum dose of 1 kiloGray in accordance with § 179.26 of this chapter.'),
 ('Ice cream', 'coloring can be added without naming it', 'dyes that a safety rule says must be named, Yellow No. 5 for one', '21 CFR 135.110(g) and 101.22(k)(3)', '21_135_110',
  'artificial color need not be declared in ice cream, except as required by § 101.22(c) or (k) of this chapter.'),
 ('Wheat flour', 'white flour, freed from bran', '"whole wheat" is the name of the other one', '21 CFR 137.105(a)', '21_137_105',
  'Flour, white flour, wheat flour, plain flour, is the food prepared by grinding and bolting cleaned wheat'),
 ('Natural flavor', 'it can come from meat, seafood, eggs or dairy', 'salt, MSG and protein hydrolysates by name', '21 CFR 101.22(a)(3)', '21_101_22',
  'plant material, meat, seafood, poultry, eggs, dairy products, or fermentation products thereof, whose significant function in food is flavoring rather than nutritional.'),
 ('Proprietary blend', 'one total weight for all the herbs, no amount for each', 'each herb by name, the heaviest first', '21 CFR 101.36(c)', '21_101_36',
  'The quantitative amount by weight specified for the proprietary blend shall be the total weight of all other dietary ingredients contained in the proprietary blend'),
 ('Product of USA, before 2026', 'meat from an animal born, raised and slaughtered abroad', 'nothing more in those words; since January 1, 2026 all four steps must be in the United States', '89 FR 19486; 9 CFR 412.3(a)', '9_412_3',
  'derived from animals born, raised, slaughtered, and processed in the United States.')]
def juice(): return [(n, float(p)) for p, n in re.findall(r'([\d.]+)% (apple and grape|pomegranate|blueberry|raspberry)', said('court')[0])]
def weight():
    cream = float(re.search(r'weighs not less than ([\d.]+) pounds to the gallon', rule('21_135_110')).group(1))
    m = {r['attribute'].rsplit('-', 1)[1]: float(r['value']) for r in rows('usda_whole_milk_2021.tsv')}
    return cream, m['Pounds'] / m['Gallons']
def survey(): return int(re.match(r'Just (\d+) percent', said('usda_survey')[0]).group(1)), int(re.match(r'(\d+) percent', said('usda_survey')[1]).group(1))
def tables():
    c, m = weight(); s = survey()
    T = {'1_eight_words.tsv': [('word_on_the_label', 'what_the_rule_lets_it_mean', 'what_the_label_must_still_say', 'rule', 'words_of_the_rule')] + [w[:4] + (w[5],) for w in WORDS],
         '2_the_juice.tsv': [('juice', 'percent')] + juice(),
         '3_pounds_in_a_gallon.tsv': [('food', 'pounds'), ('ice cream, at least', c), ('whole milk, 2021', f'{m:.1f}')],
         '4_product_of_usa_survey.tsv': [('answer', 'percent'), ('processed in the USA, the animal can come from abroad (the meaning at that time)', s[0]), ('born, raised, slaughtered and processed in the USA', s[1])]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in T.items()}
def page_rows():
    c, m = weight(); s = survey()
    return [f'| **{w[0]}** | {w[1]} | {w[2]} | {w[3]} |' for w in WORDS] + [f'| {n} | {p:g}% |' for n, p in juice()] + [f'| ice cream, at least | {c:g} |', f'| whole milk | {m:.1f} |', f'| only processed in the USA, the meaning at that time | {s[0]}% |', f'| born, raised, slaughtered and processed in the USA | {s[1]}% |']
def check():
    bad = []
    def ok(what, good): print('OK ' if good else 'BAD', what); good or bad.append(what)
    for w in WORDS: ok(f'the rule has these words: {w[0]}', w[5] in rule(w[4]))
    ok('the logo and the two statements', all(x in rule('21_179_26') for x in ('Treated with radiation', 'Treated by irradiation', 'shall bear the following logo')))
    ok('color in butter, cheese and ice cream', 'butter, cheese, or ice cream, it need not be declared in the ingredient list unless such declaration is required' in rule('21_101_22'))
    ok('the flour is freed from bran', 'The flour is freed from bran coat, or bran coat and germ' in rule('21_137_105'))
    ok('the herbs in order of weight', 'shall be declared in descending order of predominance by weight' in rule('21_101_36'))
    j = juice(); ok('the juices make 100 percent', round(sum(p for _, p in j), 6) == 100 and len(j) == 4)
    ok('the two fruits in the name make half a percent', round(sum(p for n, p in j if n in ('pomegranate', 'blueberry')), 6) == .5)
    c, m = weight(); ok('pounds in a gallon, 4.5 and 8.6', c == 4.5 and round(m, 1) == 8.6)
    ok('survey, 16 and 47 percent', survey() == (16, 47))
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    with open(f'{ROOT}/README.md', encoding='utf-8') as f: page = f.read()
    ok('rows of the tables on the page', [l for l in page.splitlines() if l.startswith('| ') and not l.startswith(('| On the', '| Juice', '| One gallon', '| What'))] == page_rows())
    ok('numbers in the text of the page', all(x in page for x in ('99.4% apple and grape', 'Half of one percent', '16% picked')))
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
    if '--rows' in sys.argv: print('\n'.join(page_rows()))
