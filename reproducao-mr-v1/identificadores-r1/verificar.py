"""Verifica pacote exportado OIE R1; sem rede ou dependências externas."""
from pathlib import Path
import csv,json,hashlib,collections
R=Path(__file__).resolve().parent
def read(n):
 with (R/n).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f,delimiter=';'))
for l in (R/'SHA256SUMS.txt').read_text().splitlines():
 h,n=l.split('  ',1);assert hashlib.sha256((R/n).read_bytes()).hexdigest()==h,n
o=read('18N18/OCORRENCIAS.csv');s=read('18N18/SERIAIS_286.csv');pairs=read('18N16/CASOS_42.csv')
assert len(o)==1113 and len(s)==286 and len({x['serial'] for x in o})==286
assert len({(x['lote'],x['chave']) for x in o})==981
assert len(pairs)==42 and sum(x['id_situacao']=='MESMA_URNA' for x in pairs)==41
assert sum(int(x['a_dia2'])>0 for x in pairs)==38 and sum(int(x['a_dia2']) for x in pairs)==44
assert collections.Counter(x['tipo_declarado'] for x in o)=={'VPP':965,'ADH':133,'VOTA':4,'OUTRAS':11}
assert sum(bool(x['geracao_comum_censo']) for x in s)==285
assert sum(int(x['urnas_total_censo'])>1 for x in s)==269
assert sum(x['vota_iniciado_ambos']=='True' for x in s)==0
a=read('ADH_19.csv');assert len(a)==19 and sum(int(x['urnas_intersecao'])>0 for x in a)==13
pr=json.loads((R/'18N18/PROVAS_SEM_ID_DRIVE.json').read_text());assert len(pr)==981
assert sum(len(x['oc']) for x in pr)==1113
pkey=lambda x:(x['lote'],x['chave'],x['serial'],int(x['linha']),x['sha256_linha'],x['sha256_jez'],x['sha256_logd'])
assert {pkey(x) for x in o}=={pkey(x) for p in pr for x in p['oc']}
assert len({x['id'] for x in pr})==981
c=json.loads((R/'RELOGIO_329_RECUOS_E_4_AJUSTES_ADH.json').read_text());assert len(c['recuos_pdf'])==329 and len(c['conferencias_diretas'])==4
cf=read('18N16/CONFRONTO_18N15.csv');assert len(cf)==84 and sum(x['estado']=='CONFERE' for x in cf)==83
sp=json.loads((R/'CONFRONTO_SUPLEMENTAR_SP2.json').read_text());assert sp['comparacao']=='CONFERE' and len(sp['campos'])==7
l=next(x for x in read('18N16/RELEITURA_18N15.csv') if x['lote']=='SP2' and x['chave']==sp['chave'])
assert all(l[k]==v for k,v in sp['campos'].items())
n=json.loads((R/'18N15/RESUMO_NACIONAL.json').read_text());assert n['status']=='COMPLETO' and n['lidas']==998354 and n['lotes_completos']==56
print('CONFERE: SHA-256 dos produtos; 286 seriais; 981 logs; 1113 ocorrências; 42 pares; 19 ADH; 329 recuos; confronto complementar 84/84.')
