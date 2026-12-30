"""extract.py WORKBOOK.xlsx : takes the two sheets the page reads out of the Global Carbon Budget's workbook, cell for cell, as text. The address of the workbook stands in sources.tsv. Needs openpyxl."""
import sys,os
import openpyxl
S=os.path.dirname(os.path.abspath(__file__))+'/sources/'
w=openpyxl.load_workbook(sys.argv[1],data_only=True)
for sheet,name in(('Territorial Emissions','gcb2026_territorial_emissions.tsv'),('Consumption Emissions','gcb2026_consumption_emissions.tsv')):
    with open(S+name,'w',encoding='utf-8') as f:
        for r in w[sheet].iter_rows(values_only=True): f.write('\t'.join('' if v is None else ' '.join(str(v).split()) for v in r)+'\n')
