# MR × votação por seção — R1

**OIE — Observatório Independente Eleitoral | Desenvolvimento Adilmar Chagas | 26/12/2026**

Relatório de recontagem tabular das bases previamente processadas V7 18N.2, 18N.15 e V04B, com 499.178 seções pareadas (Brasil e exterior).

- [Relatório técnico (PDF, 11 páginas)](OIE_V7_RELATORIO_TECNICO_MR_VOTACAO_2026_R1.pdf)
- [Pacote de evidências (ZIP)](OIE_CONFERENCIA_MR_VOTOS_20261226.zip)
- [Portal MR](https://adilmarchagas-lab.github.io/auditoria-eleicoes-2026/mr/#votacao-mr)

## Recortes

| Recorte | Seções | Flávio Bolsonaro (2T) | Lula (2T) |
| --- | ---: | ---: | ---: |
| Sem A no equipamento principal em 25/10/2026, Brasil | 1.424 | 191.154 | 169.531 |
| Sem A/B no log completo no dia, Brasil | 1.418 | 190.105 | 168.990 |
| Sem A/B no principal, preparação + dia do 2º turno | 15 | 2.167 | 2.018 |

**A** = “Problema ao desmontar a MR”. **B** = “Falha ao desmontar mídia de resultado”. Os recortes não medem ausência de todos os erros, nem demonstram fraude ou alteração de votos. A composição municipal explica grande parte do contraste descritivo bruto: +4,79 p.p. sem ajuste e +0,09 p.p. frente à referência ponderada por município. Sete ressalvas de reconciliação LOG/BWEB foram preservadas (uma no recorte focal). Há uma diferença de 51 mensagens A entre os inventários confrontados, ainda não reconciliada.

## Reprodução

Extraia o ZIP e consulte `LEIA_ME.txt`. Reúna os 84 arquivos gzip identificados no manifesto `07_sha256_insumos.txt`; os insumos não estão incluídos no ZIP. O script `reproduzir.py` requer Python e pandas. Execute:

```bash
python reproduzir.py DIRETORIO_INSUMOS DIRETORIO_SAIDA
```

Verifique os arquivos publicados com:

```bash
sha256sum -c SHA256SUMS.txt
```

A recontagem é derivada de bases tabulares; não substitui a releitura integral dos LOG.JEZ originais nem constitui homologação institucional da eleição.
