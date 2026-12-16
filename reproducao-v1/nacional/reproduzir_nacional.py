#!/usr/bin/env python3
"""V7 nacional — Desenvolvimento Adilmar Chagas. Reprodução do recorte R1, não censo independente."""
import argparse, collections, csv, datetime as dt, hashlib, io, json, os, pathlib, platform, re, subprocess, sys, time, zipfile, zlib
import cryptography
from cryptography import x509
ROOT=pathlib.Path(__file__).resolve().parent
REPO=ROOT.parent.parent
sys.path[:0]=[str(ROOT.parent),str(ROOT.parent/"sete-casos"),str(ROOT.parent/"98-prioridades"),str(REPO/"consulta-r1")]
from verificar_piloto import load_ac,der,sha256
from reproduzir_sete import campo_hw,tlv,RangeReader
from reproduzir_98 import open_source,catalog_hash,inspect_hw,verify_sig
from VERIFICAR_BASE_V7 import main as verificar_base
CFG=json.loads((ROOT/"fontes.json").read_text())
TYPES={"VOTA":("bu.dat","rdv.dat","log.jez"),"SA":("busa.dat","rdv.dat","imgbusa.dat","logsa.jez")}
BATCH=100
LIMIT=12*1024*1024
def canon(x):return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(",",":")).encode()
def atomic(path,data):
    tmp=path.with_name(path.name+".tmp")
    with tmp.open("wb") as f:f.write(data);f.flush();os.fsync(f.fileno())
    os.replace(tmp,path)
def key(r):return (r["uf"],int(r["turno"]),int(r["municipio_tse"]),int(r["zona"]),int(r["secao"]))
def idof(k):return "_".join(map(str,k))
def read_base():
    p=REPO/"consulta-r1"/"V7_CANDIDATOS_DADOS.zip"
    if sha256(p.read_bytes())!=CFG["base_sha256"]:raise ValueError("Base R1 SHA256 divergente")
    qa=verificar_base(p)
    with zipfile.ZipFile(p) as z:
        def rows(n):
            with io.TextIOWrapper(z.open(n),encoding="utf-8-sig") as f:return list(csv.DictReader(f,delimiter=";"))
        rs=rows("AC_URNA_REGISTROS_199942.csv")
        pri={key(x):x["cert_not_before_utc"] for x in rows("AC_URNA_PRIORIDADES_98.csv")}
    groups=collections.defaultdict(list);seen=set()
    for x in rs:
        k=key(x)
        if k in seen:raise ValueError("Chave normalizada duplicada")
        seen.add(k);x["id"]=idof(k);x["chave"]=list(k);x["prioridade"]=pri.get(k)
        groups[idof(k[:2])].append(x)
    for g,total in CFG["totais"].items():
        vals=groups[g];cnt=collections.Counter(x["tipo_vsc"] for x in vals)
        if (cnt["VOTA"],cnt["SA"],len(vals))!=(total["vota"],total["sa"],total["total"]):raise ValueError("Grupo divergente: "+g)
        vals.sort(key=lambda x:x["id"])
    return groups,qa

def suffix_key(case):
    uf,t,m,z,s=case["chave"]
    return f"{uf.lower()}{m:05d}{z:04d}{s:04d}-{case['tipo_vsc'].lower()}.vsc"

def extract_hw_cert(data,ac):
    off,blob=campo_hw(data)
    tag,_,end=tlv(blob,0,len(blob))
    if tag!=48:raise ValueError("Certificado HW não é sequência")
    raw=blob[:end];leaf=x509.load_der_x509_certificate(raw)
    if der(leaf)!=raw:raise ValueError("DER reserializado difere")
    leaf.verify_directly_issued_by(ac)
    return blob,raw,leaf

def representation_ok(blob,raw,expected):
    extra=blob[len(raw):]
    field=sha256(blob); dh=sha256(raw)
    # Sufixos são observados, não normalizados livremente.
    # Campo histórico tem de coincidir quando há bytes adicionais.
    return {"sha256_campo_original":field,"sha256_der_delimitado":dh,
            "bytes_campo_original":len(blob),"bytes_der":len(raw),
            "sufixo_hex":extra.hex(),"hash_historico_confere":field==expected,
            "sufixo_controlado":extra in (b"",b"\x00",b"\x00\x00") and field==expected}

