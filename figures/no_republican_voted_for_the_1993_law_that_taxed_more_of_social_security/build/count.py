#!/usr/bin/env python3
"""python3 build/count.py --check : adds up both votes and holds the page against the table."""
import csv,os,sys
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
V=[dict(r,yes=int(r['yes']),no=int(r['no'])) for r in csv.DictReader(open(R+'/tables/votes.tsv',encoding='utf-8'),delimiter='\t')]
def s(c,k): return sum(r[k] for r in V if r['chamber']==c)
def check():
    P=open(R+'/README.md',encoding='utf-8').read(); b=[]
    def ok(w,x):
        print('OK ' if x else 'BAD',w); x or b.append(w)
    ok('House 218 to 216',(s('House','yes'),s('House','no'))==(218,216)); ok('Senate 51 to 50 with the Vice President',(s('Senate','yes'),s('Senate','no'))==(51,50)); ok('no Republican yes',sum(r['yes'] for r in V if r['party']=='Republicans')==0)
    for r in V: ok('row '+r['chamber']+' '+r['party'],f"| {r['chamber']} | {r['party']} | {r['yes']} | {r['no']} |" in P)
    print('ALL OK' if not b else f'{len(b)} BAD'); return bool(b)
if __name__=='__main__': sys.exit(check())
