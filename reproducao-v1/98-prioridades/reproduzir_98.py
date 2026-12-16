#!/usr/bin/env python3
"""V7 — 98 prioridades, reprodução de fonte primária. Desenvolvimento Adilmar Chagas."""
import argparse, collections, datetime as dt, hashlib, json, pathlib, platform, re, sys, zipfile, zlib
import requests, cryptography
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import ec, utils
from cryptography.exceptions import InvalidSignature
ROOT=pathlib.Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT.parent))
sys.path.insert(0,str(ROOT.parent/"sete-casos"))
from verificar_piloto import load_ac,verify_link,der,sha256
from reproduzir_sete import RangeReader,tlv,filhos,campo_hw
FILES=("vota.vsc","bu.dat","rdv.dat","log.jez")
LIMIT=12*1024*1024

def seq(b,p=0,limit=None,tags=None):
    limit=len(b) if limit is None else limit
    out=filhos(b,p,limit)
    if tags is not None and [x[0] for x in out]!=tags: raise ValueError("Estrutura ASN.1 inesperada")
    return out

def value(b,node):
    return b[node[2]:node[3]]

def sig_parts(b,node):
    s=seq(b,node[1],node[3],[2,4,4])
    return int.from_bytes(value(b,s[0]),"big"),value(b,s[1]),value(b,s[2])

def canonical_sig(sig):
    if len(sig)==132:
        r,s=int.from_bytes(sig[:66],"big"),int.from_bytes(sig[66:],"big")
    else:
        tag,_,end=tlv(sig,0,len(sig))
        if tag!=48 or end!=len(sig):raise ValueError("ECDSA sequência incompleta")
        fields=seq(sig,tags=[2,2])
        r,s=(int.from_bytes(value(sig,x),"big",signed=True) for x in fields)
    if min(r,s)<=0:raise ValueError("ECDSA r/s inválidos")
    return utils.encode_dss_signature(r,s)

def verify_sig(pk,digest,sig):
    if len(digest)!=64:raise ValueError("Digest não SHA512")
    try:
        pk.verify(canonical_sig(sig),digest,ec.ECDSA(hashes.SHA512()))
        return True
    except InvalidSignature:return False

def inspect_hw(data,leaf):
    top=seq(data,tags=[48,48,48])
    hw=seq(data,top[1][1],top[1][3],[27,2,48,4,129])
    auto=seq(data,hw[2][1],hw[2][3],[48,48,48,48])
    ha=seq(data,auto[1][1],auto[1][3],[10])
    sa=seq(data,auto[2][1],auto[2][3],[10,2])
    if value(data,ha[0])!=b"\x04" or value(data,sa[0])!=b"\x02":raise ValueError("Algoritmo HW fora do escopo")
    pk=leaf.public_key()
    if not isinstance(pk,ec.EllipticCurvePublicKey) or not isinstance(pk.curve,ec.SECP521R1):raise ValueError("Chave HW fora de P521")
    size,digest,sig=sig_parts(data,auto[3])
    msg=value(data,hw[3])
    if tlv(msg,0,len(msg))[2]!=len(msg):raise ValueError("Conteúdo HW com bytes excedentes")
    root=seq(msg,tags=[48])[0]
    named={}
    for f in seq(msg,root[1],root[3]):
        if f[0]!=48:raise ValueError("Entrada de arquivo inválida")
        fields=seq(msg,f[1],f[3],[27,48])
        name=pathlib.PurePosixPath(value(msg,fields[0]).decode("ascii")).name.lower()
        if name in named:raise ValueError("Nome de arquivo repetido")
        named[name]=sig_parts(msg,fields[1])
    return pk,named,{"digest_bloco":hashlib.sha512(msg).digest()==digest,
        "assinatura_bloco":verify_sig(pk,digest,sig)}

def catalog_hash(z):
    h=hashlib.sha256()
    for i in z.infolist():
        if not i.is_dir():
            h.update(f"{i.filename}\t{i.file_size}\t{i.compress_size}\t{i.CRC}\t{i.header_offset}\n".encode())
    return h.hexdigest()

def open_source(spec,local):
    if local:
        path=local/pathlib.PurePosixPath(spec["url"]).name
        if path.is_file():return path,{"modo":"ZIP_LOCAL","origem_autenticada":False}
    with requests.get(spec["url"],headers={"Range":"bytes=0-0","Accept-Encoding":"identity"},stream=True,timeout=(25,180)) as resp:
        m=re.fullmatch(r"bytes 0-0/(\d+)",resp.headers.get("Content-Range",""))
        etag=resp.headers.get("ETag")
        if resp.status_code!=206 or not m or not etag or etag.startswith("W/"):raise IOError("Fonte sem Range estrito e ETag forte")
        if len(resp.raw.read(2))!=1:raise IOError("Sondagem Range incompleta")
        size=int(m[1])
    return RangeReader(spec["url"],size,etag),{"modo":"TSE_HTTP_RANGE","url":spec["url"],"etag_observado":etag,"zip_bytes":size,"sha_integral_zip":False}