def read_member(z,i):
    if i.file_size>LIMIT:raise ValueError("Membro acima do limite")
    data=z.read(i)
    return data,{"nome":pathlib.PurePosixPath(i.filename).name.lower(),"bytes":len(data),"crc32":f"{zlib.crc32(data)&0xffffffff:08x}","sha256":sha256(data),"sha512":hashlib.sha512(data).hexdigest()}

def unique(idx,name):
    xs=idx.get(name,[])
    if len(xs)!=1:raise ValueError(f"Membro {name}: {len(xs)} ocorrências")
    return xs[0]

def check_case(case,z,idx,ac,source):
    suffix=suffix_key(case)
    vname=f"o{3220 if case['chave'][1]==1 else 3221:05d}"+suffix
    data,vsc=read_member(z,unique(idx,vname))
    base={"id":case["id"],"chave":case["chave"],"tipo":case["tipo_vsc"],"fonte":source,
          "vsc":vsc,"vsc_sha256_esperado":case["vsc_sha256"],"cert_sha256_legado":case["cert_sha256_legado"]}
    checks={"vsc_sha256":vsc["sha256"]==case["vsc_sha256"]}
    if not checks["vsc_sha256"]:
        return {**base,"controles":checks,"status":"DIVERGENCIA"}
    blob,raw,leaf=extract_hw_cert(data,ac)
    rep=representation_ok(blob,raw,case["cert_sha256_legado"])
    day=dt.datetime(2026,10,4 if case["chave"][1]==1 else 25,tzinfo=dt.timezone.utc)
    nb=leaf.not_valid_before_utc;na=leaf.not_valid_after_utc
    posterior=nb>ac.not_valid_after_utc
    checks.update(cert_hash_historico=rep["hash_historico_confere"],sufixo_controlado=rep["sufixo_controlado"],elo_x509=True,
      algoritmo_elo=leaf.signature_algorithm_oid.dotted_string=="1.2.840.10045.4.3.4",
      ac_expirada=day>ac.not_valid_after_utc,folha_vigente=nb<=day<=na,
      prioridade=(posterior==bool(case["prioridade"]) and (not posterior or nb.isoformat()==case["prioridade"])))
    pk,named,hw=inspect_hw(data,leaf);checks.update(hw)
    contents={};prefix=vname.rsplit("-",1)[0]
    for typ in TYPES[case["tipo_vsc"]]:
        name=prefix+"-"+typ
        if name not in named:raise ValueError("Arquivo não inscrito no bloco HW: "+typ)
        b,meas=read_member(z,unique(idx,name))
        _,digest,sig=named[name]
        checks[typ+"_hash_inscrito"]=hashlib.sha512(b).digest()==digest
        checks[typ+"_assinatura_hw"]=verify_sig(pk,digest,sig)
        contents[typ]=meas
    return {**base,"representacao":rep,"serial":leaf.serial_number,"not_before":nb.isoformat(),"not_after":na.isoformat(),
            "posterior":posterior,"quantidade_inscrita":len(named),"arquivos":contents,"controles":checks,
            "status":"REPRODUZIDO_NO_ESCOPO" if all(checks.values()) else "DIVERGENCIA"}

def engine_hash():
    names=[ROOT/"reproduzir_nacional.py",ROOT/"fontes.json",ROOT.parent/"verificar_piloto.py",
           ROOT.parent/"sete-casos"/"reproduzir_sete.py",ROOT.parent/"98-prioridades"/"reproduzir_98.py",
           REPO/"consulta-r1"/"VERIFICAR_BASE_V7.py"]
    return sha256(canon({p.name:sha256(p.read_bytes()) for p in names}))

def envelope(path,binding,ids):
    obj=json.loads(path.read_text())
    p=obj["payload"]
    if obj["sha256"]!=sha256(canon(p)) or p["binding"]!=binding or [r["id"] for r in p["resultados"]]!=ids:
        raise ValueError("Checkpoint incompatível: "+path.name)
    return p

def chunks(vals):
    for n in range(0,len(vals),BATCH):yield n//BATCH,vals[n:n+BATCH]

