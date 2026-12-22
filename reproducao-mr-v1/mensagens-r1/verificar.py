#!/usr/bin/env python3
"""Verifica a edição pública 18N.15 R1 e, opcionalmente, logs locais da releitura."""

import argparse
from collections import Counter
import csv
import hashlib
import json
from pathlib import Path
import re
from statistics import median
import sys
from zipfile import ZipFile


ROOT = Path(__file__).resolve().parent
DATA = ROOT / 'dados'
PERIODS = ('ENTRE_TURNOS', 'DIA_2T')
PRINCIPAL = 'PRINCIPAL_ID_BWEB'
HISTORICO = 'HISTORICO_ANINHADO'


def require(condition, description):
    if not condition:
        raise ValueError(description)


def digest(payload):
    return hashlib.sha256(payload).hexdigest()


def rows(name):
    with (DATA / name).open(encoding='utf-8-sig', newline='') as stream:
        return list(csv.DictReader(stream, delimiter=';'))


def totals(records, fields, weight='quantidade'):
    result = Counter()
    for row in records:
        result[tuple(row[key] for key in fields)] += int(row[weight])
    return result


def verify_manifest():
    entries = (ROOT / 'SHA256SUMS.txt').read_text(encoding='utf-8').splitlines()
    seen = set()
    for entry in entries:
        match = re.fullmatch(r'([0-9a-f]{64})  ((?:dados/)?[A-Za-z0-9_.-]+)', entry)
        require(match is not None, f'Entrada de manifesto inválida: {entry}')
        expected, name = match.groups()
        require(name not in seen and name not in {'.', '..', 'SHA256SUMS.txt'}, f'Nome inválido ou repetido: {name}')
        if name.startswith('dados/'):
            require(Path(name).name not in {'.', '..'}, f'Nome inválido: {name}')
        seen.add(name)
        require(digest((ROOT / name).read_bytes()) == expected, f'SHA-256 divergente: {name}')
    expected_names = {str(path.relative_to(ROOT)) for path in DATA.iterdir() if path.is_file()}
    expected_names.update(('.gitattributes', 'README.md', 'verificar.py', 'OIE_V7_18N15_RELATORIO_MENSAGENS_MR_R1.pdf'))
    require(seen == expected_names, 'Cobertura do manifesto divergente')
    return len(seen)


