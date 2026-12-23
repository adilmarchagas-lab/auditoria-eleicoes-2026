#!/usr/bin/env python3
"""Recontagem derivada V7 18N.19: entradas 18N15 por lote e tabelas R3, sem nova leitura LOG.JEZ."""
import csv, gzip, hashlib, json, zipfile, io, sys, collections
from pathlib import Path
from contextlib import ExitStack
src=Path(sys.argv[1]); archive=Path(sys.argv[2]); out=Path(sys.argv[3]); out.mkdir(parents=True,exist_ok=True)
def sha(path): return hashlib.file_digest(path.open('rb'),'sha256').hexdigest()
def read(p):
    with gzip.open(p,'rt',encoding='utf-8-sig',newline='') as f: yield from csv.DictReader(f,delimiter=';')
def writer(p,fields,stack):
    p.parent.mkdir(parents=True,exist_ok=True)
    f=stack.enter_context(p.open('w',encoding='utf-8-sig',newline='')); w=csv.DictWriter(f,fieldnames=fields,delimiter=';',lineterminator='\n'); w.writeheader(); return w
assert sha(archive)=='21a68c1670586d5487cabac71525e266cd37e255026c13c72cbde0ebc6a3b810'
with zipfile.ZipFile(archive) as z:
    assert z.testzip() is None
    pins=json.loads(z.read('R3_FECHAMENTOS.json')); nations=json.loads(z.read('RESUMO_NACIONAL.json'))
    assert nations['status']=='COMPLETO' and nations['lotes_completos']==56
    for f in ['LITERAIS_UNICOS.csv','LITERAIS_ESCOPO.csv']:
        (out/f).write_bytes(z.read(f))
    (out/'RESUMO_18N15.json').write_bytes(z.read('RESUMO_NACIONAL.json'))
    (out/'R3_FECHAMENTOS.json').write_bytes(z.read('R3_FECHAMENTOS.json'))
coverage={r['lote']:r for r in nations['por_lote']}
bfile=Path(sys.argv[4]); assert sha(bfile)=='bce90efb2511938ba290124990ac6af1b0d67b3efcfc1dbc5728750ea975a594'
with bfile.open(encoding='utf-8-sig') as f:
    bmap={(r['uf'],r['secao_turno']):(int(r['entre_turnos']),int(r['dia_2t']),int(r['total'])) for r in csv.DictReader(f,delimiter=';')}