def binding_for(g,engine):return {"grupo":g,"engine_sha256":engine,"base_sha256":CFG["base_sha256"],"ac_der_sha256":CFG["ac_der_sha256"],"catalogo_sha256":CFG["fontes"][g]["catalogo_sha256"]}

def latest(folder,n,binding,ids):
    files=sorted(folder.glob(f"{n:05d}_*.json"))
    if not files:return None,None
    p=files[-1]
    return p,envelope(p,binding,ids)

def write_batch(folder,n,binding,res):
    payload={"binding":binding,"data_utc":dt.datetime.now(dt.timezone.utc).isoformat(),"resultados":res}
    obj={"payload":payload,"sha256":sha256(canon(payload))}
    name=f"{n:05d}_{time.time_ns()}_{obj['sha256'][:12]}.json"
    path=folder/name
    atomic(path,canon(obj)+b"\n")
    return path

def run_group(g,vals,root,local,ac,engine):
    folder=root/g;folder.mkdir(parents=True,exist_ok=True)
    bind=binding_for(g,engine)
    todo=[]
    for n,rs in chunks(vals):
        _,p=latest(folder,n,bind,[x["id"] for x in rs])
        if p and all(x["status"]=="REPRODUZIDO_NO_ESCOPO" for x in p["resultados"]):continue
        todo.append((n,rs))
    if not todo:print(g,"já completo",flush=True);return
    reader=None
    try:
        reader,source=open_source(CFG["fontes"][g],local)
        with zipfile.ZipFile(reader) as z:
            actual=catalog_hash(z)
            if actual!=bind["catalogo_sha256"]:raise ValueError("Catálogo ZIP divergente: "+actual)
            source.update(grupo=g,catalogo_sha256=actual,catalogo_confere=True)
            idx=collections.defaultdict(list)
            for i in z.infolist():idx[pathlib.PurePosixPath(i.filename).name.lower()].append(i)
            for n,rs in todo:
                res=[]
                for x in rs:
                    try:y=check_case(x,z,idx,ac,source)
                    except Exception as e:y={"id":x["id"],"chave":x["chave"],"tipo":x["tipo_vsc"],"status":"NAO_CONCLUIDO","erro":f"{type(e).__name__}: {e}"}
                    res.append(y)
                write_batch(folder,n,bind,res)
                print(g,f"lote {n+1} / {(len(vals)+BATCH-1)//BATCH}",dict(collections.Counter(x["status"] for x in res)),flush=True)
    except Exception as e:
        print(g,"FONTE NÃO CONCLUÍDA",type(e).__name__,str(e),flush=True)
        atomic(folder/("ERRO_"+str(time.time_ns())+".txt"),str(e).encode())
    finally:
        if isinstance(reader,RangeReader):reader.close()

