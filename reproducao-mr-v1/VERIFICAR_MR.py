#!/usr/bin/env python3
"""Recontagem dos dados públicos OIE V7 18N.7 R2. Usa somente biblioteca padrão.
Não reexecuta DAT/RDV originais nem valida assinaturas eleitorais."""
import argparse, csv, gzip, hashlib, io, json, zipfile
from collections import Counter
from pathlib import Path

ROOT=Path(__file__).resolve().parent
D=ROOT/'dados'
def require(ok,msg):
    if not ok: raise ValueError(msg)
def sha(b):return hashlib.sha256(b).hexdigest()
def load(p):return json.loads(p.read_text(encoding='utf-8-sig'))
def rows(p):
    with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f,delimiter=';'))
def num(s):return int(s or 0)

def verify(reconstruct=None):
    manifest=load(ROOT/'MANIFESTO_SHA256.json')
    for name,expected in manifest.items():
        p=(ROOT/name).resolve()
        require(ROOT in p.parents and p.is_file() and sha(p.read_bytes())==expected,'Produto inválido: '+name)
    print(f'Manifesto: {len(manifest)} produtos conferem')
    lots=rows(D/'R3_POR_LOTE.csv')
    term=load(D/'TERMO_FECHAMENTO.json')
    clos=load(D/'R3_FECHAMENTOS.json')
    require(len(lots)==len(clos)==56 and len({a['lote'] for a in lots})==56,'Lotes')
    fields=['lidas','A_brutos','A_unicos','A_secoes','B_unicos','B_secoes','ambas_secoes','SA_inventario','A_secoes_entre_ou_depois','A_secoes_entre_mesma_sessao_principal','A_secoes_pos_encerramento_principal']
    for t in '12':
        ls=[q for q in lots if q['lote'].endswith(t)]
        for k in fields:
            actual=sum(num(q[k]) for q in ls)
            require(actual==term['turnos'][t][k]==sum(clos[q['lote']]['totais'].get(k,0) for q in ls),f'{t}T {k}')
        print(t+'T:',term['turnos'][t]['lidas'],'seções VOTA; A',term['turnos'][t]['A_secoes'],'B',term['turnos'][t]['B_secoes'])
    require(sum(term['turnos'][t]['lidas'] for t in '12')==998354 and sum(term['turnos'][t]['SA_inventario'] for t in '12')==60,'Universo')
    c=rows(D/'COMPARACAO_OIE_UF_2T.csv')
    require(len(c)==28 and len({q['uf'] for q in c})==28,'28 UFs')
    for q in c:
        r=next(x for x in lots if x['lote']==q['uf']+'2')
        for key,m in [('lidas','lidas'),('A','A_secoes'),('B','B_secoes')]:
            require(num(q['oie_'+key])==num(q['v7_'+key])==num(r[m]),'Comparação '+q['uf']+' '+key)
    require(sum(num(q['pdf_PDF_BRUTOS']) for q in lots)==sum(num(q['pdf_MESMA_LINHA_ARQUIVO']) for q in lots)==531987 and sum(num(q['pdf_FASE_DIFERENTE']) for q in lots)==0,'PDF x DAT')
    print('Comparação OIE: 84/84 campos por UF, 531.987 correspondências arquivo/linha registradas no R3')
    # Montagem em memória e recontagem independente da referência tabular.
    parts=sorted((ROOT/'referencia').glob('parte-*.bin'))
    prov=load(D/'PROVENIENCIA_OIE.json')['referencia_zip']
    require(len(parts)==prov['partes'] and [p.name for p in parts]==[f'parte-{i:03d}.bin' for i in range(prov['partes'])],'Partes')
    payload=b''.join(p.read_bytes() for p in parts)
    require(len(payload)==prov['bytes'] and sha(payload)==prov['sha256'],'ZIP referência')
    with zipfile.ZipFile(io.BytesIO(payload)) as z:
        require(z.testzip() is None,'CRC referência')
        m=json.loads(z.read('MANIFESTO_SHA256.json'))
        require(set(z.namelist())==set(m)|{'MANIFESTO_SHA256.json'} and all(sha(z.read(k))==v for k,v in m.items()),'Manifesto interno')
        total=unique=sections=0
        for q in c:
            with z.open(q['uf']+'2.csv') as f:
                rr=list(csv.DictReader(io.TextIOWrapper(f,encoding='utf-8-sig'),delimiter=';'))
            # Identidade por metadados do evento, sem ID editorial nem caminho de cópia.
            keys=tuple(k for k in rr[0] if k not in ('id','arquivo'))
            u=len({tuple(x[k] for k in keys) for x in rr})
            s=len({(x['uf'],x['municipio_tse'],x['zona'],x['secao']) for x in rr})
            l=next(x for x in lots if x['lote']==q['uf']+'2')
            require(len(rr)==num(l['A_brutos']) and u==num(l['A_unicos']) and s==num(l['A_secoes']),'Recontagem referência '+q['uf'])
            total+=len(rr);unique+=u;sections+=s
    require((total,unique,sections)==(531987,531983,497702),'Inventário')
    if reconstruct:
        dest=Path(reconstruct).resolve()
        require(not dest.exists(),'Destino já existe; não sobrescrito')
        dest.write_bytes(payload)
        print('Referência reconstituída:',dest)
    print('Inventário recontado dos CSV: ',total,unique,sections)
    h=rows(D/'R3_HORAS.csv')
    require(sum(num(q['n']) for q in h if q['turno']=='2' and q['tipo']=='A')==531983,'Horas')
    require(sum(num(q['n']) for q in h if q['turno']=='2' and q['tipo']=='A' and q['hora']=='07')==433361,'07h')
    op=rows(D/'R3_FASE_OPERACIONAL.csv')
    require(sum(num(q['n']) for q in op if q['turno']=='2' and q['tipo']=='A' and q['metrica']=='UNICOS')==531983,'Fases')
    with gzip.open(D/'N4_RECORTE_TECNICO_MR.csv.gz','rt',encoding='utf-8',newline='') as f:
        rec=list(csv.DictReader(f,delimiter=';'))
    require(len(rec)==20169 and all(q['unico']=='1' for q in rec),'Recorte')
    a=[q for q in rec if q['tipo']=='A' and q['turno']=='2']
    require(len({q['chave'] for q in a if q['fase_fragmento'] in ('ENTRE_VOTOS','DEPOIS_ULTIMO_VOTO')})==12651,'Recorte amplo')
    same=[q for q in a if q['fase_operacional']=='ENTRE_VOTOS_MESMA_SESSAO']
    require(len(same)==39 and all(q['origem']=='arquivado' for q in same) and all(q['recorte_estrito']=='0' for q in a),'Recorte estrito')
    print('Temporal: 20.169 eventos, 12.651 seções no recorte amplo, 39 históricos mesma sessão, 0 estritos')
    cases=rows(D/'N4_REVISAO_96.csv')
    normal=load(D/'N5_NORMALIZACAO_RESUMO.json')
    require(len(cases)==96 and normal['ajustes']==1072 and normal['bu_rdv_depois']=={'CONFERE':96} and normal['bu_bweb_cargos_comuns']==normal['rdv_bweb_cargos_comuns']=={'CONFERE':96},'Normalização')
    residual=rows(D/'N6_CATALOGO_8.csv')
    require(len(residual)==8 and sum(num(q['comparecimento_bweb']) for q in residual)==1831 and sum(num(q['computados_unicos']) for q in residual)==1725 and sum(num(q['diferenca']) for q in residual)==-106 and sum(num(q['mr_A_dia']) for q in residual)==10,'Residual')
    mr=rows(D/'N6_MR_CONTEXTO_OPERACIONAL.csv')
    require(Counter(q['fase_operacional'] for q in mr)==Counter({'SEM_VOTOS_NO_FRAGMENTO':5,'INICIO_ANTES_PRIMEIRO_VOTO':4,'APOS_ULTIMO_VOTO_SEM_ENCERRAMENTO_PREVIO':1}),'MR residual')
    print('96 casos; 8 diferenças residuais de mensagens; -106 registros, não votos')
    print('CONFERÊNCIA DA PUBLICAÇÃO: APROVADA. Não certifica a eleição nem reexecuta os dados brutos.')

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--reconstruir',metavar='ZIP',help='gravar o ZIP original de referência em arquivo novo')
    args=ap.parse_args();verify(args.reconstruir)
