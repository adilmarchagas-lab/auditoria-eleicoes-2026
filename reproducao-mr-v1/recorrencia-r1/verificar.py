#!/usr/bin/env python3
"""OIE 18N.19 R1: reconstruir o ZIP original e verificar a recontagem publicada."""
import argparse, collections, csv, hashlib, io, json, re, tempfile, zipfile
from contextlib import ExitStack
from pathlib import Path

ROOT = Path(__file__).resolve().parent
EXPECTED = "a8a0a6051068f6c403227947f08bdd62c02f66d85e29e2f1b9d9903499e55dd2"
SIZE = 50740018
UFS = "AC AL AM AP BA CE DF ES GO MA MG MS MT PA PB PE PI PR RJ RN RO RR RS SC SE SP TO ZZ".split()
EXPECTED_TOTAL = dict(lidas=499178, recorrentes=496844, A=1622680, B=676, total=1623356, ambos=664, B_2mais=11, alto10=145, alto15=14, alto20=3, principal_dia_total=525824, principal_dia_recorrentes=21884, principal_dia_ambos=210, principal_dia_alto10=33, dia_total=532195, dia_recorrentes=23554, dia_ambos=212, dia_alto10=101)
def require(cond, msg):
    if not cond: raise ValueError(msg)
def sha(p):
    h=hashlib.sha256()
    with p.open("rb") as f:
        for chunk in iter(lambda:f.read(1024*1024),b""): h.update(chunk)
    return h.hexdigest()
def stream_hash(f):
    h=hashlib.sha256()
    for chunk in iter(lambda:f.read(1024*1024),b""): h.update(chunk)
    return h.hexdigest()
def reconstruct(out):
    m=json.loads((ROOT/"PARTES.json").read_text())
    require(m["sha256"]==EXPECTED and m["bytes"]==SIZE,"Manifesto de partes divergente")
    require(len(m["partes"])==25,"Quantidade de partes divergente")
    h=hashlib.sha256(); total=0
    with out.open("wb") as dst:
        for i,p in enumerate(m["partes"]):
            require(p["arquivo"]==f"partes/acervo.zip.part-{i:02}","Ordem de partes divergente")
            data=(ROOT/p["arquivo"]).read_bytes()
            require(len(data)==p["bytes"] and hashlib.sha256(data).hexdigest()==p["sha256"],"Parte divergente: "+p["arquivo"])
            dst.write(data); h.update(data); total+=len(data)
    require(total==SIZE and h.hexdigest()==EXPECTED,"ZIP integral divergente")
def reader(z,name,stack):
    return csv.DictReader(stack.enter_context(io.TextIOWrapper(z.open(name),encoding="utf-8-sig",newline="")),delimiter=";")