def consolidate(groups,root,engine,selected):
    stats=collections.Counter();st=collections.Counter();suffixes=collections.Counter();certs=set();ders=set();details={};used=[]
    for g in selected:
        vals=groups[g];counts=collections.Counter();folder=root/g
        if not vals:continue
        bind=binding_for(g,engine)
        for n,rs in chunks(vals):
            p,payload=latest(folder,n,bind,[x["id"] for x in rs])
            if not payload:continue
            used.append(p)
            for y in payload["resultados"]:
                counts[y["status"]]+=1;st[y["status"]]+=1
                cc=y.get("controles",{});stats["controles_aprovados"]+=sum(cc.values())
                stats["controles_executados"]+=len(cc)
                stats["elos_x509"]+=cc.get("elo_x509",False)
                stats["blocos_hw"]+=cc.get("digest_bloco",False) and cc.get("assinatura_bloco",False)
                stats["assinaturas_arquivos"]+=sum(v for k,v in cc.items() if k.endswith("_assinatura_hw"))
                stats["hashes_inscritos"]+=sum(v for k,v in cc.items() if k.endswith("_hash_inscrito"))
                if "representacao" in y:
                    rep=y["representacao"];suffixes[rep["sufixo_hex"] or "SEM_BYTES"]+=1
                    certs.add(y["cert_sha256_legado"]);ders.add(rep["sha256_der_delimitado"])
                stats["prioridades_posteriores"]+=bool(y.get("posterior"))
        details[g]={"esperados":len(vals),**dict(counts),"a_processar":len(vals)-sum(counts.values())}
    expected=sum(len(groups[g]) for g in selected)
    nfiles=sum(len(TYPES[x["tipo_vsc"]]) for g in selected for x in groups[g])
    return {"schema":CFG["schema"],"data_utc":dt.datetime.now(dt.timezone.utc).isoformat(),"python":platform.python_version(),
      "cryptography":cryptography.__version__,"engine_sha256":engine,"base_sha256":CFG["base_sha256"],"ac_der_sha256":CFG["ac_der_sha256"],
      "universo":199942,"grupos_selecionados":selected,"esperados":expected,"reproduzidos":st["REPRODUZIDO_NO_ESCOPO"],
      "divergencias":st["DIVERGENCIA"],"nao_concluidos":st["NAO_CONCLUIDO"],"a_processar":expected-sum(st.values()),
      "controles_previstos":10*expected+2*nfiles,"assinaturas_previstas":nfiles,**dict(stats),
      "hashes_legados_distintos_observados":len(certs),"der_distintos_observados":len(ders),"sufixos":dict(suffixes),"grupos":details,
      "reproducao_recorte_completa":expected==199942 and st["REPRODUZIDO_NO_ESCOPO"]==199942,
      "homologacao_integral":False,"limites":["recorte R1, não rastreio de todos os VSCs nacionais","cadeia superior e revogação histórica","SW/CEPESC","SHA integral dos ZIPs","validade dos votos","conteúdos não incluídos no escopo (HASH.DAT, MR.VER e outros)","notBefore não prova emissão ou instalação","assinaturas HW verificadas segundo método do projeto"]},used

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out",required=True,type=pathlib.Path);p.add_argument("--local",type=pathlib.Path)
    p.add_argument("--grupo",action="append");p.add_argument("--todos",action="store_true");p.add_argument("--so-consolidar",action="store_true")
    a=p.parse_args()
    groups,qa=read_base();print("BASE R1:",qa["status"],qa["registros"],flush=True)
    _,ac=load_ac(ROOT.parent/"sete-casos"/"referencias"/"acurna.pem")
    if sha256(der(ac))!=CFG["ac_der_sha256"]:raise ValueError("AC divergente")
    engine=engine_hash();root=a.out/engine[:16];root.mkdir(parents=True,exist_ok=True)
    selected=sorted(CFG["fontes"]) if a.todos else sorted(set(a.grupo or ["TO_1","TO_2"]))
    if not set(selected)<=set(CFG["fontes"]):raise ValueError("Grupo sem ocorrência ou inválido")
    if not a.so_consolidar:
        for g in selected:run_group(g,groups[g],root,a.local,ac,engine)
    res,used=consolidate(groups,root,engine,selected)
    res["commit_executado"]=subprocess.check_output(["git","rev-parse","HEAD"],cwd=REPO,text=True).strip()
    folder=root/("EXPORT_"+str(time.time_ns()));folder.mkdir()
    atomic(folder/"RESUMO.json",json.dumps(res,ensure_ascii=False,indent=2).encode()+b"\n")
    # O ZIP exporta os checkpoints efetivamente consolidados, sem brutos eleitorais.
    atomic(folder/"COMMIT_EXECUTADO.txt",(res["commit_executado"]+"\n").encode())
    with zipfile.ZipFile(folder/"RESULTADOS.zip","w",compression=zipfile.ZIP_DEFLATED) as z:
        z.write(folder/"RESUMO.json","RESUMO.json")
        z.write(folder/"COMMIT_EXECUTADO.txt","COMMIT_EXECUTADO.txt")
        hashes=[sha256((folder/f).read_bytes())+"  "+f for f in ("RESUMO.json","COMMIT_EXECUTADO.txt")]
        for f in used:
            n=str(f.relative_to(root));z.write(f,n);hashes.append(sha256(f.read_bytes())+"  "+n)
        z.writestr("SHA256SUMS.txt","\n".join(hashes)+"\n")
    print(json.dumps(res,ensure_ascii=False,indent=2));print("ZIP:",folder/"RESULTADOS.zip",flush=True)
    return 0 if res["reproduzidos"]==res["esperados"] else 1
if __name__=="__main__":sys.exit(main())
