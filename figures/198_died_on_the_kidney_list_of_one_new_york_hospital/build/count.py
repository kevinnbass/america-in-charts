"""Check the table, the page, the limits and all image pixels."""
import argparse, hashlib, re, sys
from pathlib import Path
from PIL import Image, ImageChops
sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import draw_card
ROOT = Path(__file__).resolve().parent.parent


def need(ok, what):
    if not ok:
        raise ValueError(what)


def check():
    K = draw_card.table('kidney_list_removals')
    n = {r['column at HRSA']: int(r['names']) for r in K}
    need(len(n) == 8 and sum(n.values()) == 2040 and (n['died'], n['too_sick_for_transplant']) == (198, 231), 'the kidney list')
    page, limits, alt = [(ROOT/k).read_text(encoding='utf-8') for k in ('README.md', 'LIMITS.md', 'ALT.txt')]
    need(page.startswith('# 198 died waiting for a kidney at one New York hospital\n') and len(alt) < 1000, 'headline or ALT')
    need(all(f"| {r['why the name came off']} | {r['names']} |" in page for r in K) and '| All | 2,040 |' in page, 'the list on the page')
    for link in re.findall(r'\]\((?!https:)([^)#]+)[^)]*\)', page+limits):
        need((ROOT/link).is_file(), 'local link '+link)
    for name, im in draw_card.pictures():
        with Image.open(ROOT/name) as saved:
            need(saved.size == im.size and ImageChops.difference(saved.convert('RGB'), im).getbbox() is None, 'Image differs: '+name)
    for line in (ROOT/'MANIFEST.sha256').read_text().splitlines():
        a, k = line.split('  ', 1)
        need(hashlib.sha256((ROOT/k).read_bytes()).hexdigest() == a, k)
    print('8 reasons, 2,040 names. Card, previews and manifest match.')
    print('count: PASS')


if __name__ == '__main__':
    p = argparse.ArgumentParser()
    p.add_argument('--check', action='store_true')
    p.parse_args()
    try:
        check()
    except (ValueError, KeyError) as exc:
        sys.exit('count: FAIL: '+str(exc))