def verify_national():
    provenance = json.loads((DATA / 'PROVENIENCIA.json').read_text(encoding='utf-8'))
    for name, expected in provenance['hashes_agregados_originais'].items():
        require(digest((DATA / name).read_bytes()) == expected, f'Agregado difere da execução: {name}')
    coverage = rows('COBERTURA_POR_LOTE.csv')
    by_lot = {r['lote']: r for r in coverage}
    require(len(coverage) == len(by_lot) == 56, 'Esperados 56 lotes distintos')
    require(sum(int(r['lidas']) for r in coverage) == 998354, 'Cobertura nacional divergente')
    require(sum(int(r['sa_fora_releitura']) for r in coverage) == 60, 'Contagem SA divergente')
    for r in coverage:
        require(r['status'] == 'COMPLETO' and r['esperadas'] == r['lidas'] == r['r3_lidas'], r['lote'])
        require(int(r['origem_zip']) + int(r['origem_ea18']) == int(r['lidas']), r['lote'])
        require(int(r['inventario']) == int(r['lidas']) + int(r['sa_fora_releitura']), r['lote'])
        require(r['A_dia_turno_fonte'] == r['r3_A_dia_turno_fonte'], f"A difere da R3: {r['lote']}")
        require(r['B_dia_turno_fonte'] == r['r3_B_dia_turno_fonte'], f"B difere da R3: {r['lote']}")
    scope = rows('LITERAIS_ESCOPO.csv')
    lot_period = totals(rows('LITERAIS_UNICOS.csv'), ('lote', 'literal', 'periodo'))
    require(totals(scope, ('lote', 'literal', 'periodo')) == lot_period, 'Literais únicos e escopos divergem')
    for r in coverage:
        for literal in ('A', 'B'):
            require(lot_period[r['lote'], literal, f"DIA_{r['turno']}T"] == int(r[f'{literal}_dia_turno_fonte']),
                    f"Total do dia do turno-fonte divergente: {r['lote']} {literal}")

    adj = rows('ADJACENCIA_EVENTOS.csv')
    selection = [r for r in adj if r['periodo'] in PERIODS]
    a = [r for r in selection if r['literal'] == 'A']
    require(totals(a, ('destino_5L5S',)) == {('VOTA_2T',): 1622622, ('VOTA_1T',): 56, ('SEM_VINCULO_5L_5S',): 2},
            'Destinos de A divergentes')
    require(sum(int(r['quantidade']) for r in a if r['destino_5L5S'] == 'VOTA_2T' and r['adjacencia'] == 'ADJACENTE') == 1385624,
            'Adjacência de A divergente')
    b = [r for r in selection if r['literal'] == 'B']
    require(totals(b, ('destino_5L5S',)) == {('SEM_VINCULO_5L_5S',): 676}, 'Destinos de B divergentes')
    require(totals(b, ('modelo',)) == {('UE2015',): 650, ('UE2013',): 19, ('UE2020',): 2, ('UE2022',): 5},
            'Modelos de B divergentes')
    require(totals(b, ('periodo',)) == {('ENTRE_TURNOS',): 466, ('DIA_2T',): 210}, 'Períodos de B divergentes')
    sec = rows('SECOES_COM_B_NO_PRINCIPAL.csv')
    keys = {(r['lote'], r['secao_turno']) for r in sec}
    require(len(keys) == len(sec) == 664 and len({k[0] for k in keys}) == 23, 'Seções-turno com B divergentes')
    distribution = Counter()
    for r in sec:
        require(r['lote'][:2] == r['uf'] and int(r['total']) == int(r['entre_turnos']) + int(r['dia_2t']), 'Seção com B inválida')
        for period in PERIODS:
            distribution[r['lote'], period] += int(r[period.lower()])
    require(distribution == totals(b, ('lote', 'periodo')), 'B por seção-turno diverge do agregado do log principal')
    regional = rows('OCORRENCIAS_POR_UF.csv')
    require(len(regional) == len({r['uf'] for r in regional}) == 28, 'Esperadas 27 UFs e o exterior')
    scope_uf = totals(({**r, 'uf': r['lote'][:2]} for r in scope), ('uf','literal','periodo','escopo'))
    counts = Counter(lot[:2] for lot, _ in keys)
    for r in regional:
        uf = r['uf']
        require(all(r[f'logs_{t}t'] == by_lot[f'{uf}{t}']['lidas'] for t in (1, 2)), f'Logs por UF divergentes: {uf}')
        require(int(r['secoes_turno_B_no_principal']) == counts[uf], f'Seções B por UF divergentes: {uf}')
        for literal in ('A','B'):
            for period in PERIODS:
                for suffix, scope_type in (('principal', PRINCIPAL), ('historico', HISTORICO)):
                    key = f'{literal}_{period.lower()}_{suffix}'
                    require(int(r[key]) == scope_uf[uf, literal, period, scope_type], f'Tabela por UF divergente: {uf} {key}')

    compare = rows('CONFRONTO_V7_18N15_2T.csv')
    require(len(compare) == len({r['uf'] for r in compare}) == 28, 'Confronto com a V7 incompleto')
    for r in compare:
        c = by_lot[r['uf'] + '2']
        require(r['logs_18n15'] == c['lidas'] == r['logs_v7_r3'], f"Cobertura de confronto divergente: {r['uf']}")
        for literal in ('A','B'):
            require(r[f'eventos_{literal}_18n15'] == c[f'{literal}_dia_turno_fonte'] == r[f'eventos_{literal}_v7_r3'],
                    f"Confronto de {literal} divergente: {r['uf']}")
    require(sum(int(r['secoes_A_v7_r3']) for r in compare) == 497702, 'Incidência A da V7 divergente')
    require(sum(int(r['secoes_B_v7_r3']) for r in compare) == 212, 'Incidência B da V7 divergente')
    integrated = ROOT.parent / 'dados' / 'COMPARACAO_OIE_UF_2T.csv'
    if integrated.is_file():
        with integrated.open(encoding='utf-8-sig', newline='') as stream:
            previous = {r['uf']:r for r in csv.DictReader(stream,delimiter=';')}
        for r in compare:
            original = previous[r['uf']]
            require((r['logs_v7_r3'],r['secoes_A_v7_r3'],r['secoes_B_v7_r3']) ==
                    (original['v7_lidas'],original['v7_A'],original['v7_B']), f"Referência 18N.7 divergente: {r['uf']}")

    selected = [r for r in rows('SESSOES_MR_METADADOS.csv')
                if (r['destino'],r['resultado'],r['janela'],r['app_inicio']) == ('VOTA_2T','SEM_A_FECHADA','FECHADA','VOTA')]
    require(totals(selected, ('periodo',)) == {('ENTRE_TURNOS',): 12, ('DIA_2T',): 4}, 'Contagem nacional de sessões sem A divergente')
    return len(coverage), len(regional)


