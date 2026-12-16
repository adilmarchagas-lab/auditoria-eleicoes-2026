"""Verificador independente de estrutura, contagem e integridade da base candidata V7.
Não verifica novamente assinaturas eleitorais. Desenvolvimento Adilmar Chagas.
Uso: python VERIFICAR_BASE_V7.py [V7_CANDIDATOS_DADOS.zip]
"""
import collections,csv,datetime,hashlib,io,json,re,sys,zipfile
from pathlib import Path

def check(cond,msg):
    if not cond: raise ValueError(msg)
def main(path):
    p=Path(path)
    with zipfile.ZipFile(p) as z:
        check(z.testzip() is None,'CRC divergente')
        m=json.loads(z.read('MANIFESTO_CANDIDATOS.json'))
        check(len(z.namelist())==len(set(z.namelist()))==6,'Arquivos inesperados ou duplicados')
        check(set(z.namelist())==set(m['arquivos'])|{'MANIFESTO_CANDIDATOS.json'},'Inventário divergente')
        for n,v in m['arquivos'].items():
            b=z.read(n)
            check((len(b),hashlib.sha256(b).hexdigest(),hashlib.sha512(b).hexdigest())==(v['bytes'],v['sha256'],v['sha512']),n+' divergente')
        fields=['uf','turno','municipio_tse','zona','secao']
        def rows(n,expected):
            with io.TextIOWrapper(z.open(n),encoding='utf-8-sig') as f:
                reader=csv.DictReader(f,delimiter=';');check(reader.fieldnames==expected,'Colunas divergentes: '+n)
                for r in reader:
                    check(None not in r and all(x is not None for x in r.values()),'Linha incompleta');yield r
        def key(r):return tuple(r[k] for k in fields)
        seen={};cs=set();cnt=collections.Counter();hex64=re.compile('[0-9a-f]{64}');uf=set('AC AL AM AP BA CE DF ES GO MA MG MS MT PA PB PE PI PR RJ RN RO RR RS SC SE SP TO ZZ'.split())
        for r in rows('AC_URNA_REGISTROS_199942.csv',fields+['tipo_vsc','vsc_sha256','cert_sha256_legado']):
            k=key(r);check(k not in seen and k[0] in uf and k[1] in ('1','2') and all(x.isascii() and x.isdecimal() for x in k[2:]),'Chave inválida/duplicada')
            check(r['tipo_vsc'] in ('VOTA','SA') and all(hex64.fullmatch(r[x]) for x in ('vsc_sha256','cert_sha256_legado')),'Tipo/hash inválido')
            seen[k]=(r['tipo_vsc'],r['vsc_sha256'],r['cert_sha256_legado']);cs.add(r['cert_sha256_legado']);cnt[(k[0],k[1],r['tipo_vsc'])]+=1
        check(len(seen)==199942 and len(cs)==101756,'Censo divergente')
        pkeys=set();pcert=set();pt=collections.Counter()
        for r in rows('AC_URNA_PRIORIDADES_98.csv',fields+['vsc_sha256','cert_sha256_legado','cert_not_before_utc','ac_not_after_utc']):
            k=key(r);check(k not in pkeys and seen.get(k)==('VOTA',r['vsc_sha256'],r['cert_sha256_legado']),'Prioridade divergente')
            check(r['ac_not_after_utc']=='2026-07-18T21:59:57+00:00' and datetime.datetime.fromisoformat(r['cert_not_before_utc'])>datetime.datetime.fromisoformat(r['ac_not_after_utc']),'Cronologia divergente');pkeys.add(k);pcert.add(r['cert_sha256_legado']);pt[k[1]]+=1
        check(len(pkeys)==98 and len(pcert)==54 and dict(pt)=={'1':45,'2':53},'Contagem de prioridades divergente')
        pairs=set()
        for r in rows('AC_URNA_RESUMO_UF_TURNO.csv',['uf','turno','vota','sa','total_ac_urna']):
            k=(r['uf'],r['turno']);check(k not in pairs and k[0] in uf and k[1] in ('1','2'),'UF-turno inválido');pairs.add(k)
            check(int(r['vota'])==cnt[(*k,'VOTA')] and int(r['sa'])==cnt[(*k,'SA')] and int(r['total_ac_urna'])==cnt[(*k,'VOTA')]+cnt[(*k,'SA')],'Resumo divergente')
        check(len(pairs)==56,'Cobertura UF-turno divergente')
        tipos=collections.Counter(x[0] for x in seen.values());turnos=collections.Counter(k[1] for k in seen)
        check(dict(tipos)=={'VOTA':199884,'SA':58} and dict(turnos)=={'1':99985,'2':99957},'Totais divergentes')
        return {'status':'INTEGRIDADE_E_ESTRUTURA_CONFERIDAS','arquivos_conferidos':len(m['arquivos']),'crc':'OK','registros':len(seen),'chaves_duplicadas':0,'hashes_legados_distintos':len(cs),'tipos':dict(tipos),'turnos':dict(turnos),'prioridades':len(pkeys),'prioridades_distintos':len(pcert),'prioridades_turnos':dict(pt),'uf_turno':len(pairs),'homologacao_integral':False,'publicado':False,'manifesto_sha256':hashlib.sha256(z.read('MANIFESTO_CANDIDATOS.json')).hexdigest(),'zip_sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'zip_sha512':hashlib.sha512(p.read_bytes()).hexdigest()}
if __name__=='__main__':print(json.dumps(main(sys.argv[1] if len(sys.argv)>1 else 'V7_CANDIDATOS_DADOS.zip'),ensure_ascii=False,indent=2))
