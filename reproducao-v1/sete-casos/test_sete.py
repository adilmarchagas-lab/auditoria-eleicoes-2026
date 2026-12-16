import io, json, unittest, zipfile
from pathlib import Path
from reproduzir_sete import RangeReader,zip_member,run_case
from test_piloto import PilotTests
class FakeResp:
    def __init__(self,data,a,b,etag,status=206):
        self.status_code=status
        self.headers={"Content-Range":f"bytes {a}-{b}/{len(data)}","ETag":etag}
        self.raw=io.BytesIO(data[a:b+1])
    def __enter__(self):return self
    def __exit__(self,*a):pass
class FakeSession:
    def __init__(self,data,status=206):self.data=data;self.status=status
    def get(self,url,headers,**kw):
        a,b=map(int,headers["Range"][6:].split("-"))
        return FakeResp(self.data,a,b,'"pin"',self.status)
    def close(self):pass
class SeteTests(unittest.TestCase):
    def test_zip_range(self):
        buf=io.BytesIO()
        with zipfile.ZipFile(buf,"w",zipfile.ZIP_DEFLATED) as z:z.writestr("abc.vsc",b"synthetic")
        b=buf.getvalue()
        with RangeReader("https://example.invalid",len(b),'"pin"',FakeSession(b),block=32) as rr:
            with zipfile.ZipFile(rr) as z:self.assertEqual(zip_member(z,{"membro":"abc.vsc"}),b"synthetic")
    def test_range_reject_200(self):
        with RangeReader("https://example.invalid",10,'"pin"',FakeSession(b"0123456789",200),block=4) as rr:
            with self.assertRaises(IOError):rr.read(2)
    def test_referencia_publica(self):
        from verificar_piloto import load_ac,der,sha256
        root=Path(__file__).parent
        b,ac=load_ac(root/"referencias"/"acurna.pem")
        cat=json.loads((root/"casos.json").read_text())
        self.assertEqual(sha256(der(ac)),cat["ac_der_sha256"])
        self.assertEqual(sha256(b),"5ccf7c696458bd643d773e9b5b0385ad209bac2b5b5ee657a5f00c5a1e15e271")
    def test_representacao(self):
        from reproduzir_sete import conferir_representacao
        from verificar_piloto import sha256,der
        p=PilotTests("test_link");p.setUp()
        raw=der(p.leaf)
        def enc(tag,b):
            n=len(b)
            k=n.to_bytes(max(1,(n.bit_length()+7)//8),"big")
            return bytes([tag])+ (bytes([n]) if n<128 else bytes([128+len(k)])+k)+b
        def vsc(extra):
            return enc(0x30,enc(0x30,b"")+enc(0x30,enc(0x81,raw+extra))+enc(0x30,b""))
        for suffix in (b"",b"\x00"):
            blob=raw+suffix
            ref={"sha256_campo_original":sha256(blob),"sha256_der_delimitado":sha256(raw),
                 "bytes_adicionais_hex":suffix.hex(),"bytes_campo_original":len(blob),"bytes_der":len(raw)}
            data=vsc(suffix)
            _,ok=conferir_representacao(data,data.index(raw),raw,ref,sha256(blob))
            self.assertTrue(ok)
            bad=vsc(b"\x01")
            _,ok=conferir_representacao(bad,bad.index(raw),raw,ref,sha256(blob))
            self.assertFalse(ok)
            with self.assertRaises(ValueError):
                conferir_representacao(data,data.index(raw)+1,raw,ref,sha256(blob))
    def test_catalog(self):
        c=json.loads(Path(__file__).with_name("casos.json").read_text())
        self.assertEqual(len(c["casos"]),7)
        self.assertEqual(len({x["id"] for x in c["casos"]}),7)
        self.assertTrue(all(len(x["vsc_sha512"])==128 for x in c["casos"]))
if __name__=="__main__":unittest.main()
