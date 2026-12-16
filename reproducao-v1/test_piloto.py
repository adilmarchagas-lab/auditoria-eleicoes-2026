"""Testes sintéticos: não são evidências eleitorais."""
import datetime as dt
import unittest
from cryptography import x509
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.x509.oid import NameOID
from verificar_piloto import der, verify_link, extract_candidates, compare, sha256

def name(v):
    return x509.Name([x509.NameAttribute(NameOID.COMMON_NAME,v)])

def cert(subject,issuer,key,signer,serial,start,end):
    return (x509.CertificateBuilder().subject_name(subject).issuer_name(issuer)
        .public_key(key.public_key()).serial_number(serial)
        .not_valid_before(dt.datetime.fromisoformat(start))
        .not_valid_after(dt.datetime.fromisoformat(end))
        .sign(signer,hashes.SHA512()))

class PilotTests(unittest.TestCase):
    def setUp(self):
        self.key=ec.generate_private_key(ec.SECP256R1())
        self.leafkey=ec.generate_private_key(ec.SECP256R1())
        self.ac=cert(name("AC sintética"),name("AC sintética"),self.key,self.key,3,"2011-07-22T21:59:57+00:00","2026-07-18T21:59:57+00:00")
        self.leaf=cert(name("Folha sintética"),self.ac.subject,self.leafkey,self.key,42,"2026-09-09T17:29:06+00:00","2037-12-31T23:00:00+00:00")
        self.data=b"prefix"+der(self.leaf)+b"suffix"
        self.ref={"serial":3,"der_sha256":sha256(der(self.ac)),"not_before":self.ac.not_valid_before_utc.isoformat(),"not_after":self.ac.not_valid_after_utc.isoformat()}
        self.case={"id":"sintetico","turno":1,"vsc_sha256":sha256(self.data),"der_sha256":sha256(der(self.leaf)),"offset":6,"serial":42,"not_before":self.leaf.not_valid_before_utc.isoformat(),"not_after":self.leaf.not_valid_after_utc.isoformat(),"posterior":True}
    def test_link(self):
        o,raw,c=verify_link(self.data,self.ac)
        self.assertEqual(o,6)
        self.assertEqual(raw,der(self.leaf))
    def test_wrong_signer_same_name(self):
        wrong=ec.generate_private_key(ec.SECP256R1())
        ca=cert(self.ac.subject,self.ac.subject,wrong,wrong,3,"2011-07-22T21:59:57+00:00","2026-07-18T21:59:57+00:00")
        with self.assertRaises(Exception):
            verify_link(self.data,ca)
    def test_duplicate_candidate(self):
        with self.assertRaises(ValueError):
            verify_link(self.data+self.data,self.ac)
    def test_truncated(self):
        self.assertEqual(list(extract_candidates(der(self.leaf)[:-10])),[])
    def test_compare(self):
        a=compare(self.data,der(self.ac),self.ac,self.case,self.ref,"sintetico","fixture")
        self.assertEqual(a["status"],"PILOTO_REPRODUZIDO_NO_ESCOPO")
        self.assertFalse(a["homologacao_integral"])
        self.assertTrue(a["posterior"])
    def test_modified_vsc(self):
        a=compare(self.data+b"x",der(self.ac),self.ac,self.case,self.ref,"sintetico","fixture")
        self.assertEqual(a["status"],"DIVERGENCIA_COM_REFERENCIA")
        self.assertFalse(a["controles"]["vsc_sha256"])
if __name__=="__main__":
    unittest.main()
