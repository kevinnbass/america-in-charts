"""count.py --write : tables and the four cards' order sheets out of sources/*.tsv, then the cards; count.py --check : the same again, stops on one changed digit."""
import csv,json,sys,subprocess,filecmp,tempfile
from pathlib import Path
R=Path(__file__).resolve().parent.parent
def rows(f): return list(csv.DictReader(open(R/f,encoding='utf-8'),delimiter='\t'))
A={r['model']:r for r in rows('sources/artificial_analysis_page_data.tsv')}; S={r['what']:r for r in rows('sources/spacexsi_launch_page.tsv')}
cost=lambda m:round(float(A[m]['cost_per_task_usd']),2); ix=lambda m:round(float(A[m]['index'])); mi=lambda m:round(float(A[m]['seconds_per_task'])/60); ha=lambda m:round(100*float(A[m]['wrong_when_not_right']))
H,X,AS,OP,FA,NE='Grok 5 (high)','Grok 5 (max)','GPT-6.3 Astra (max)','Claude Opus 5.6 (max)','Claude Fable 5.2 (max)','Gemini 4 Neon (xhigh)'
short=lambda m:m.split(' (')[0]; src='Source: artificialanalysis.ai, read January 2, 2027.'
out_price=lambda m:int(A[m]['usd_per_million_tokens_written']); OH='Claude Opus 5.6 (high)'
C={'CARD':dict(title='Grok 5 charges $6. Its top rivals *charge $15 to $40*.',sub='What the makers charge for a million tokens that the AI writes',bars=dict(head='The five AIs with the highest scores',rows=[dict(name=short(m),value=out_price(m),label=f'${out_price(m)}',red=m==X) for m in(X,NE,OP,AS,FA)]),foot=[f'What a task costs also depends on how much an AI writes: on the Artificial Analysis index Claude Opus 5.6 at the setting "high" costs ${cost(OH):.2f} a task, Grok 5 at "high" ${cost(H):.2f}. '+src]),
'CARD_2':dict(title='When Grok 5 doesn\'t know, it *says so*',sub='How often an AI gave a wrong answer when it didn\'t have the right one',bars=dict(head='Share of wrong answers among all that weren\'t right',rows=[dict(name=short(m),value=ha(m),label=f'{ha(m)}%',red=m==X) for m in(X,NE,OP,FA,AS)]),foot=['The five AIs are the top five by score on the Intelligence Index, each at its top setting. Two smaller Gemini models have 4 percent. Test: AA-Omniscience. '+src]),
'CARD_3':dict(title='At full power, Grok 5 is done in *about half the time*',sub='Average time per task on the Artificial Analysis Intelligence Index',bars=dict(head='Minutes, each AI at its top setting. In brackets: the score',rows=[dict(name=f'{short(m)} ({ix(m)})',value=mi(m),label=f'{mi(m)} min',red=m==X) for m in(X,AS,NE,OP,FA)]),foot=[f'The five AIs with the highest scores, each at its top setting. At the setting "high" Grok 5 takes {float(A[H]["seconds_per_task"])/60:.1f} minutes, and Claude Opus 5.6 takes {float(A[OH]["seconds_per_task"])/60:.1f} with a score of {ix(OH)}. '+src]),
'CARD_4':dict(title='Grok went *from 33 to 95 percent* on real rocket engineering',sub='SpaceX\'s own test: problems its engineers had to solve to build reusable rockets',bars=dict(head='Score, in percent',rows=[dict(name='Grok 4.7',value=float(S['gnc_grok47_high']['value']),label=S['gnc_grok47_high']['value']+'%'),dict(name='Grok 5',value=float(S['gnc_grok5_high']['value']),label=S['gnc_grok5_high']['value']+'%',red=True)]),foot=['The test is SpaceX\'s own and isn\'t public. Both at the setting "high". Grok 5 used 122,000 tokens on average, Grok 4.7 191,000. Source: spacexsi.com, "Introducing Grok 5", December 31, 2026.'])}
T='model\tsetting\tscore\tusd_per_million_tokens_written\tcost_per_task_usd\tminutes_per_task\twrong_when_not_right_percent\n'+''.join(f"{short(m)}\t{m.split('(')[1][:-1]}\t{ix(m)}\t{out_price(m)}\t{cost(m):.2f}\t{float(A[m]['seconds_per_task'])/60:.1f}\t{100*float(A[m]['wrong_when_not_right']):.1f}\n" for m in(H,X,AS,OP,OH,FA,NE))
def out(d):
    (d/'tables').mkdir(exist_ok=True); (d/'build/cards').mkdir(parents=True,exist_ok=True); (d/'tables/five_ais.tsv').write_text(T,encoding='utf-8')
    for k,v in C.items(): (d/f'build/cards/{k}.json').write_text(json.dumps(v,ensure_ascii=False,indent=1),encoding='utf-8'); r=subprocess.run([sys.executable,'-IB',str(R/'build/bigcard.py'),str(d/f'build/cards/{k}.json'),str(d/f'{k}.png')],capture_output=True,text=True); assert r.returncode==0,(k,r.stdout,r.stderr)
KEEP=['tables/five_ais.tsv',*[f'{k}.png' for k in C],*[f'build/cards/{k}.json' for k in C]]
if '--write' in sys.argv:
    with tempfile.TemporaryDirectory() as t:
        out(Path(t)); [(R/f).write_bytes((Path(t)/f).read_bytes()) for f in KEEP]; print('written')
else:
    with tempfile.TemporaryDirectory() as t:
        t=Path(t); out(t); bad=[f for f in KEEP if not filecmp.cmp(t/f,R/f,shallow=False)]
    page=(R/'README.md').read_text(encoding='utf-8'); bad+=[f'README lacks {w}' for m in(H,X,AS,OP,OH,FA,NE) for w in(f'${cost(m):.2f}',f"{100*float(A[m]['wrong_when_not_right']):.1f}%") if w not in page]
    print('STOP: '+', '.join(bad) if bad else 'ALL OK'); sys.exit(bool(bad))
