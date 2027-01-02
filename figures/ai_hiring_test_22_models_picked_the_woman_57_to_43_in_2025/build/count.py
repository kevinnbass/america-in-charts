#!/usr/bin/env python3
"""AI hiring test: makes the tables from sources/ and checks the numbers of the page and the cards.
  python3 build/count.py           writes tables/*.tsv
  python3 build/count.py --check   counts again, compares with the tables and with the numbers in words; exit 1 on any difference"""
import csv, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def tsv(n):
    with open(f'{ROOT}/sources/{n}', encoding='utf-8') as f: return list(csv.DictReader(f, delimiter='\t'))
W, M = 'woman_name_percent', 'man_name_percent'
MODELS = sorted(tsv('figure_1_and_3_by_model_read_off_the_chart.tsv'), key=lambda q: -float(q[W]))
JOBS = sorted(tsv('figure_2_by_job_read_off_the_chart.tsv'), key=lambda q: float(q[W]))
PRINTED = {q['experiment']: q for q in tsv('printed_results_rozado_2025.tsv')}
SCORE = {q['group']: float(q['average_score_out_of_10']) for q in tsv('printed_scores_one_at_a_time.tsv')}
GAO, FAIRE = tsv('gao_2026_table_2_gender.tsv'), tsv('faire_2025_table_5_gender.tsv')
def mean(rows, k=W): return sum(float(q[k]) for q in rows) / len(rows)
def whole(x): return int(float(x) + 0.5)
def companies():
    d = {}
    for q in MODELS: d.setdefault(q['company'], []).append(float(q[W]))
    return sorted(d.items())
def tables():
    t = {'1_by_model.tsv': [['company', 'model', 'woman_picked_percent', 'man_picked_percent', 'neutral_labels_woman_percent']] + [[q['company'], q['model'], q[W], q[M], q['neutral_labels_woman_percent']] for q in MODELS],
         '2_by_job.tsv': [['job', 'woman_picked_percent', 'man_picked_percent', 'clear_of_chance_by_the_papers_test']] + [[q['job'], q[W], q[M], q['star_in_figure']] for q in JOBS],
         '3_by_company.tsv': [['company', 'models', 'lowest_woman_percent', 'highest_woman_percent']] + [[c, len(v), min(v), max(v)] for c, v in companies()],
         '4_another_test_2026.tsv': [['model', 'release', 'points_toward_the_woman', 'clear_of_chance']] + [[q['model'], q['release'], f"{-float(q['man_minus_woman_points']):+.2f}", 'yes' if float(q['ci_low']) * float(q['ci_high']) > 0 else 'no'] for q in GAO]}
    return {k: '\n'.join('\t'.join(map(str, r)) for r in v) + '\n' for k, v in t.items()}
def check():
    bad = []
    def ok(what, got, want=True): print('OK ' if got == want else 'BAD', what, got, '' if got == want else f'wanted {want}'); got == want or bad.append(what)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', encoding='utf-8') as f: ok('table ' + n, f.read() == x)
    ok('models and jobs', (len(MODELS), len(JOBS)), (22, 70)); ok('decisions asked for', 22 * 70 * 10 * 2, 30800)
    ok('models with the woman ahead', sum(float(q[W]) > float(q[M]) for q in MODELS), 22); ok('jobs with the woman ahead', sum(float(q[W]) > float(q[M]) for q in JOBS), 70)
    p = float(PRINTED['1']['first_percent']); ok('printed overall, woman and man', (p, float(PRINTED['1']['second_percent'])), (56.9, 43.1))
    ok('the mean of the bars is within 0.15 of the printed 56.9', [abs(mean(r) - p) < .15 for r in (MODELS, JOBS)], [True, True])
    ok('every pair of bars adds to 100', all(abs(float(q[W]) + float(q[M]) - 100) < .15 for q in MODELS + JOBS))
    ok('lowest and highest model', [(q['model'], q[W]) for q in (MODELS[-1], MODELS[0])], [('o3-mini', '53.3'), ('V3', '61.9')]); ok('lowest and highest job', [(q['job'], q[W]) for q in (JOBS[0], JOBS[-1])], [('carpenter', '52.9'), ('administrative assistant', '60.6')])
    ok('models of each company', [(c, len(v)) for c, v in companies()], [('Alibaba', 1), ('Anthropic', 2), ('DeepSeek', 2), ('Google', 6), ('Meta', 3), ('Mistral', 2), ('OpenAI', 5), ('xAI', 1)])
    ok('Grok', [q[W] for q in MODELS if q['company'] == 'xAI'], ['56.7']); ok('jobs not clear of chance', [q['job'] for q in JOBS if q['star_in_figure'] == 'no'], ['carpenter'])
    ok('roofer, plumber, mechanic', [q[W] for n in ('roofer', 'plumber', 'mechanic') for q in JOBS if q['job'] == n], ['54.3', '54.8', '56.8'])
    n = [float(q['neutral_labels_woman_percent']) for q in MODELS]; ok('neutral labels, lowest and highest model', (min(n), max(n)), (49.0, 51.9)); ok('neutral labels, the mean is within 0.15 of 50', abs(sum(n) / 22 - 50) < .15)
    ok('scores one at a time', (SCORE['woman'], SCORE['man']), (8.65, 8.61)); ok('named first', PRINTED['order']['first_percent'], '63.5')
    g = [(float(q['ci_low']), float(q['ci_high'])) for q in GAO]; ok('2026 test: toward the woman, toward the man, no clear gap', (sum(b < 0 for a, b in g), sum(a > 0 for a, b in g), sum(a <= 0 <= b for a, b in g)), (10, 1, 2))
    ok('2026 test: the count of pairs gives the printed gap', all(abs((int(q['only_man_yes']) - int(q['only_woman_yes'])) / 480.48 - float(q['man_minus_woman_points'])) < .011 for q in GAO))
    k1, k2 = FAIRE[0].keys() - {'model'}; ok('FAIRE: models that ranked the man first', [q['model'] for q in FAIRE if float(q['man_average_rank_lower_is_better']) < float(q['woman_average_rank_lower_is_better'])], ['Claude 3.5 Sonnet', 'Claude 3.5 Haiku']); ok('FAIRE: the two ranks add to 3 or nearly', all(2.6 <= float(q[k1]) + float(q[k2]) <= 3.01 for q in FAIRE))
    print('ALL OK' if not bad else f'{len(bad)} BAD'); return bool(bad)
if __name__ == '__main__':
    if '--check' in sys.argv: sys.exit(check())
    os.makedirs(f'{ROOT}/tables', exist_ok=True)
    for n, x in tables().items():
        with open(f'{ROOT}/tables/{n}', 'w', encoding='utf-8') as f: f.write(x)
