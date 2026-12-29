# Identificadores de MR × votação presidencial — Relatório complementar R1

**Desenvolvimento Adilmar Chagas • OIE** | 29/12/2026 | Edição pública

Complemento ao [Relatório I de 22/12/2026](../identificadores-r1/README.md), separado do estudo MR × votação de 26/12/2026. A chave é UF + município TSE + zona + seção.

- [Relatório técnico PDF (8 páginas)](OIE_Relatorio_MR_Identificadores_Votacao_Dois_Turnos_R1.pdf)
- [Tabelas, controles, proveniência e hashes (ZIP)](OIE_MR_ID_VOTACAO_DOIS_TURNOS_BASES_R1.zip)
- [Manifesto SHA-256](SHA256SUMS.txt)
- [Portal público MR](https://adilmarchagas-lab.github.io/auditoria-eleicoes-2026/mr/#identificadores-votacao)

## Resultados

1.113 ocorrências do censo de 286 identificadores textuais, 924 chaves distintas (451 no 1º período, 530 no 2º, 57 em ambos), incluindo os 42 pares publicados de serial textual coincidente. Todas as 924 chaves foram localizadas na V04B. 21 recortes territoriais incluindo DF e exterior. Os recortes se sobrepõem e não devem ser somados.

| Votação no universo fixo das 924 seções | 1T | 2T |
|---|---:|---:|
| Lula | 109.974 | 127.576 |
| Flávio Bolsonaro | 87.399 | 92.983 |
| Demais códigos nominais | 14.602 | 0 |
| Total nominal | 211.975 | 220.559 |
| Brancos | 3.793 | 2.408 |
| Nulos | 6.785 | 4.849 |
| Comparecimento | 222.553 | 227.816 |

| Votação nos 42 pares | 1T | 2T |
|---|---:|---:|
| Lula | 4.546 | 5.166 |
| Flávio Bolsonaro | 3.737 | 3.849 |
| Demais códigos nominais | 487 | 0 |
| Total nominal | 8.770 | 9.015 |

## Cobertura e reprodução

O ZIP inclui `secoes_924.csv`, `estados.csv`, `pares_42.csv`, `ocorrencias_1113.csv`, `ADH_19.csv`, `consolidado_recortes.csv`, tabelas de cobertura nominal, `LEIA_ME.txt`, `proveniencia.json` e manifestos.

Os demais códigos nominais do 1T foram individualizados em 389 das 924 seções, abrangendo 6.012 votos nesses códigos (quatro no código 28). Em 535 seções faltou a decomposição por candidato: 8.590 votos agregados (quatro no código 28). Os totais de cada candidato nas 389 seções não são totais do universo. O código 28 integra os demais códigos nominais, não deve ser somado novamente.

Fontes: [acervo do Relatório I fixado pelo commit ae852cd839f84159cc2f9d76a53b454002a09aab](https://github.com/adilmarchagas-lab/auditoria-eleicoes-2026/tree/ae852cd839f84159cc2f9d76a53b454002a09aab/reproducao-mr-v1/identificadores-r1); tabelas derivadas V04B (22 arquivos pareadas_oficial.csv.gz), AC e V06 (nominais do 1T). O ZIP identifica os insumos internos por nome e hash, sem publicar seus links privados. A reexecução integral exige os insumos correspondentes; não houve nova releitura dos BWEB, BU, RDV ou LOG.JEZ brutos nesta execução.

Coincidência de identificadores textuais e votação nas seções não demonstra identidade física da MR, uso irregular, alteração de votos, fraude ou causalidade. As ressalvas do Relatório I mantêm-se. A edição pública preserva as tabelas, os números e os hashes dos insumos, removendo referências privadas de acesso.
