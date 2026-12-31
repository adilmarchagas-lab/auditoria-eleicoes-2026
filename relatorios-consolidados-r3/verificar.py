from pathlib import Path
import hashlib,json,csv
p=Path(__file__).resolve().parent
for line in (p/'SHA256SUMS.txt').read_text().splitlines():
    h,n=line.split('  ',1)
    assert hashlib.sha256((p/n).read_bytes()).hexdigest()==h,n
d=json.loads((p/'INDICADORES_PUBLICOS.json').read_text())
t=d['multissecao']['recontagem_portal']['turns']
assert sum(x['pairs'] for x in t.values())==13212
assert sum(x['lines'] for x in t.values())==9932
assert sum(x['sections'] for x in t.values())==17774
assert all(sum(x['scope'].values())==x['pairs'] for x in t.values())
assert 7501+4976-302==12175
m=d['M10_20']
assert m['excesso_H_secoes']+m['deficit_V_secoes']==m['prioritarios']
assert m['presidente_conferem']-m['escopo_adicional_conferem']==m['pendencia_escopo_adicional']
r=list(csv.DictReader((p/'M10_974_PRIORIDADES_POR_TRE.csv').open(encoding='utf-8-sig'),delimiter=';'))
assert sum(int(x['prioridades']) for x in r)==974
s=d['terminal'];assert s['VOTA_elegiveis']+s['VOTA_ressalvas_documentais']+s['SA_sem_LOGD_separadas']==s['secoes_turno_inventario']
assert d['homologacao_integral'] is False
print('Manifesto e agregados públicos conferem; não constitui homologação nem releitura de logs brutos.')
