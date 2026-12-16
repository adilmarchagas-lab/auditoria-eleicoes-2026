#!/usr/bin/env python3
"""V7 / reprodução piloto independente — Desenvolvimento Adilmar Chagas.
Recalcula hashes, extrai X.509 DER de VSC, verifica o elo folha -> AC e datas.
Não valida assinaturas de conteúdo VSC, SW, cadeia superior, revogação ou votos.
"""
import argparse
import datetime as dt
import hashlib
import json
import platform
import re
import sys
import zipfile
from pathlib import Path

import cryptography
from cryptography import x509
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives.asymmetric import ec

CAT = Path(__file__).with_name("casos.json")
MAX = 2 * 1024 * 1024
UTC = dt.timezone.utc

def sha256(b):
    return hashlib.sha256(b).hexdigest()

def der(c):
    return c.public_bytes(serialization.Encoding.DER)

def load_ac(path):
    b = Path(path).read_bytes()
    if len(b) > MAX:
        raise ValueError("Certificado de referência excede limite do piloto")
    if b"-----BEGIN CERTIFICATE-----" in b:
        return b, x509.load_pem_x509_certificate(b)
    return b, x509.load_der_x509_certificate(b)

def read_vsc(args, c):
    if args.vsc:
        p = Path(args.vsc)
        if p.stat().st_size > MAX:
            raise ValueError("VSC excede limite")
        return p.read_bytes(), p.name
    suffix = (c["uf"].lower()+c["codigo"]+f'{c["zona"]:04d}{c["secao"]:04d}-vota.vsc')
    with zipfile.ZipFile(args.zip) as z:
        hits = [i for i in z.infolist() if re.fullmatch(r"o\d{5}"+re.escape(suffix), Path(i.filename).name.lower())]
        if len(hits) != 1:
            raise ValueError(f"Esperado exatamente um membro VOTA.VSC para {suffix}; obtidos {len(hits)}")
        i = hits[0]
        if i.file_size > MAX:
            raise ValueError("VSC excede limite")
        # ZipFile.read valida CRC do membro; não equivale ao CRC integral do ZIP.
        return z.read(i), i.filename

def extract_candidates(data):
    # DER SEQUENCE com comprimento definido, sem depender do offset histórico.
    # Os certificados X.509 deste recorte têm comprimento de dois bytes.
    if len(data) > MAX:
        raise ValueError("Entrada excede limite")
    for m in re.finditer(rb"\x30[\x81\x82\x83]", data):
        pos = m.start()
        n = data[pos+1] & 0x7f
        if pos+2+n > len(data):
            continue
        size = int.from_bytes(data[pos+2:pos+2+n], "big")
        end = pos+2+n+size
        if not 128 <= size <= 65536 or end > len(data):
            continue
        raw = data[pos:end]
        try:
            cert = x509.load_der_x509_certificate(raw)
            if der(cert) == raw:
                yield pos, raw, cert
        except (ValueError, TypeError):
            continue

def verify_link(data, ac):
    # Seleção por emissor declarado, não pelo hash esperado da folha.
    matches = [(o,b,c) for o,b,c in extract_candidates(data) if c.issuer == ac.subject]
    if len(matches) != 1:
        raise ValueError(f"Esperado um certificado com emissor correspondente; obtidos {len(matches)}")
    off, raw, cert = matches[0]
    if not isinstance(ac.public_key(), ec.EllipticCurvePublicKey):
        raise ValueError("Algoritmo fora do escopo do piloto ECDSA")
    # Verifica identidade do emissor e assinatura X.509; NÃO valida a cadeia.
    cert.verify_directly_issued_by(ac)
    return off, raw, cert

