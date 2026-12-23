# Universo nacional das mensagens de desmontagem da MR — complemento 18N.15 R1

**Desenvolvimento Adilmar Chagas • OIE — ACUrna/V7**  
Edição de divulgação técnica R1 · 23/12/2026

## Resultado

A agregação de todos os períodos da base pública 18N.15 R1 revisada resulta em **1.635.371 registros das mensagens A e B**. A análise abrange os **998.354 LOG.JEZ** do universo VOTA, em 56 lotes (27 UFs e exterior por turno), dos quais 499.176 no 1T e 499.178 no 2T. Os 60 registros SA do inventário geral não integram a releitura.

- **A:** “Problema ao desmontar a MR” — 1.634.684 registros.
- **B:** “Falha ao desmontar mídia de resultado” — 687 registros.

| Período do carimbo da linha | A | B | Total A+B |
|---|---:|---:|---:|
| Antes do 1º turno | 58 | 0 | 58 |
| Dia do 1º turno | 20 | 0 | 20 |
| Entre os turnos | 1.102.622 | 475 | 1.103.097 |
| Dia do 2º turno | 531.983 | 212 | 532.195 |
| Após o 2º turno | 1 | 0 | 1 |
| **Total** | **1.634.684** | **687** | **1.635.371** |

Entre os turnos e no dia do 2T somam-se **1.635.292 registros**. No dia do 2T, são **532.195** mensagens (531.983 A e 212 B); 497.702 de 499.178 seções-turno lidas apresentaram A (99,70%). As 212 seções com B já estão contidas no conjunto A. No dia do 1T, o evento A da fonte 1T é único; os outros 19 registros datados de 4/10 estão em fontes 2T e não entram no indicador de incidência da fonte 1T.

## Método, integridade e limites

Esta nota é uma **recontagem tabular derivada**, não uma nova leitura primária dos logs. O insumo é o [LITERAIS_UNICOS.csv](../mensagens-r1/dados/LITERAIS_UNICOS.csv) da edição pública 18N.15, com 124 chaves lote/literal/período. A contagem de eventos únicos da origem deduplica linhas por SHA-256 dentro de cada LOG.JEZ para cada literal e período; **não implica deduplicação global entre arquivos, turnos-fonte ou equipamentos**. A recontagem preserva a origem de cada lote, inclusive históricos. Datas e horas são as registradas nos logs, e não uma medição sincronizada nacional.

O [LITERAIS_ESCOPO.csv](../mensagens-r1/dados/LITERAIS_ESCOPO.csv) (191 linhas) foi agregado pelas mesmas 124 chaves: zero diferenças. A [cobertura por lote](../mensagens-r1/dados/COBERTURA_POR_LOTE.csv) permite conferir 56 lotes completos, 998.354 logs e os 168 controles agregados com R3. Os arquivos-base são preservados sem alteração.

As quantidades não equivalem a urnas físicas distintas, falhas físicas independentes, votos ou perda de votos. O conjunto abrange apenas os dois literais definidos; não representa todas as mensagens de erro possíveis da urna. A causa e o impacto operacional permanecem indeterminados. O contraste entre os turnos e a concentração entre turnos/no dia 2T motivam esclarecimentos sobre a rotina GAP, estados da mídia, recuperação e controles de integridade. O estudo dos identificadores de MR é uma frente separada; este complemento não estabelece correlação com IDs repetidos.

## Reprodução

A partir desta pasta, com Python 3 e os arquivos públicos da edição 18N.15 no diretório irmão:

```sh
python3 verificar.py
python3 verificar.py --self-test
sha256sum -c SHA256SUMS.txt
```

O verificador valida os SHA-256 dos três insumos, recalcula o agregado por período, compara as chaves entre as tabelas de literais e escopo, verifica cobertura e controles do dia do turno-fonte e confere a tabela publicada [TOTAIS_POR_PERIODO.csv](TOTAIS_POR_PERIODO.csv). Controles faltantes ou dados incoerentes impedem aprovação. Não requer credenciais nem download nacional.

## Proveniência

- Commit de base: [`1bf40c89dd5eb72598dee33bc6e7a9ddb8e2be3e`](https://github.com/adilmarchagas-lab/auditoria-eleicoes-2026/commit/1bf40c89dd5eb72598dee33bc6e7a9ddb8e2be3e).
- [18N.15 R1 revisada — relatório e método](../mensagens-r1/README.md) e [proveniência](../mensagens-r1/dados/PROVENIENCIA.json).
- SHA-256 do insumo LITERAIS_UNICOS.csv: `e5cfbc22ffe6a4c5207fe6da21a1812999ba8b67999d59d5f03a692c00476729`.
- SHA-256 do insumo LITERAIS_ESCOPO.csv: `0547f2ca2fc4e42ccfe049591c06ea4eb15549b1839b33574724a83273a06ca3`.
- SHA-256 do insumo COBERTURA_POR_LOTE.csv: `b637a31cb20e7f5b68f130eeaab66de671b32a27d8dd18931f3fe0707759d1fa`.
- [Relatório integrado 18N.7 R2](../RELATORIO.md); [Relatório I — identificadores](../identificadores-r1/README.md).
- [Portal MR](https://adilmarchagas-lab.github.io/auditoria-eleicoes-2026/mr/#universo-mensagens).

O resultado é complementar à edição histórica e não substitui sua metodologia, referências ou ressalvas.
