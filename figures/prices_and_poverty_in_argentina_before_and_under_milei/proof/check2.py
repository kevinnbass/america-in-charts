"""check2.py : every number of text and card a second time, from OTHER files than build.py uses. Run with python"""
import csv,json,re,xlrd
from pathlib import Path
P=Path(__file__).resolve().parent.parent/'papers'; n=lambda s:float(str(s).replace(',','.'))
S=xlrd.open_workbook(P/'sh_ipc_divisiones.xls')
def row(name):
    s=S.sheet_by_name(name); h=next(s.row_values(i) for i in range(s.nrows) if s.cell_value(i,0)=='Total nacional'); g=next(s.row_values(i) for i in range(s.nrows) if s.cell_value(i,0)=='Nivel general')
    return {'%d-%02d'%xlrd.xldate_as_tuple(a,S.datemode)[:2]:b for a,b in zip(h[1:],g[1:]) if a!=''}
m,y=row('Variación mensual IPC Nacional'),row('Var. interanual IPC Nacional')
assert (m['2023-11'],m['2023-12'],m['2026-11'])==(12.8,25.5,1.5) and max(m.values())==25.5 and len(m)==119
assert (y['2023-11'],y['2026-11'],y['2024-04'])==(160.9,31.9,289.4)
d=[r for r in csv.reader(open(P/'ipc_var_datos.csv'))][1:]; k=0
for a,b in d:
    if b: assert abs(100*float(b)-m[a[:7]])<0.0501,(a,b); k+=1
t=(P/'ipc_press_dec2026.txt').read_text(); assert 'alza mensual de 1,5% en noviembre de 2026' in t
e=re.sub(r'\s+',' ',(P/'eph_pobreza_sep2026.txt').read_text()); assert 'Personas 52,9 38,1 31,6 28,2 32,3' in e
assert 'el ingreso per cápita familiar aumentó 11,5%' in e and '21,4% (CBA) y 19,6% (CBT)' in e
s=xlrd.open_workbook(P/'cuadros_pobreza_sep2026.xls').sheet_by_name('Cuadro 3.2')   # another table: its row Total, third of every... Total de pobres
r=[n(c) for c in s.row_values(25)[1:] if c!='']; q=[round(r[i+3],1) for i in range(0,len(r),5)]
assert len(q)==20 and q[14:]==[41.7,52.9,38.1,31.6,28.2,32.3] and min(q[7:15])==36.5,q
w={x['date']:x['value'] for x in json.load(open(P/'wb_pov.json'))[1]}; print('World Bank copy of the national line:',{a:w[a] for a in('2022','2023','2024','2025')})
b=re.sub(r' +',' ',(P/'worldbank_mpo_arg.txt').read_text())
assert 'Fiscal balance (% of GDP) -4.5 0.2' in b and 'Revenues (% of GDP) 33.5 32.2' in b; print('spending % of GDP 2023, 2024:',round(33.5+4.5,1),round(32.2-0.2,1))
l=re.sub(r'\s+',' ',(P/'letter_economists_2023.txt').read_text()); assert 'A major reduction in government spending would increase already high levels of poverty and inequality, and could' in l
f=(P/'batimes_devaluation.txt').read_text(); assert 'devaluation of more than 50 percent' in f and 'took office on Sunday' in f and 'on Tuesday' in f
try: assert m['2023-11']==12.9
except AssertionError: print('control: a wrong number is refused')
print('check2 ok; datos.gob.ar agrees in',k,'months')
