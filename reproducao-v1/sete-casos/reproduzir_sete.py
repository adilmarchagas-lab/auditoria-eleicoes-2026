#!/usr/bin/env python3
"""Reprodução dos sete casos históricos. Sem homologação integral.
Desenvolvimento Adilmar Chagas.
"""
import argparse, datetime as dt, hashlib, io, json, pathlib, platform, sys, zipfile
from collections import OrderedDict
import requests, cryptography
sys.path.insert(0,str(pathlib.Path(__file__).resolve().parent.parent))
from verificar_piloto import load_ac, verify_link, der, sha256

ROOT=pathlib.Path(__file__).resolve().parent
MAX_VSC=2*1024*1024
MIRROR="https://raw.githubusercontent.com/alissonlinneker/DataUrnas-BR/main/data/certificados/ac/acurna.pem"

class RangeReader(io.RawIOBase):
    """HTTP Range estrito; não aceita resposta 200 nem troca de ETag."""
    def __init__(self,url,size,etag,session=None,block=4*1024*1024):
        super().__init__()
        self.url,self.size,self.etag=url,int(size),etag
        self.session=session or requests.Session()
        self.block,self.pos,self.downloaded=block,0,0
        self.cache=OrderedDict()
    def readable(self): return True
    def seekable(self): return True
    def tell(self): return self.pos
    def seek(self,offset,whence=0):
        pos=(offset if whence==0 else self.pos+offset if whence==1 else self.size+offset if whence==2 else -1)
        if pos<0: raise ValueError("seek inválido")
        self.pos=pos
        return pos
    def get(self,i):
        if i in self.cache:
            self.cache.move_to_end(i)
            return self.cache[i]
        a=i*self.block; b=min(self.size,a+self.block)-1
        if a>b: return b""
        with self.session.get(self.url,headers={"Range":f"bytes={a}-{b}","If-Match":self.etag,"Accept-Encoding":"identity","User-Agent":"Mozilla/5.0 (Auditoria-Eleicoes-2026-V7-Reproducao)"},stream=True,timeout=(25,180)) as r:
            if r.status_code!=206 or r.headers.get("Content-Range")!=f"bytes {a}-{b}/{self.size}" or r.headers.get("ETag")!=self.etag:
                raise IOError(f"Range/ETag divergente: HTTP {r.status_code}; {r.headers.get('Content-Range')}; {r.headers.get('ETag')}")
            data=r.raw.read(b-a+2)
            if len(data)!=b-a+1: raise IOError("Range incompleto")
        self.downloaded+=len(data); self.cache[i]=data
        while len(self.cache)>8: self.cache.popitem(last=False)
        return data
    def read(self,n=-1):
        n=max(0,self.size-self.pos) if n<0 else min(n,max(0,self.size-self.pos))
        if n>128*1024*1024: raise IOError("Leitura superior a 128 MiB")
        out=bytearray()
        while n:
            block=self.get(self.pos//self.block); start=self.pos%self.block
            part=block[start:start+n]
            if not part: raise IOError("Leitura interrompida")
            out.extend(part); self.pos+=len(part); n-=len(part)
        return bytes(out)
    def close(self):
        if not self.closed: self.session.close()
        super().close()

def zip_member(z,case):
    hits=[i for i in z.infolist() if pathlib.PurePosixPath(i.filename).name.lower()==case["membro"].lower()]
    if len(hits)!=1: raise ValueError(f"Membro não único: {len(hits)}")
    if hits[0].file_size>MAX_VSC: raise ValueError("VSC excede limite")
    return z.read(hits[0]) # CRC do membro, não do ZIP integral

def read_source(case,local,remote):
    name=case["membro"]; spec=case["fonte_zip"]
    if local:
        p=local/name
        if p.is_file():
            if p.stat().st_size>MAX_VSC: raise ValueError("VSC excede limite")
            return p.read_bytes(),{"modo":"VSC_LOCAL","membro":name,"origem_autenticada":False}
        zpath=local/pathlib.PurePosixPath(spec["url"]).name
        if zpath.is_file():
            with zipfile.ZipFile(zpath) as z: data=zip_member(z,case)
            return data,{"modo":"ZIP_LOCAL","membro":name,"origem_autenticada":False,"crc_membro":True}
    if not remote: raise FileNotFoundError("VSC/ZIP local não localizado; modo remoto desativado")
    with RangeReader(**spec) as rr:
        with zipfile.ZipFile(rr) as z: data=zip_member(z,case)
        return data,{"modo":"TSE_HTTP_RANGE","url":spec["url"],"etag":spec["etag"],"zip_bytes":spec["size"],"bytes_transferidos":rr.downloaded,"crc_membro":True,"sha_integral_zip":False}

# A referência histórica inclui todo o campo [1], não necessariamente só DER.
def tlv(b,p,limit):
    if p+2>limit: raise ValueError("TLV truncado")
    tag=b[p]; n=b[p+1]; i=p+2
    if tag&31==31: raise ValueError("Tag longa fora do escopo")
    if n>=128:
        k=n&127
        if not 1<=k<=4 or i+k>limit: raise ValueError("Comprimento TLV inválido")
        n=int.from_bytes(b[i:i+k],"big"); i+=k
    if i+n>limit: raise ValueError("TLV excede o contêiner")
    return tag,i,i+n

def filhos(b,p,limit):
    tag,i,end=tlv(b,p,limit)
    if tag!=0x30: raise ValueError("SEQUENCE esperada")
    out=[]
    while i<end:
        t,a,z=tlv(b,i,end)
        out.append((t,i,a,z))
        i=z
    return out

def campo_hw(data):
    top=filhos(data,0,len(data))
    if len(top)!=3 or any(x[0]!=0x30 for x in top): raise ValueError("Estrutura VSC inesperada")
    hw=top[1]
    hits=[x for x in filhos(data,hw[1],hw[3]) if x[0]==0x81]
    if len(hits)!=1: raise ValueError("Campo certificadoDigital HW não único")
    _,_,a,z=hits[0]
    return a,data[a:z]

def conferir_representacao(data,off,raw,ref,historico):
    inicio,blob=campo_hw(data)
    if inicio!=off or not blob.startswith(raw): raise ValueError("DER não corresponde ao campo HW")
    tag,_,end=tlv(blob,0,len(blob))
    if tag!=0x30 or end!=len(raw): raise ValueError("Limite DER incompatível")
    extra=blob[end:]
    med={"sha256_campo_original":sha256(blob),"sha256_der_delimitado":sha256(raw),
         "bytes_campo_original":len(blob),"bytes_der":len(raw),"bytes_adicionais":len(extra),
         "bytes_adicionais_hex":extra.hex()}
    controls={"hash_campo_historico":med["sha256_campo_original"]==historico==ref["sha256_campo_original"],
              "hash_der_delimitado":med["sha256_der_delimitado"]==ref["sha256_der_delimitado"],
              "sufixo_exato":extra.hex()==ref["bytes_adicionais_hex"],
              "comprimentos":all(med[k]==ref[k] for k in ("bytes_campo_original","bytes_der") if k in ref)}
    med["subcontroles"]=controls
    return med,all(controls.values())

def run_case(case,cat,data,acbytes,ac,source):
    off,raw,leaf=verify_link(data,ac)
    refs=json.loads((ROOT/"reconciliacao_der.json").read_text(encoding="utf-8"))["casos"]
    representacao,ok_der=conferir_representacao(data,off,raw,refs[case["id"]],case["der_sha256"])
    day=dt.datetime(2026,10,4 if case["turno"]==1 else 25,tzinfo=dt.timezone.utc)
    measured={"bytes":len(data),"vsc_sha256":sha256(data),"vsc_sha512":hashlib.sha512(data).hexdigest(),"der_sha256":sha256(raw),"representacao_certificado":representacao,"serial":leaf.serial_number,"not_before":leaf.not_valid_before_utc.isoformat(),"not_after":leaf.not_valid_after_utc.isoformat(),"ac_der_sha256":sha256(der(ac)),"ac_serial":ac.serial_number,"ac_not_before":ac.not_valid_before_utc.isoformat(),"ac_not_after":ac.not_valid_after_utc.isoformat(),"offset":off,"ac_expirada":day>ac.not_valid_after_utc,"folha_vigente":leaf.not_valid_before_utc<=day<=leaf.not_valid_after_utc,"not_before_posterior_ac":leaf.not_valid_before_utc>ac.not_valid_after_utc,"algoritmo":leaf.signature_algorithm_oid.dotted_string,"elo_x509":"CONFERE"}
    checks={k:measured[k]==case[k] for k in ("bytes","vsc_sha256","vsc_sha512","serial","not_before","not_after")}
    checks["der_sha256_reconciliado"]=ok_der
    # Um controle composto, com quatro subcontroles explícitos.
    checks.update({k:measured[k]==cat[k] for k in ("ac_der_sha256","ac_serial","ac_not_before","ac_not_after")})
    checks.update(ac_expirada=measured["ac_expirada"],folha_vigente=measured["folha_vigente"],not_before_anterior_ao_fim_ac=leaf.not_valid_before_utc<ac.not_valid_after_utc,ecdsa_sha512=measured["algoritmo"]=="1.2.840.10045.4.3.4" and leaf.signature_hash_algorithm.name=="sha512")
    return {"id":case["id"],"municipio":case["municipio"],"chave":[case[k] for k in ("uf","turno","codigo_municipio","zona","secao")],"fonte":source,"medido":measured,"controles":checks,"status":"REPRODUZIDO_NO_ESCOPO" if all(checks.values()) else "DIVERGENCIA","homologacao_integral":False}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--ac",help="PEM ou DER próprio; se omitido, referência pública preservada")
    p.add_argument("--origem-ac",default="",help="Descrição/URL da origem do certificado local")
    p.add_argument("--local",type=pathlib.Path,help="Pasta contendo VSCs com nome oficial ou ZIPs estaduais oficiais")
    p.add_argument("--sem-remoto",action="store_true")
    p.add_argument("--out",type=pathlib.Path,required=True,help="Pasta nova, sem sobrescrita")
    a=p.parse_args(); a.out.mkdir(parents=True,exist_ok=False)
    cat=json.loads((ROOT/"casos.json").read_text(encoding="utf-8"))
    results=[]; ac_source={}
    try:
        if a.ac:
            acbytes,ac=load_ac(a.ac); ac_source={"modo":"LOCAL","origem_declarada":a.origem_ac or "não informada"}
        else:
            # Referência pública preservada; elimina dependência de download externo da AC.
            acbytes,ac=load_ac(ROOT/"referencias"/"acurna.pem")
            ac_source={"modo":"REFERENCIA_PUBLICA_PRESERVADA","url":MIRROR,"blob_git_publico":"b302a4c3fd9a03ff4712724b11d2371984e51ac3","origem_autenticada_pelo_tse":False}
        if sha256(der(ac))!=cat["ac_der_sha256"]: raise ValueError("DER da AC diverge da referência histórica")
        ac_source.update(sha256_arquivo=sha256(acbytes),sha256_der=sha256(der(ac)),cadeia_superior_autenticada=False)
        ac_error=None
    except Exception as e:
        ac_error=f"{type(e).__name__}: {e}"
        ac_source.update(status="NAO_CONCLUIDO",erro=ac_error)
    print("AC:",json.dumps(ac_source,ensure_ascii=False),flush=True)
    for case in cat["casos"]:
        try:
            if ac_error: raise RuntimeError("AC indisponível: "+ac_error)
            data,source=read_source(case,a.local,not a.sem_remoto)
            result=run_case(case,cat,data,acbytes,ac,source)
        except Exception as e:
            result={"id":case["id"],"municipio":case["municipio"],"status":"NAO_CONCLUIDO","erro":f"{type(e).__name__}: {e}","homologacao_integral":False}
        results.append(result)
        (a.out/(case["id"]+".json")).write_text(json.dumps(result,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
        print(case["id"],result["status"],result.get("erro",""),flush=True)
    summary={"schema":cat["schema"],"versao_verificador":"1.2","data_utc":dt.datetime.now(dt.timezone.utc).isoformat(),"python":platform.python_version(),"cryptography":cryptography.__version__,"ac":ac_source,"erros_por_caso":{x["id"]:x["erro"] for x in results if "erro" in x},"esperados":7,"reproduzidos":sum(x["status"]=="REPRODUZIDO_NO_ESCOPO" for x in results),"divergencias":sum(x["status"]=="DIVERGENCIA" for x in results),"nao_concluidos":sum(x["status"]=="NAO_CONCLUIDO" for x in results),"controles_aprovados":sum(sum(x.get("controles",{}).values()) for x in results),"controles_previstos":7*15,"homologacao_integral":False,"limites":["cadeia superior","revogação histórica","SW/CEPESC","assinaturas de conteúdo VSC","validade dos votos","SHA integral dos ZIPs"],"resultados":results}
    (a.out/"RESUMO.json").write_text(json.dumps(summary,ensure_ascii=False,indent=2)+"\n",encoding="utf-8")
    lines=[sha256(f.read_bytes())+"  "+f.name for f in sorted(a.out.glob("*.json"))]
    (a.out/"SHA256SUMS.txt").write_text("\n".join(lines)+"\n",encoding="utf-8")
    print(json.dumps({k:v for k,v in summary.items() if k!="resultados"},ensure_ascii=False,indent=2))
    return 0 if summary["reproduzidos"]==7 else 1

if __name__=="__main__": sys.exit(main())