# As cinco ocorrências de 2 bytes foram reextraídas do acervo histórico.
def sufixo_confere(case,representation,vsc_sha256,refs):
    ref=refs.get(case["id"])
    extra=representation["bytes_adicionais_hex"]
    if ref is None:
        return extra in ("","00")
    return (vsc_sha256==ref["vsc_sha256"]
            and case["cert_sha256_historico"]==ref["sha256_campo_original"]
            and all(representation[k]==ref[k] for k in (
                "sha256_campo_original","sha256_der_delimitado","bytes_campo_original",
                "bytes_der","bytes_adicionais_hex")))

def process(case,z,idx,ac,source):
    raw={}; measured={}; checks={}
    for typ in FILES:
        ref=case["arquivos"][typ]
        hits=idx.get(ref["nome"].lower(),[])
        if len(hits)!=1:raise ValueError(f"Membro {typ}: quantidade {len(hits)}")
        i=hits[0]
        if i.file_size>LIMIT:raise ValueError("Membro excede limite")
        b=z.read(i);raw[typ]=b
        m={"bytes":len(b),"crc32":f"{zlib.crc32(b)&0xffffffff:08x}","sha256":sha256(b),"sha512":hashlib.sha512(b).hexdigest()}
        measured[typ]=m
        for k,v in m.items():checks[typ+"_"+k]=v==ref[k]
    data=raw["vota.vsc"]
    off,cert_der,leaf=verify_link(data,ac)
    start,blob=campo_hw(data)
    if start!=off or not blob.startswith(cert_der):raise ValueError("Certificado não pertence ao campo HW")
    extra=blob[len(cert_der):]
    field_hash=sha256(blob); der_hash=sha256(cert_der)
    expected=case["cert_sha256_historico"]
    representation={"sha256_campo_original":field_hash,"sha256_der_delimitado":der_hash,
        "bytes_campo_original":len(blob),"bytes_der":len(cert_der),"bytes_adicionais_hex":extra.hex(),
        "referencia_historica":expected,
        "referencia_corresponde":"AMBOS" if field_hash==der_hash==expected else "CAMPO_ORIGINAL" if field_hash==expected else "DER_DELIMITADO" if der_hash==expected else "NENHUM"}
    refs=json.loads((ROOT/"diagnostico_der_5.json").read_text(encoding="utf-8"))["casos"]
    checks.update(cert_hash_historico=expected in (field_hash,der_hash),sufixo_controlado=sufixo_confere(case,representation,measured["vota.vsc"]["sha256"],refs),
        serial=leaf.serial_number==case["serial"],not_before=leaf.not_valid_before_utc.isoformat()==case["not_before"],
        not_after=leaf.not_valid_after_utc.isoformat()==case["not_after"],
        inicio_posterior_ac=leaf.not_valid_before_utc>ac.not_valid_after_utc,
        ac_expirada=dt.datetime(2026,10,4 if case["chave"][1]==1 else 25,tzinfo=dt.timezone.utc)>ac.not_valid_after_utc,
        folha_vigente=leaf.not_valid_before_utc<=dt.datetime(2026,10,4 if case["chave"][1]==1 else 25,tzinfo=dt.timezone.utc)<=leaf.not_valid_after_utc,
        elo_x509=True,algoritmo_elo=leaf.signature_algorithm_oid.dotted_string=="1.2.840.10045.4.3.4")
    pk,named,hw=inspect_hw(data,leaf)
    checks.update(hw)
    checks["quantidade_listada"]=len(named)==case["quantidade_arquivos_listados_vsc"]
    for typ in FILES[1:]:
        name=case["arquivos"][typ]["nome"].lower()
        if name not in named:raise ValueError("Arquivo ausente no HW: "+typ)
        size,digest,sig=named[name]
        checks[typ+"_hash_inscrito"]=hashlib.sha512(raw[typ]).digest()==digest
        checks[typ+"_assinatura_hw"]=verify_sig(pk,digest,sig)
    return {"id":case["id"],"chave":case["chave"],"fonte":source,"arquivos":measured,
        "representacao":representation,"serial":leaf.serial_number,"not_before":leaf.not_valid_before_utc.isoformat(),
        "not_after":leaf.not_valid_after_utc.isoformat(),"controles":checks,
        "status":"REPRODUZIDO_NO_ESCOPO" if all(checks.values()) else "DIVERGENCIA","homologacao_integral":False}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--out",required=True,type=pathlib.Path)
    p.add_argument("--local",type=pathlib.Path)
    p.add_argument("--grupo",action="append",help="Opcional UF_T, ex. AL_1. Sem filtro executa 98.")
    a=p.parse_args()
    cat=json.loads((ROOT/"catalogo.json").read_text())
    cases=cat["casos"]
    if len(cases)!=98 or len({x["id"] for x in cases})!=98:raise ValueError("Catálogo inválido")
    _,ac=load_ac(ROOT.parent/"sete-casos"/"referencias"/"acurna.pem")
    if sha256(der(ac))!=cat["ac_der_sha256"]:raise ValueError("AC DER divergente")
    groups=collections.defaultdict(list)
    for c in cases:groups["_".join(map(str,c["chave"][:2]))].append(c)
    if a.grupo and not set(a.grupo)<=set(groups):raise ValueError("Grupo inválido")
    a.out.mkdir(parents=True,exist_ok=False)
    results=[];sources=[]
    def save(res):
        results.append(res)
        (a.out/(res["id"]+".json")).write_text(json.dumps(res,indent=2,ensure_ascii=False)+"\n")
        print(res["id"],res["status"],res.get("erro",""),flush=True)
    for group,items in sorted(groups.items()):
        if a.grupo and group not in a.grupo:continue
        spec=cat["fontes"][group];reader=None
        try:
            reader,source=open_source(spec,a.local)
            with zipfile.ZipFile(reader) as z:
                actual=catalog_hash(z)
                source.update(grupo=group,catalogo_sha256=actual,catalogo_sha256_historico=spec["catalogo_sha256"])
                if actual!=spec["catalogo_sha256"]:raise ValueError("Catálogo ZIP diverge da referência histórica: "+actual)
                source["catalogo_confere"]=True
                idx=collections.defaultdict(list)
                wanted={v["nome"].lower() for c in items for v in c["arquivos"].values()}
                for i in z.infolist():
                    name=pathlib.PurePosixPath(i.filename).name.lower()
                    if name in wanted:idx[name].append(i)
                for case in items:
                    try:res=process(case,z,idx,ac,source.copy())
                    except Exception as e:res={"id":case["id"],"chave":case["chave"],"status":"NAO_CONCLUIDO","erro":f"{type(e).__name__}: {e}"}
                    save(res)
            source["status"]="CATALOGO_CONFERIDO"
            if isinstance(reader,RangeReader):source["bytes_transferidos"]=reader.downloaded
            sources.append(source)
        except Exception as e:
            sources.append({"grupo":group,"status":"NAO_CONCLUIDO","erro":f"{type(e).__name__}: {e}"})
            done={x["id"] for x in results}
            for case in items:
                if case["id"] not in done:save({"id":case["id"],"chave":case["chave"],"status":"NAO_CONCLUIDO","erro":f"{type(e).__name__}: {e}"})
        finally:
            if isinstance(reader,RangeReader):reader.close()
    checks=[x.get("controles",{}) for x in results]
    distinct=lambda key:len({x["representacao"][key] for x in results if "representacao" in x})
    summary={"schema":cat["schema"],"versao_verificador":"1.1","data_utc":dt.datetime.now(dt.timezone.utc).isoformat(),"python":platform.python_version(),"cryptography":cryptography.__version__,
      "catalogo_sha256":sha256((ROOT/"catalogo.json").read_bytes()),"ac_der_sha256":sha256(der(ac)),"ac_raiz_autenticada":False,
      "esperados":sum(len(v) for k,v in groups.items() if not a.grupo or k in a.grupo),"universo":98,
      "reproduzidos":sum(x["status"]=="REPRODUZIDO_NO_ESCOPO" for x in results),"divergencias":sum(x["status"]=="DIVERGENCIA" for x in results),
      "nao_concluidos":sum(x["status"]=="NAO_CONCLUIDO" for x in results),
      "controles_aprovados":sum(sum(c.values()) for c in checks),"controles_previstos":35*len(results),
      "elos_x509":sum(c.get("elo_x509",False) for c in checks),"blocos_hw":sum(c.get("assinatura_bloco",False) and c.get("digest_bloco",False) for c in checks),
      "assinaturas_arquivos":sum(c.get(t+"_assinatura_hw",False) for c in checks for t in FILES[1:]),
      "hashes_inscritos":sum(c.get(t+"_hash_inscrito",False) for c in checks for t in FILES[1:]),
      "certificados_historicos_distintos":distinct("referencia_historica"),"der_delimitados_distintos":distinct("sha256_der_delimitado"),
      "representacoes":dict(collections.Counter(x["representacao"]["referencia_corresponde"] for x in results if "representacao" in x)),
      "sufixos":dict(collections.Counter(x["representacao"]["bytes_adicionais_hex"] or "SEM_BYTES" for x in results if "representacao" in x)),
      "fontes":sources,"homologacao_integral":False,"limites":["cadeia superior","revogação histórica","SW/CEPESC","validade dos votos","SHA integral dos ZIPs","esquema HW independente não autenticado pelo TSE","notBefore não prova emissão nem instalação"],
      "resultados":results}
    (a.out/"RESUMO.json").write_text(json.dumps(summary,indent=2,ensure_ascii=False)+"\n")
    (a.out/"SHA256SUMS.txt").write_text("".join(sha256(f.read_bytes())+"  "+f.name+"\n" for f in sorted(a.out.glob("*.json"))))
    print(json.dumps({k:v for k,v in summary.items() if k not in ("fontes","resultados")},indent=2,ensure_ascii=False))
    return 0 if summary["reproduzidos"]==summary["esperados"] else 1
if __name__=="__main__":sys.exit(main())
