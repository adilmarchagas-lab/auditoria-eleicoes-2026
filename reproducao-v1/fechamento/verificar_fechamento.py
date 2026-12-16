#!/usr/bin/env python3
"""Conferência do pacote público de reconciliação V7. Não reexecuta BU/RDV/LOG."""
import argparse, collections, hashlib, json, pathlib, zipfile, zlib

ZIP_SHA256 = "64e12806c4ab753f32b1948282fd7918f4679a1b3e4d7123e5d273096922825e"
def need(ok, msg):
    if not ok:
        raise ValueError(msg)
def h(b):
    return hashlib.sha256(b).hexdigest()

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("zip",type=pathlib.Path)
    p.add_argument("--ac",type=pathlib.Path)
    a=p.parse_args()
    need(h(a.zip.read_bytes())==ZIP_SHA256,"SHA256 externo do ZIP")
    with zipfile.ZipFile(a.zip) as z:
        names=z.namelist()
        need(len(names)==len(set(names))==414 and z.testzip() is None,"CRC ou membros")
        lines=[l.split("  ",1) for l in z.read("SHA256SUMS.txt").decode().splitlines()]
        manifest={n:d for d,n in lines}
        need(len(lines)==len(manifest)==413 and set(manifest)==set(names)-{"SHA256SUMS.txt"},"Manifesto")
        for n,d in manifest.items():
            need(h(z.read(n))==d,n)
        read=lambda n:json.loads(z.read(n))
        cat=read("CATALOGO_102.json")
        cp=read("CHECKPOINTS_SHA256.json")
        tri=read("TRIAGEM.json")
        summary=read("RESUMO_RECONCILIACAO.json")
        progress=read("PROGRESSO_ORIGINAL.json")
        need(len(cat)==len({t["caso"]["id"] for t in cat})==102 and len(cp)==2020,"Cobertura")
        need(tri["falhas"]=={"sufixo_controlado":102} and tri["contagens"]["controles"]==3199188 and tri["contagens"]["aprovados"]==3199086,"Triagem")
        need(tri["progresso_sha256"]==manifest["PROGRESSO_ORIGINAL.json"],"Vínculo progresso")
        need((summary["reconciliados"],summary["persistentes"],summary["nao_concluidos"],summary["reproduzidos_apos_reconciliacao"])==(102,0,0,199942) and not summary["homologacao_integral"],"Resumo")
        need(len(progress["grupos"])==48 and sum(x["a_processar"] for x in progress["grupos"].values())==0,"Grupos")
        pairs=collections.defaultdict(list);ders=set();reused=0;ac=None
        if a.ac:
            from cryptography import x509
            from cryptography.hazmat.primitives.serialization import Encoding
            ac=x509.load_pem_x509_certificate(a.ac.read_bytes())
            need(h(ac.public_bytes(Encoding.DER))=="dc20a4c3b8aef01794b80efe8e143e1fbf719707e00bb0d4ba8865191dc2731d","AC de referência")
        for t in cat:
            c=t["caso"];old=t["original"];cid=c["id"];r=read(cid+".json");new=r["reexecucao"]
            need(r["id"]==new["id"]==old["id"]==cid and r["grupo"]==t["grupo"],cid+" identidade")
            need(r["checkpoint"]==t["checkpoint"] and r["checkpoint_sha256"]==t["checkpoint_sha256"]==cp[t["checkpoint"]],cid+" checkpoint")
            need(r["status"]=="RECONCILIADO_REPRESENTACAO" and r["contraprovas"]==4 and old["status"]==new["status"]=="DIVERGENCIA",cid+" classificação")
            need(old["controles"]==new["controles"] and [k for k,v in new["controles"].items() if not v]==["sufixo_controlado"],cid+" controles")
            need(all(old[k]==new[k] for k in ("vsc","arquivos","representacao","serial","not_before","not_after","posterior","quantidade_inscrita")),cid+" medidas")
            blobs={ext:z.read("EVIDENCIAS/"+cid+ext) for ext in (".vsc",".campo.bin",".der")}
            v,b,d=(blobs[e] for e in (".vsc",".campo.bin",".der"))
            need(r["evidencias"]=={cid+e:h(x) for e,x in blobs.items()},cid+" evidências")
            need(len(b)==946 and len(d)==943 and b==d+b"\x00"*3 and b in v,cid+" representação")
            need(h(b)==c["cert_sha256_legado"]==new["cert_sha256_legado"] and h(d)==old["representacao"]["sha256_der_delimitado"],cid+" certificados")
            need(h(v)==c["vsc_sha256"]==old["vsc"]["sha256"] and hashlib.sha512(v).hexdigest()==old["vsc"]["sha512"] and len(v)==old["vsc"]["bytes"] and f"{zlib.crc32(v)&0xffffffff:08x}"==old["vsc"]["crc32"],cid+" VSC")
            if ac:
                x509.load_der_x509_certificate(d).verify_directly_issued_by(ac)
            ders.add(h(d));pairs[tuple(c["chave"][:1]+c["chave"][2:])].append((c["turno"],h(d)))
            reused+=int("retomada" in r)
        need(len(pairs)==len(ders)==51 and all(len(v)==2 and {t for t,d in v}=={"1","2"} and len({d for t,d in v})==1 for v in pairs.values()),"Pares")
        need(reused==12,"Retomada")
        print(json.dumps({"status":"PACOTE_CONFERIDO","manifesto":413,"casos":102,"pares":51,"der_distintos":51,"reutilizados":reused,"elos_x509_reconferidos":102 if ac else 0,"sha256":ZIP_SHA256,"homologacao_integral":False,"limite":"Não reexecuta conteúdos primários nem autentica cadeia superior."},ensure_ascii=False,indent=2))
if __name__=="__main__":
    main()
