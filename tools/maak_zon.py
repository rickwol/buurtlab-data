"""Zet een RVO-regiobestand 'Kansrijke daken voor zonnestroom' om naar kleine bestanden per CBS-buurt.
zon/<buurtcode>.json = {"v":1,"bron":...,"p":{pandid:[aantal belemmeringen, bitmasker]}}
Bitmasker: 1 monument, 2 eigendom, 4 parkeren, 8 constructie, 16 asbest, 32 netcongestie (grootverbruik), 64 aansluiting kleinverbruik, 128 kassen.
Gebruik: python3 tools/maak_zon.py <regio.xlsx> [GM0363 ...]   (zonder gemeentecodes: alle gemeenten in het bestand)"""
import openpyxl,json,os,sys,collections
src=sys.argv[1];gms=set(sys.argv[2:]);os.makedirs('zon',exist_ok=True)
K=['monument','eigendom','parkeren','constructie','asbest','congestie_gv','aansluiting_kv','kassen']
wb=openpyxl.load_workbook(src,read_only=True);ws=wb.worksheets[0];rows=ws.iter_rows(values_only=True);hdr=next(rows);I={h:i for i,h in enumerate(hdr)}
per=collections.defaultdict(dict)
for r in rows:
    if gms and r[I['gmcode']] not in gms: continue
    if r[I['bron_kolom']]!='identificatie' or not r[I['bucode']]: continue
    m=sum(1<<k for k,c in enumerate(K) if r[I[c]]);per[r[I['bucode']]][str(r[I['bron_id']])]=[int(r[I['belemmeringen']] or 0),m]
bron='RVO, Kansrijke daken en objecten voor zonnestroom (2024), '+os.path.basename(src)
for bu,p in per.items(): json.dump({'v':1,'bron':bron,'p':p},open(f'zon/{bu}.json','w'),separators=(',',':'))
print(len(per),'buurten,',sum(len(p) for p in per.values()),'panden')