assert len(bmap)==664 and sum(x[0] for x in bmap.values())==466 and sum(x[1] for x in bmap.values())==210
bm_seen=set()
fields='uf turno municipio_tse zona secao chave urna_bweb modelo A_entre_principal A_dia2_principal A_principal B_principal B_entre_principal B_dia2_principal total_principal recorrente_principal ambos_principal total_dia2_principal recorrente_dia2_principal ambos_dia2_principal A_dia2_log B_dia2_log total_dia2_log recorrente_dia2_log ambos_dia2_log vinculo_log log_bweb sha256_jez sha256_logd'.split()
stats=[]; all_urnas=set(); all_chaves=set(); duplicidades=[]; link=collections.Counter(); distro=collections.Counter(); distro_day=collections.Counter(); high=[]; high_day=[]; ab=[]; ab_day=[]; bmulti=[]; high_pday=[]; ab_pday=[]; rever=[]; proof=[]; model=collections.Counter()
def sortkey(r):return (-r['total_principal'],-r['B_principal'],r['uf'],r['municipio_tse'],r['zona'],r['secao'])
def daykey(r):return (-r['total_dia2_log'],-r['B_dia2_log'],r['uf'],r['municipio_tse'],r['zona'],r['secao'])
with ExitStack() as s:
    master=writer(out/'UNIVERSO_2T.csv',fields,s)
    for lot in sorted(k for k in coverage if k.endswith('2')):
        uf=lot[:2]; p=src/(lot+'.csv.gz'); q=src/(lot+'.r3.csv.gz'); seal=src/(lot+'.sel')
        b=seal.read_bytes(); raw=gzip.decompress(b[32:]); assert hashlib.sha256(raw).digest()==b[:32]
        x=json.loads(raw); hp,hq=sha(p),sha(q)
        assert x['lote']==lot and x['status']=='COMPLETO' and x['sha256_secoes_produto']==hp and x['tabela_sha256']==hq==pins[lot]['arquivos']['SECOES.csv.gz']
        assert x['codigo_sha256']==nations['codigo_sha256']
        ref={}
        for r in read(q):
            if r['leitura']=='LIDO':
                assert r['chave'] not in ref
                ref[r['chave']]=r
        ct=collections.Counter(); seen=set()
        with ExitStack() as fs:
            shortfields=[k for k in fields if k not in ('sha256_jez','sha256_logd')]
            w=writer(out/'RECORRENTES_POR_UF'/(uf+'.csv'),shortfields,fs)
            for y in read(p):
                key=y['chave']; assert key not in seen and key in ref; seen.add(key)
                r=ref[key]; assert y['sha256_jez']==r['sha256_jez'] and int(y['A_dia'])==int(r['a']) and int(y['B_dia'])==int(r['b'])
                assert r['uf']==uf and r['turno']=='2'
                assert key not in all_chaves; all_chaves.add(key)
                urna=r['urna_bweb']
                if urna in all_urnas: duplicidades.append((urna,key))
                all_urnas.add(urna)
                link[(r['vinculo_log'],r['log_bweb'])]+=1
                ai,ad,a,b,d,e=[int(y[k]) for k in ('A_entre_principal','A_dia2_principal','A_entre_dia2_principal','B_principal','A_dia','B_dia')]
                assert a==ai+ad
                bi,bd,bt=bmap.get((uf,key),(0,0,0)); assert bt==b==bi+bd
                if b: bm_seen.add((uf,key))
                t=a+b; td=d+e; tp=ad+bd
                row={k:r[k] for k in ('uf','turno','municipio_tse','zona','secao','chave','urna_bweb','vinculo_log','log_bweb','sha256_jez')}
                row.update(modelo=y['modelos'],A_entre_principal=ai,A_dia2_principal=ad,A_principal=a,B_principal=b,B_entre_principal=bi,B_dia2_principal=bd,total_principal=t,recorrente_principal=int(t>=2),ambos_principal=int(a>0 and b>0),total_dia2_principal=tp,recorrente_dia2_principal=int(tp>=2),ambos_dia2_principal=int(ad>0 and bd>0),A_dia2_log=d,B_dia2_log=e,total_dia2_log=td,recorrente_dia2_log=int(td>=2),ambos_dia2_log=int(d>0 and e>0),sha256_logd=y['sha256_logd'])
                master.writerow(row)
                ct.update(dict(lidas=1, A_entre=ai,A_dia2=ad,A=a,B=b,B_entre=bi,B_dia2=bd,total=t,principal_dia_total=tp,principal_dia_recorrentes=int(tp>=2),principal_dia_ambos=int(ad>0 and bd>0),principal_dia_alto10=int(tp>=10),principal_dia_alto15=int(tp>=15),principal_dia_alto20=int(tp>=20),principal_dia_zero=int(tp==0),principal_dia_um=int(tp==1),zero=int(t==0),um=int(t==1),recorrentes=int(t>=2),eventos_recorrentes=t if t>=2 else 0,ambos=int(a>0 and b>0),B_positivo=int(b>0),B_2mais=int(b>=2),alto10=int(t>=10),alto15=int(t>=15),alto20=int(t>=20),dia_A=d,dia_B=e,dia_total=td,dia_recorrentes=int(td>=2),dia_ambos=int(d>0 and e>0),dia_alto10=int(td>=10),dia_alto15=int(td>=15),dia_alto20=int(td>=20),dia_zero=int(td==0),dia_um=int(td==1)))
                ct['principal_dia_maximo']=max(ct['principal_dia_maximo'],tp); ct['maximo']=max(ct['maximo'],t); ct['dia_maximo']=max(ct['dia_maximo'],td)
                distro[t]+=1; distro_day[td]+=1; model[y['modelos']]+=1
                if t>=2:w.writerow({k:row[k] for k in shortfields})
                if t>=10:high.append(row)
                if td>=10:high_day.append(row)
                if a>0 and b>0:ab.append(row)
                if d>0 and e>0:ab_day.append(row)
                if b>=2:bmulti.append(row)
                if tp>=10:high_pday.append(row)
                if ad>0 and bd>0:ab_pday.append(row)
                if r['log_bweb']!='CONFERE':rever.append(row)
        assert len(seen)==len(ref)==x['lidas']==x['esperadas']==coverage[lot]['lidas']==ct['lidas']
        assert x['A_dia']==ct['dia_A'] and x['B_dia']==ct['dia_B']
        stats.append(dict(uf=uf,**ct))
        proof.append(dict(lote=lot,registros=ct['lidas'],sel_sha256=sha(seal),produto_18n15_sha256=hp,r3_secoes_sha256=hq,conferencia='CONFERE'))
        print(lot,ct['lidas'],ct['recorrentes'],ct['ambos'],flush=True)
