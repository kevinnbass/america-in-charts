"""Step 4, after people.py: five people stood twice under two spellings (tables/merged_people.tsv, found by an outside reader and found again from the FEC's own lines). Their lines in tables/people.tsv get one number."""
import csv,os
P=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def merge():
    M={r['merged_into_it']:r['kept'] for r in csv.DictReader(open(P+'/tables/merged_people.tsv'),delimiter='\t')}
    rows=list(csv.reader(open(P+'/tables/people.tsv'),delimiter='\t')); T={}
    for r in rows[1:]:
        k=(int(M.get(r[0],r[0])),*r[1:5]); T[k]=[max(int(a),int(b)) for a,b in zip(T.get(k,(0,0,0)),r[5:])]
    with open(P+'/tables/people.tsv','w') as f:
        f.write('\t'.join(rows[0])+'\n')
        for k in sorted(T): f.write('\t'.join(map(str,(*k,*T[k])))+'\n')
    print(len(rows)-1,'lines before,',len(T),'after')
if __name__=='__main__': merge()
