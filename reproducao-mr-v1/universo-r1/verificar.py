#!/usr/bin/env python3
"""Recontagem tabular do universo de A/B da 18N.15 R1 revisada."""
import argparse
import csv
import hashlib
import io
from collections import Counter
from pathlib import Path
import sys
import unittest

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parent / "mensagens-r1" / "dados"
HASHES = {
    "LITERAIS_UNICOS.csv": "e5cfbc22ffe6a4c5207fe6da21a1812999ba8b67999d59d5f03a692c00476729",
    "LITERAIS_ESCOPO.csv": "0547f2ca2fc4e42ccfe049591c06ea4eb15549b1839b33574724a83273a06ca3",
    "COBERTURA_POR_LOTE.csv": "b637a31cb20e7f5b68f130eeaab66de671b32a27d8dd18931f3fe0707759d1fa",
}
PERIODS = ("ANTES_1T", "DIA_1T", "ENTRE_TURNOS", "DIA_2T", "POS_2T")
UFS = "AC AL AM AP BA CE DF ES GO MA MG MS MT PA PB PE PI PR RJ RN RO RR RS SC SE SP TO ZZ".split()
LOTS = {uf + t for uf in UFS for t in ("1", "2")}


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def verify_hash(data, expected):
    require(hashlib.sha256(data).hexdigest() == expected, "SHA-256 divergente")


def rows(name):
    data = (SOURCE / name).read_bytes()
    verify_hash(data, HASHES[name])
    return list(csv.DictReader(io.StringIO(data.decode("utf-8-sig")), delimiter=";"))


def counts(source_rows, by_scope=False):
    result, seen = Counter(), set()
    for r in source_rows:
        key = (r["lote"], r["literal"], r["periodo"])
        require(key[0] in LOTS and key[1] in ("A", "B") and key[2] in PERIODS, f"chave inválida: {key}")
        dedup = (*key, r["escopo"], r["app"]) if by_scope else key
        require(dedup not in seen, f"chave repetida: {dedup}")
        seen.add(dedup)
        amount = int(r["quantidade"])
        require(amount > 0, f"quantidade inválida: {dedup}")
        result[key] += amount
    return result


def compare(a, b):
    require(dict(a) == dict(b), "tabelas de eventos únicos e escopo divergem")


def coverage(rows_, unique):
    observed = set()
    logs = Counter()
    checks = 0
    for r in rows_:
        lot = r["lote"]
        require(lot in LOTS and lot not in observed, "lote ausente/duplicado/inválido")
        observed.add(lot)
        t = lot[-1]
        require(r["turno"] == t and r["status"] == "COMPLETO", f"lote incompleto: {lot}")
        n = int(r["lidas"])
        require(n == int(r["esperadas"]) == int(r["r3_lidas"]), f"cobertura divergente: {lot}")
        require(n + int(r["sa_fora_releitura"]) == int(r["inventario"]), f"inventário divergente: {lot}")
        require(n == int(r["origem_zip"]) + int(r["origem_ea18"]), f"origem divergente: {lot}")
        checks += 1
        logs[t] += n
        for lit in ("A", "B"):
            expected = unique[(lot, lit, f"DIA_{t}T")]
            require(expected == int(r[f"{lit}_dia_turno_fonte"]) == int(r[f"r3_{lit}_dia_turno_fonte"]), f"literal divergente: {lot} {lit}")
            checks += 1
    require(observed == LOTS, "cobertura de lotes incompleta")
    require(logs == {"1": 499176, "2": 499178} and checks == 168, "cobertura nacional divergente")
    return logs, checks


def render(unique):
    lines = ["periodo;A;B;total"]
    total_a = total_b = 0
    for p in PERIODS:
        a = sum(v for (_, lit, period), v in unique.items() if lit == "A" and period == p)
        b = sum(v for (_, lit, period), v in unique.items() if lit == "B" and period == p)
        lines.append(f"{p};{a};{b};{a+b}")
        total_a += a
        total_b += b
    lines.append(f"TOTAL;{total_a};{total_b};{total_a+total_b}")
    return "\n".join(lines) + "\n"


def main():
    unique = counts(rows("LITERAIS_UNICOS.csv"))
    scope = counts(rows("LITERAIS_ESCOPO.csv"), by_scope=True)
    compare(unique, scope)
    logs, checks = coverage(rows("COBERTURA_POR_LOTE.csv"), unique)
    output = render(unique)
    require(output == (HERE / "TOTAIS_POR_PERIODO.csv").read_text(encoding="utf-8"), "tabela publicada divergente")
    print(f"CONFERE: {len(unique)} chaves; {len(LOTS)} lotes; {sum(logs.values())} logs; {checks} controles.")
    print(output, end="")


class Tests(unittest.TestCase):
    def test_hash(self):
        verify_hash(b"abc", hashlib.sha256(b"abc").hexdigest())
        with self.assertRaises(ValueError):
            verify_hash(b"alterado", hashlib.sha256(b"abc").hexdigest())

    def test_positive_and_duplicate(self):
        row = {"lote": "SP2", "literal": "A", "periodo": "DIA_2T", "quantidade": "7"}
        self.assertEqual(counts([row]), {("SP2", "A", "DIA_2T"): 7})
        with self.assertRaises(ValueError):
            counts([row, row])
        with self.assertRaises(ValueError):
            counts([{**row, "quantidade": "-1"}])

    def test_missing_or_mismatch(self):
        with self.assertRaises(ValueError):
            compare({("SP2", "A", "DIA_2T"): 7}, {})
        with self.assertRaises(ValueError):
            coverage([], Counter())


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--self-test", action="store_true")
    args = parser.parse_args()
    if args.self_test:
        unittest.main(argv=[sys.argv[0]])
    else:
        try:
            main()
        except (ValueError, KeyError, OSError) as exc:
            sys.exit(f"FALHA: {exc}")