def verify(path):
    require(path.stat().st_size==SIZE and sha(path)==EXPECTED,"SHA-256 ou tamanho do ZIP divergente")
    with zipfile.ZipFile(path) as z, ExitStack() as stack:
        names=z.namelist()
        require(len(names)==52 and len(set(names))==52 and z.testzip() is None,"ZIP/CRC inválido")
        manifest={}
        for line in z.read("SHA256SUMS.txt").decode().splitlines():
            h,name=line.split("  ",1); require(name not in manifest,"Hash duplicado"); manifest[name]=h
        require(set(manifest)==set(names)-{"SHA256SUMS.txt"},"Manifesto interno não cobre a totalidade")
        for name,h in manifest.items():
            with z.open(name) as f: require(stream_hash(f)==h,"Hash interno divergente: "+name)
        # Conferência das cópias públicas de consulta contra os bytes do ZIP.
        for p in (ROOT/"dados").glob("*"):
            if p.is_file(): require(p.name in manifest and sha(p)==manifest[p.name],"Cópia pública divergente: "+p.name)
        report=ROOT/"OIE_V7_18N19_RELATORIO_RECORRENCIA_MR_R1.pdf"
        require(sha(report)==manifest[report.name],"PDF publicado divergente")
        ufs={u:reader(z,f"RECORRENTES_POR_UF/{u}.csv",stack) for u in UFS}
        predicates={
            "ALTA_RECORRENCIA_10MAIS.csv":lambda a,b,t,ad,bd,dp,d,e,dl,r:t>=10,
            "ALTA_RECORRENCIA_DIA2_PRINCIPAL_10MAIS.csv":lambda a,b,t,ad,bd,dp,d,e,dl,r:dp>=10,
            "ALTA_RECORRENCIA_DIA2_LOG_10MAIS.csv":lambda a,b,t,ad,bd,dp,d,e,dl,r:dl>=10,
            "AMBOS_A_B_PRINCIPAL.csv":lambda a,b,t,ad,bd,dp,d,e,dl,r:a>0 and b>0,
            "AMBOS_A_B_DIA2_PRINCIPAL.csv":lambda a,b,t,ad,bd,dp,d,e,dl,r:ad>0 and bd>0,
            "AMBOS_A_B_DIA2_LOG.csv":lambda a,b,t,ad,bd,dp,d,e,dl,r:d>0 and e>0,
            "B_2MAIS_PRINCIPAL.csv":lambda a,b,t,ad,bd,dp,d,e,dl,r:b>=2,
            "RESSALVAS_LOG_BWEB.csv":lambda a,b,t,ad,bd,dp,d,e,dl,r:r["log_bweb"]!="CONFERE"}
        lists={}
        for name in predicates:
            rr=list(reader(z,name,stack)); lists[name]={r["chave"]:r for r in rr}
            require(len(rr)==len(lists[name]),"Chaves repetidas em "+name)
        totals={u:collections.Counter() for u in UFS}; distribution=collections.Counter(); daydist=collections.Counter(); ids=set(); keys=set()
        for r in reader(z,"UNIVERSO_2T.csv",stack):
            uf=r["uf"]; key=r["chave"]; urn=r["urna_bweb"]
            require(uf in totals and r["turno"]=="2" and key==r["municipio_tse"]+r["zona"]+r["secao"],"Identificação eleitoral divergente")
            require(key not in keys and urn not in ids,"Duplicidade de seção ou ID BWEB")
            require(r["vinculo_log"]=="True" and re.fullmatch(r"[0-9a-f]{64}",r["sha256_jez"]) is not None and re.fullmatch(r"[0-9a-f]{64}",r["sha256_logd"]) is not None,"Vínculo/hash inválido")
            keys.add(key); ids.add(urn)
            ai,ad,a,bi,bd,b,t,dp,d,e,dl=(int(r[k]) for k in ("A_entre_principal","A_dia2_principal","A_principal","B_entre_principal","B_dia2_principal","B_principal","total_principal","total_dia2_principal","A_dia2_log","B_dia2_log","total_dia2_log"))
            require(min(ai,ad,a,bi,bd,b,t,dp,d,e,dl)>=0 and ai+ad==a and bi+bd==b and a+b==t and ad+bd==dp and d+e==dl and d>=ad and e>=bd,"Contagem incoerente: "+key)
            checks={"recorrente_principal":t>=2,"ambos_principal":a>0 and b>0,"recorrente_dia2_principal":dp>=2,"ambos_dia2_principal":ad>0 and bd>0,"recorrente_dia2_log":dl>=2,"ambos_dia2_log":d>0 and e>0}
            require(all(int(r[k])==int(v) for k,v in checks.items()),"Flag de recorrência divergente "+key)
            if t>=2:
                state=next(ufs[uf],None)
                require(state is not None and state=={k:v for k,v in r.items() if k not in ("sha256_jez","sha256_logd")},"Anexo UF divergente "+key)
            for name,pred in predicates.items():
                if pred(a,b,t,ad,bd,dp,d,e,dl,r): require(lists[name].pop(key,None)==r,"Lista de destaque divergente "+name+" "+key)
            c=totals[uf]
            c.update(dict(lidas=1,A_entre=ai,A_dia2=ad,A=a,B=b,B_entre=bi,B_dia2=bd,total=t,principal_dia_total=dp,principal_dia_recorrentes=int(dp>=2),principal_dia_ambos=int(ad>0 and bd>0),principal_dia_alto10=int(dp>=10),principal_dia_alto15=int(dp>=15),principal_dia_alto20=int(dp>=20),principal_dia_zero=int(dp==0),principal_dia_um=int(dp==1),zero=int(t==0),um=int(t==1),recorrentes=int(t>=2),eventos_recorrentes=t if t>=2 else 0,ambos=int(a>0 and b>0),B_positivo=int(b>0),B_2mais=int(b>=2),alto10=int(t>=10),alto15=int(t>=15),alto20=int(t>=20),dia_A=d,dia_B=e,dia_total=dl,dia_recorrentes=int(dl>=2),dia_ambos=int(d>0 and e>0),dia_alto10=int(dl>=10),dia_alto15=int(dl>=15),dia_alto20=int(dl>=20),dia_zero=int(dl==0),dia_um=int(dl==1)))
            for k,v in [("principal_dia_maximo",dp),("maximo",t),("dia_maximo",dl)]:c[k]=max(c[k],v)
            distribution[t]+=1;daydist[dl]+=1
        require(all(next(v,None) is None for v in ufs.values()) and all(not x for x in lists.values()),"Registros excedentes nos anexos")
        cons=list(reader(z,"CONSOLIDADO_UF.csv",stack))
        require([r["uf"] for r in cons]==UFS+["TOTAL"],"UFs divergentes")
        total={k:max(totals[u][k] for u in UFS) if k.endswith("maximo") else sum(totals[u][k] for u in UFS) for k in totals[UFS[0]]}
        for r in cons:
            c=total if r["uf"]=="TOTAL" else totals[r["uf"]]
            require({k:int(v) for k,v in r.items() if k!="uf"}==c,"Consolidado divergente: "+r["uf"])
        for filename,c in [("DISTRIBUICAO_PRINCIPAL.csv",distribution),("DISTRIBUICAO_DIA2_LOG.csv",daydist)]:
            got={int(r["ocorrencias"]):int(r["secoes"]) for r in reader(z,filename,stack)}
            require(got==c,"Distribuição divergente: "+filename)
        require(all(total[k]==v for k,v in EXPECTED_TOTAL.items()),"Totais de referência divergentes")
        print("CONFERE — 52 arquivos, CRC e hashes internos; 28 anexos UF e todas as listas de destaque.")
        print(json.dumps(total,ensure_ascii=False,indent=2))
        print("Recontagem tabular; não reexecuta leitura primária de LOG.JEZ.")
def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--reconstruir",type=Path,metavar="ZIP",help="Reconstrói o ZIP original conferido em destino novo.")
    p.add_argument("--zip",type=Path,help="Confere ZIP já disponível.")
    a=p.parse_args()
    if a.zip and a.reconstruir:p.error("Selecione --zip ou --reconstruir")
    if a.zip:verify(a.zip)
    elif a.reconstruir:
        require(not a.reconstruir.exists(),"Destino já existe; não sobrescrito.")
        reconstruct(a.reconstruir);verify(a.reconstruir)
    else:
        with tempfile.TemporaryDirectory() as d:
            path=Path(d)/"acervo.zip";reconstruct(path);verify(path)
if __name__=="__main__":main()