def compare(data, acbytes, ac, case, ref, source, member):
    off, raw, cert = verify_link(data, ac)
    day = dt.datetime(2026,10,4 if case["turno"]==1 else 25,tzinfo=UTC)
    result = {
        "caso":case["id"], "fonte_declarada_pelo_executor":source,
        "membro":member, "python":platform.python_version(),
        "cryptography":cryptography.__version__,
        "vsc_sha256":sha256(data), "vsc_sha512":hashlib.sha512(data).hexdigest(),
        "ac_arquivo_sha256":sha256(acbytes), "ac_der_sha256":sha256(der(ac)),
        "ac_serial":ac.serial_number,
        "ac_not_before":ac.not_valid_before_utc.isoformat(),
        "ac_not_after":ac.not_valid_after_utc.isoformat(),
        "der_sha256":sha256(raw), "offset":off, "serial":cert.serial_number,
        "not_before":cert.not_valid_before_utc.isoformat(),
        "not_after":cert.not_valid_after_utc.isoformat(),
        "algoritmo_assinatura_folha":cert.signature_algorithm_oid.dotted_string,
        "hash_assinatura_folha":cert.signature_hash_algorithm.name,
        "elo_x509_folha_ac":"CONFERE",
        "instante_referencia_utc":day.isoformat(),
        "ac_expirada":day>ac.not_valid_after_utc,
        "folha_vigente":cert.not_valid_before_utc<=day<=cert.not_valid_after_utc,
        "posterior":cert.not_valid_before_utc>ac.not_valid_after_utc,
        "origem_autenticada":False,
        "cadeia_superior_revogacao_sw":"NAO_VERIFICADAS",
        "assinaturas_conteudo_vsc":"NAO_VERIFICADAS",
        "homologacao_integral":False,
    }
    checks = {k:result[k]==case[k] for k in
              ("vsc_sha256","der_sha256","offset","serial","not_before","not_after","posterior")}
    checks.update({"ac_der_sha256":result["ac_der_sha256"]==ref["der_sha256"],
                   "ac_serial":result["ac_serial"]==ref["serial"],
                   "ac_not_before":result["ac_not_before"]==ref["not_before"],
                   "ac_not_after":result["ac_not_after"]==ref["not_after"],
                   "ac_expirada":result["ac_expirada"],
                   "folha_vigente":result["folha_vigente"],
                   "ecdsa_sha512":result["algoritmo_assinatura_folha"]=="1.2.840.10045.4.3.4"
                                  and result["hash_assinatura_folha"]=="sha512"})
    result["controles"]=checks
    result["status"]="PILOTO_REPRODUZIDO_NO_ESCOPO" if all(checks.values()) else "DIVERGENCIA_COM_REFERENCIA"
    return result

def main():
    p=argparse.ArgumentParser(description=__doc__)
    catalog=json.loads(CAT.read_text(encoding="utf-8"))
    p.add_argument("--case",required=True,choices=[c["id"] for c in catalog["casos"]])
    src=p.add_mutually_exclusive_group(required=True)
    src.add_argument("--vsc",help="VOTA.VSC original da seção")
    src.add_argument("--zip",help="ZIP original TSE da UF e turno")
    p.add_argument("--ac",required=True,help="Exemplar AC URNA, PEM ou DER")
    p.add_argument("--source",required=True,help="URL pública ou descrição da fonte original (sem dados privados)")
    p.add_argument("--out",required=True,help="JSON de saída; não sobrescreve arquivo existente")
    a=p.parse_args()
    try:
        case=next(c for c in catalog["casos"] if c["id"]==a.case)
        b,ac=load_ac(a.ac)
        data,member=read_vsc(a,case)
        result=compare(data,b,ac,case,catalog["ac"],a.source,member)
    except Exception as e:
        result={"caso":a.case,"status":"NAO_CONCLUIDO","erro_tipo":type(e).__name__,
                "erro":str(e),"homologacao_integral":False}
    output=json.dumps(result,ensure_ascii=False,indent=2)+"\n"
    with Path(a.out).open("x",encoding="utf-8") as f:
        f.write(output)
    print(output)
    return 0 if result["status"]=="PILOTO_REPRODUZIDO_NO_ESCOPO" else 1

if __name__=="__main__":
    sys.exit(main())
