import tempfile,unittest,json
from pathlib import Path
from reproduzir_nacional import CFG,representation_ok,sha256,write_batch,latest,binding_for,read_base,suffix_key
class Nacional(unittest.TestCase):
    def test_base(self):
        groups,qa=read_base()
        self.assertEqual(qa["registros"],199942)
        self.assertEqual(sum(len(v) for v in groups.values()),199942)
        self.assertEqual(len(CFG["fontes"]),48)
        self.assertEqual(len(groups["TO_1"]),9)
        self.assertEqual(len(groups["TO_2"]),9)
        self.assertEqual(sum(r["tipo_vsc"]=="SA" for rs in groups.values() for r in rs),58)
    def test_rep(self):
        raw=b"abc"
        for tail in (b"",b"\x00",b"\x00\x00"):
            self.assertTrue(representation_ok(raw+tail,raw,sha256(raw+tail))["sufixo_controlado"])
        for tail in (b"\x01",b"\x00\x00\x00"):
            self.assertFalse(representation_ok(raw+tail,raw,sha256(raw+tail))["sufixo_controlado"])
        self.assertFalse(representation_ok(raw+b"\x00",raw,sha256(raw))["sufixo_controlado"])
    def test_checkpoint(self):
        with tempfile.TemporaryDirectory() as d:
            root=Path(d);bind=binding_for("TO_1","test");res=[{"id":"a","status":"REPRODUZIDO_NO_ESCOPO"}]
            path=write_batch(root,0,bind,res);_,payload=latest(root,0,bind,["a"])
            self.assertEqual(payload["resultados"],res)
            bad=json.loads(path.read_text());bad["payload"]["resultados"][0]["status"]="DIVERGENCIA";path.write_text(json.dumps(bad))
            with self.assertRaises(ValueError):latest(root,0,bind,["a"])
    def test_member(self):
        self.assertEqual(suffix_key({"chave":["TO",1,123,5,9],"tipo_vsc":"VOTA"}),"to0012300050009-vota.vsc")
if __name__=="__main__":unittest.main()