assert bm_seen==set(bmap)
assert not duplicidades,duplicidades[:10]
assert len(all_urnas)==len(all_chaves)==499178
total={k:(max(r[k] for r in stats) if k in ('maximo','dia_maximo','principal_dia_maximo') else sum(r[k] for r in stats)) for k in stats[0] if k!='uf'}
assert total['A']==1622680 and total['B']==676 and total['dia_A']==531983 and total['dia_B']==212
assert total['recorrentes']==496844
with ExitStack() as s:
    for name,rows in [('CONSOLIDADO_UF.csv',stats+[dict(uf='TOTAL',**total)]),('MANIFESTO_ENTRADAS.csv',proof),('DISTRIBUICAO_PRINCIPAL.csv',[{'ocorrencias':k,'secoes':v} for k,v in sorted(distro.items())]),('DISTRIBUICAO_DIA2_LOG.csv',[{'ocorrencias':k,'secoes':v} for k,v in sorted(distro_day.items())])]:
        w=writer(out/name,list(rows[0]),s);w.writerows(rows)
    for name,rows in [('ALTA_RECORRENCIA_10MAIS.csv',sorted(high,key=sortkey)),('AMBOS_A_B_PRINCIPAL.csv',sorted(ab,key=lambda r:(r['uf'],r['municipio_tse'],r['zona'],r['secao']))),('B_2MAIS_PRINCIPAL.csv',sorted(bmulti,key=lambda r:(-r['B_principal'],*sortkey(r)))),('ALTA_RECORRENCIA_DIA2_LOG_10MAIS.csv',sorted(high_day,key=daykey)),('AMBOS_A_B_DIA2_LOG.csv',sorted(ab_day,key=daykey)),('ALTA_RECORRENCIA_DIA2_PRINCIPAL_10MAIS.csv',sorted(high_pday,key=lambda r:(-r['total_dia2_principal'],r['uf'],r['chave']))),('AMBOS_A_B_DIA2_PRINCIPAL.csv',sorted(ab_pday,key=lambda r:(r['uf'],r['chave']))),('RESSALVAS_LOG_BWEB.csv',rever)]:
        w=writer(out/name,fields,s);w.writerows(rows)
summary=dict(total=total,ufs=stats,distribuicao=dict(sorted(distro.items())),distribuicao_dia2_log=dict(sorted(distro_day.items())),vinculos=[dict(vinculo=k[0],log_bweb=k[1],quantidade=v) for k,v in link.items()],modelos=dict(model),identificadores_distintos=len(all_urnas),chaves_distintas=len(all_chaves),fonte_zip_sha256=sha(archive),primeiro_turno_lidas=sum(v['lidas'] for k,v in coverage.items() if k.endswith('1')))
(out/'RESUMO_RECONTAGEM.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2),'utf-8')
print(json.dumps(total,ensure_ascii=False)); print(summary['vinculos']); print('modelos',model)