def check_reread():
    a = rows('RELEITURA_A_SEM_VINCULO.csv')
    require({(r['lote'],r['linha_A'],r['segundos_A_ate_solicitacao']) for r in a} == {('MA2','6568','1'),('SC2','6667','5')},
            'Releitura das duas ocorrências A divergente')
    strict = rows('RELEITURA_SESSOES_SEM_A.csv')
    matched = rows('SESSOES_COM_A_COMPARADAS.csv')
    require(len(strict) == 16 and len(matched) == 33, 'Recortes de sessões divergentes')
    for data, expected in ((strict, (12,27,29)), (matched, (8,14,21))):
        duration = [int(r['segundos_reconhecimento_ate_solicitacao']) for r in data]
        require((min(duration),median(duration),max(duration)) == expected, 'Intervalo reconhecimento–solicitação divergente')
        require({int(r['segundos_solicitacao_ate_inicio']) for r in data} == {21,22}, 'Intervalo solicitação–início divergente')
    b = rows('RELEITURA_B.csv')
    require(len(b) == 47 and len({r['lote'] for r in b}) == 23 and len({(r['lote'],r['chave']) for r in b}) == 35, 'Cobertura da amostra B divergente')
    require(all(r['codigo_B'] == '19' and r['inicio_VOTA2_mesmo_dia'] == 'True' and
                r['marco_imediatamente_anterior'] == 'FALHA_DE_EXECUÇÃO_VOTA2' for r in b), 'Sequência de B divergente')
    require(len({(r['lote'],r['chave'],r['linha_proximo_inicio_VOTA2']) for r in b}) == 46, 'Inícios distintos após B divergentes')
    durations = [int(r['segundos_B_ate_proximo_inicio_VOTA2']) for r in b if r['periodo'] == 'DIA_2T']
    require((len(durations),min(durations),median(durations),max(durations)) == (11,357,398,973), 'Intervalo de B no dia do segundo turno divergente')
    return a, strict, b


def verify_logs(directory, samples):
    found = set()
    checked = 0
    for cases, key_name, hash_lines in ((samples[0], 'secao_turno', ('linha_A','sha256_linha_A')),
                                        (samples[1], 'chave', None),
                                        (samples[2], 'chave', ('linha_B','sha256_linha_B'))):
        for r in cases:
            name = f"{r['lote']}-{r[key_name]}.log.jez"
            path = directory / name
            if not path.is_file():
                continue
            require(digest(path.read_bytes()) == r['sha256_jez'], f'SHA-256 do LOG.JEZ divergente: {name}')
            with ZipFile(path) as archive:
                members = [n for n in archive.namelist() if re.fullmatch(r'logd\.(dat|txt)', n, re.I)]
                require(len(members) == 1, f'LOGD principal ambíguo: {name}')
                principal = archive.read(members[0])
            require(digest(principal) == r['sha256_logd'], f'SHA-256 do LOGD divergente: {name}')
            if hash_lines:
                number, hash_key = hash_lines
                line = principal.split(b'\n')[int(r[number])-1].rstrip(b'\r')
                require(digest(line) == r[hash_key], f"Linha divergente: {name}:{r[number]}")
            found.add(name)
            checked += 1
    require(found, 'Nenhum LOG.JEZ da releitura encontrado no diretório indicado')
    return len(found), checked


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--logs', type=Path, help='diretório opcional com LOG.JEZ, nome LOTE-CHAVE.log.jez')
    args = parser.parse_args()
    try:
        files = verify_manifest()
        lots, regions = verify_national()
        samples = check_reread()
        print(f'CONFERE — {files} arquivos, {lots} lotes, {regions} códigos de UF/exterior e recortes das releituras.')
        if args.logs is not None:
            logs, cases = verify_logs(args.logs, samples)
            print(f'CONFERE — {logs} LOG.JEZ locais, correspondentes a {cases} registros da releitura.')
    except (OSError, ValueError, KeyError, IndexError) as error:
        print(f'DIVERGÊNCIA: {error}', file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    sys.exit(main())
