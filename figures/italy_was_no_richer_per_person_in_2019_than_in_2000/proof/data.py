"""Reads the saved files only. series: OECD volume (constant PPPs), OECD current PPPs, World Bank."""
import csv,json,os
H=os.path.dirname(os.path.abspath(__file__)); S=os.path.join(H,'sources')
def oecd(f):
    D={};st={}
    for x in csv.DictReader(open(os.path.join(S,f))):
        if x['TRANSACTION']=='B1GQ_POP':
            c,y=x['REF_AREA'],int(x['TIME_PERIOD']); assert y not in D.get(c,{}); D.setdefault(c,{})[y]=float(x['OBS_VALUE']); st[c,y]=x['OBS_STATUS']
    return D,st
def wb(f):
    m,r=json.load(open(os.path.join(S,f))); assert m['pages']==1; D={}
    for x in r:
        if x['value'] is not None: D.setdefault(x['countryiso3code'],{})[int(x['date'])]=x['value']
    return D
C,STATUS=oecd('oecd_gdp_pc_constant_ppp.csv'); N,_=oecd('oecd_gdp_pc_current_ppp.csv')
K=wb('NY.GDP.PCAP.KD.json'); K.update({c:v for c,v in wb('NY.GDP.PCAP.KD_LUX_ISL.json').items() if c in('LUX','ISL')})
FX=wb('NY.GDP.PCAP.CD.json'); TOT=wb('NY.GDP.MKTP.KD.json'); POP=wb('SP.POP.TOTL.json'); PPP=wb('NY.GDP.PCAP.PP.KD.json')
rel=lambda D,c,y:100*D[c][y]/D['USA'][y]
gap=lambda D,c,y:100-rel(D,c,y)
grow=lambda D,c,a,b=2025:100*(D[c][b]/D[c][a]-1)
YEARS=list(range(1970,2026))
WEST={'FRA':'France','DEU':'Germany','GBR':'Britain','ITA':'Italy','ESP':'Spain','NLD':'Netherlands','SWE':'Sweden','CHE':'Switzerland','IRL':'Ireland','NOR':'Norway','DNK':'Denmark','AUT':'Austria','BEL':'Belgium','FIN':'Finland','GRC':'Greece','PRT':'Portugal','LUX':'Luxembourg','ISL':'Iceland'}
