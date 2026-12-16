import hashlib,io,json,unittest,zipfile
from pathlib import Path
from reproduzir_98 import canonical_sig,verify_sig,catalog_hash,ROOT
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import ec,utils
class Test98(unittest.TestCase):
    def test_catalog(self):
        c=json.loads((ROOT/"catalogo.json").read_text())
        self.assertEqual(len(c["casos"]),98)
        self.assertEqual(len(c["fontes"]),21)
        self.assertEqual(len({x["cert_sha256_historico"] for x in c["casos"]}),54)
        self.assertEqual(sum(x["chave"][1]==1 for x in c["casos"]),45)
    def test_signature(self):
        k=ec.generate_private_key(ec.SECP521R1())
        d=hashlib.sha512(b"sintetico").digest()
        s=k.sign(d,ec.ECDSA(hashes.SHA512()))
        self.assertTrue(verify_sig(k.public_key(),d,s))
        self.assertFalse(verify_sig(k.public_key(),hashlib.sha512(b"alterado").digest(),s))
        r,v=utils.decode_dss_signature(s)
        self.assertTrue(verify_sig(k.public_key(),d,r.to_bytes(66,"big")+v.to_bytes(66,"big")))
        with self.assertRaises(ValueError):canonical_sig(b"\x30\x00")
    def test_catalog_hash(self):
        b=io.BytesIO()
        with zipfile.ZipFile(b,"w") as z:z.writestr("x",b"test")
        with zipfile.ZipFile(b) as z:
            i=z.infolist()[0]
            self.assertEqual(catalog_hash(z),hashlib.sha256(f"{i.filename}\t{i.file_size}\t{i.compress_size}\t{i.CRC}\t{i.header_offset}\n".encode()).hexdigest())
if __name__=="__main__":unittest.main()
