# OIE | V7 — 18N.19 R1: Recorrência nacional de mensagens MR

**Desenvolvimento Adilmar Chagas · OIE | 23/12/2026**

Relatório técnico complementar à [validação nacional 18N.15](../mensagens-r1/README.md) e ao [universo completo de mensagens A/B](../universo-r1/README.md). Preserva as edições anteriores.

- [Portal público — Recorrência nacional MR](https://adilmarchagas-lab.github.io/auditoria-eleicoes-2026/mr/#recorrencia-mr)
- [Relatório técnico (37 páginas)](OIE_V7_18N19_RELATORIO_RECORRENCIA_MR_R1.pdf)
- [Consolidado por UF/exterior](dados/CONSOLIDADO_UF.csv)
- [145 urnas com 10+](dados/ALTA_RECORRENCIA_10MAIS.csv)
- [664 urnas com A e B](dados/AMBOS_A_B_PRINCIPAL.csv)
- [11 urnas com 2+ B](dados/B_2MAIS_PRINCIPAL.csv)
- [33 urnas com 10+ no dia 2T (principal)](dados/ALTA_RECORRENCIA_DIA2_PRINCIPAL_10MAIS.csv) · [210 urnas A e B no dia 2T (principal)](dados/AMBOS_A_B_DIA2_PRINCIPAL.csv)
- [101 seções-log com 10+ no dia 2T](dados/ALTA_RECORRENCIA_DIA2_LOG_10MAIS.csv) · [212 seções-log com A e B](dados/AMBOS_A_B_DIA2_LOG.csv)
- [Sete ressalvas LOG/BWEB](dados/RESSALVAS_LOG_BWEB.csv) · [distribuição principal](dados/DISTRIBUICAO_PRINCIPAL.csv) · [manifesto de insumos](dados/MANIFESTO_ENTRADAS.csv)

## Totais verificados

| Indicador | Principal: entre turnos + dia 2T | Principal: somente dia 2T | Log completo: somente dia 2T |
|---|---:|---:|---:|
| Seções / IDs BWEB inventariados | 499.178 | 499.178 | 499.178 |
| A + B | 1.623.356 | 525.824 | 532.195 |
| 2 ou mais mensagens | 496.844 | 21.884 | 23.554 |
| A e B | 664 | 210 | 212 |
| 10 ou mais | 145 | 33 | 101 |
| Máximo | 24 | 21 | 23 |

A = “Problema ao desmontar a MR”; B = “Falha ao desmontar mídia de resultado”. A atribuição ao principal exclui históricos aninhados e outras datas. O número de mensagens não equivale a falhas independentes, mídias ou votos alterados. Os sete casos de reconciliação LOG/BWEB com ressalva permanecem na base. A causa e o impacto operacional exigem avaliação própria. A recontagem é derivada: não constitui nova leitura nacional de LOG.JEZ nem homologação eleitoral.

## Acervo integral original: 52 arquivos

O ZIP de 50.740.018 bytes contém o PDF, universo de 499.178 linhas, 28 CSVs estaduais/exterior de 496.844 urnas com 2+, listas dos destaques, manifestos, chaves, hashes e scripts. Foi dividido **sem recompressão ou alteração** em 25 [partes](partes/). A página pública oferece download verificado em um único ZIP, montado no navegador.

**SHA-256 do ZIP original:** `a8a0a6051068f6c403227947f08bdd62c02f66d85e29e2f1b9d9903499e55dd2`.

Para reconstruir em computador, clone o repositório ou baixe seu arquivo pelo botão **Code → Download ZIP**, extraia-o e entre em `reproducao-mr-v1/recorrencia-r1`:

```sh
python3 verificar.py --reconstruir OIE_V7_18N19_ACERVO_RECORRENCIA_MR_R1.zip
```

O verificador confere tamanho e SHA-256 de cada parte e do arquivo integral, CRC, 51 hashes internos, correspondência do relatório e cópias de consulta, 28 anexos de UF, chaves/IDs únicos, listas de destaque, distribuições e todos os totais do consolidado. Sem opção, reconstrói temporariamente e elimina a cópia ao final. Use `--zip CAMINHO` para verificar ZIP já baixado. Requer apenas Python 3.

- [Manifesto das 25 partes](PARTES.json)
- [Verificador público](verificar.py)
- [Instruções da edição original e dicionário](LEIA_ME.md)
- [Recontagem histórica com insumos originais](recontar.py)

A reprodução primária exige os produtos e selos da 18N.15 e R3 conforme o manifesto de entradas; o acervo contém os produtos derivados necessários à conferência da recontagem, não os ZIPs eleitorais brutos. Nenhuma licença aberta é atribuída automaticamente. Correções e contribuição técnica por Issues.
