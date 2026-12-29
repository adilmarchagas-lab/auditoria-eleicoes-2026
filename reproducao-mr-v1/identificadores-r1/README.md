# Relatório I — Identificadores de mídias de resultado nos dois turnos

**Desenvolvimento Adilmar Chagas • OIE • ACUrna / V7** | 22/12/2026 | R1

Complemento independente ao relatório integrado 18N.7 R2. O estudo de identificadores, a análise de códigos de erro e o futuro cruzamento são documentos distintos.

## Complemento de 29/12/2026 — votação presidencial

[Relatório complementar R1, tabelas de 924 seções e consolidação por UF](../identificadores-votacao-r1/README.md). Cruzamento tabular com a V04B dos dois turnos; 42 pares de serial coincidente, 389 seções com votação nominal individualizada de todos os candidatos no 1T e 535 pendentes desse detalhamento. Complemento distinto do censo e da análise de mensagens A/B.

## Arquivos para consulta e reprodução

- [Relatório técnico PDF (13 páginas)](OIE_V7_RELATORIO_MR_ID_DOIS_TURNOS_R1.pdf)
- [Acervo completo R1 (ZIP)](OIE_V7_MR_ID_DOIS_TURNOS_ACERVO_R1.zip) — preservado byte a byte da entrega original.
- [Código histórico e referências de execução (ZIP)](OIE_V7_MR_ID_DOIS_TURNOS_CODIGO_PUBLICO_R1.zip) — motores do censo e 18N.16–18N.18, incluindo dependências relevantes e proveniência. Os motores com configuração privada tiveram IDs do Drive e e-mail substituídos por marcadores de configuração.
- [286 seriais](18N18/SERIAIS_286.csv) · [1.113 ocorrências](18N18/OCORRENCIAS.csv) · [42 pares de seção](18N16/CASOS_42.csv) · [19 seriais ADH](ADH_19.csv).
- [Resumo 18N.18](18N18/RESUMO.json) · [329 recuos e quatro ajustes confirmados](RELOGIO_329_RECUOS_E_4_AJUSTES_ADH.json) · [confronto suplementar SP2](CONFRONTO_SUPLEMENTAR_SP2.json) · [proveniência](PROVENIENCIA.json).
- [Portal público do MR](https://adilmarchagas-lab.github.io/auditoria-eleicoes-2026/mr/#identificadores).

O ZIP de evidências contém todos os produtos selecionados, incluindo 981 provas estruturadas sanitizadas, as tabelas de cobertura, os controles de integridade, o relatório e sua metodologia. As tabelas destacadas acima são cópias para consulta rápida; o conjunto integral e seu manifesto estão dentro do ZIP.

## Resultados e limites

| Indicador | Resultado |
|---|---:|
| Logs lidos no censo nacional | 998.354 |
| Identificadores textuais comuns aos dois períodos | 286 |
| Identificadores com pelo menos uma geração comum | 285 |
| Seriais registrados em mais de um número de urna | 269 |
| Logs do recorte relidos | 981 |
| Ocorrências classificadas | 1.113 |
| Seriais com início ADH associado nos dois períodos | 19 |
| Pares de seção com coincidência | 42 |
| Confronto suplementar com a 18N.15 | 84/84 |

Sem início VOTA associado ao mesmo serial nos dois períodos no recorte. ADH nos dias de votação dos dois turnos: dois casos em MT e SP. Os resultados não comprovam reutilização física irregular nem alteração de votos; requerem esclarecimento documental sobre identificação de mídia, finalidades auxiliares e alcance da vedação do art. 107 da [Resolução TSE nº 23.751/2026](https://www.tse.jus.br/legislacao/compilada/res/2026/resolucao-no-23-751-de-26-de-fevereiro-de-2026?texto=compilado).

## Recontagem local

Baixe e extraia o ZIP de evidências em uma pasta nova. Dentro da pasta extraída execute:

```sh
python verificar.py
```

A verificação é local e não requer Colab, Drive ou credenciais. Os hashes e contagens confirmam consistência dos produtos exportados, não correspondem à reexecução integral dos logs oficiais.

### SHA-256

| Arquivo | SHA-256 |
|---|---|
| PDF | `0d88ab803ab5fdb116fce56f890e6ca8389e693c00ea85917f5cb1682528e599` |
| ZIP de evidências | `660d56c475e83600f70b8cdccae71f38407ab74d93b9f5fc25f2eb095e219713` |
| ZIP de código histórico | `17914693aa5f4fd1f9650fc0c4d04a9f1836541028871686ebdc6d6b1aa264fc` |

O manifesto interno do ZIP registra os arquivos integrais da edição. A reprodução nacional a partir dos insumos requer os arquivos públicos do TSE, suas âncoras e referências históricas correspondentes. O PDF de recuos fornecido pela equipe é referenciado por hash; sua extração técnica está no acervo. Não são republicados logs brutos integrais, identificadores privados de acesso ao Drive, credenciais ou dados de eleitores. A interpretação normativa permanece sujeita aos esclarecimentos das autoridades competentes.

Contribuições técnicas podem ser enviadas pelas Issues do repositório sem incluir dados pessoais.
