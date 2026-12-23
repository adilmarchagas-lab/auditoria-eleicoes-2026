# Auditoria nacional da mídia de resultado (MR) — V7 18N.7 R2

**Desenvolvimento Adilmar Chagas • OIE** | 20/12/2026  
Edição pública integrada, computacionalmente concluída **com ressalvas**. Complementa a frente ACUrna, sem sobrescrever os relatórios e produtos anteriores.

## Relatórios e evidências

- [18N.19 R1 — Recorrência nacional de MR (23/12/2026)](recorrencia-r1/README.md) · [PDF de 37 páginas](recorrencia-r1/OIE_V7_18N19_RELATORIO_RECORRENCIA_MR_R1.pdf) · [Consolidado UF](recorrencia-r1/dados/CONSOLIDADO_UF.csv) · [Verificador](recorrencia-r1/verificar.py).
- [Complemento 18N.15 — Universo nacional A/B em todos os períodos (23/12/2026)](universo-r1/README.md) · [tabela de totais](universo-r1/TOTAIS_POR_PERIODO.csv) · [recontagem verificável](universo-r1/verificar.py).
- [18N.15 R1 revisada — Mensagens da mídia de resultado](mensagens-r1/README.md) · [PDF](mensagens-r1/OIE_V7_18N15_RELATORIO_MENSAGENS_MR_R1.pdf) · [Tabelas e recontagem](mensagens-r1/README.md#acervo-e-verificação).
- [Relatório técnico integrado da OIE (PDF, 12 páginas)](documentos/V7_18N7_RELATORIO_INTEGRADO_OIE_MR_R2.pdf) · [versão textual](RELATORIO.md).
- [Relatório original da equipe de 09/12/2026](documentos/Relatorio_MR_2026_vertical.pdf) · [fechamento V7 R1](documentos/V7_18N7_RELATORIO_FINAL_MR.pdf).
- [Proveniência dos documentos OIE e correspondência](dados/PROVENIENCIA_OIE.json) · [confronto dos 28 lotes](dados/COMPARACAO_OIE_UF_2T.csv).
- [56 lotes](dados/R3_POR_LOTE.csv) · [horas](dados/R3_HORAS.csv) · [fase operacional](dados/R3_FASE_OPERACIONAL.csv) · [recorte temporal técnico de 20.169 eventos](dados/N4_RECORTE_TECNICO_MR.csv.gz).
- [96 casos](dados/N4_REVISAO_96.csv) · [revisão LOG/identidade 42](dados/N5_REVISAO_LOG_ID_42.csv) · [8 casos residuais](dados/N6_CATALOGO_8.csv) · [quesitos técnicos](dados/N6_QUESTOES_TECNICAS_8.csv).
- [Termo de fechamento](dados/TERMO_FECHAMENTO.json) · [manifesto SHA-256](MANIFESTO_SHA256.json) · [verificador](VERIFICAR_MR.py).

| Indicador | 1º turno | 2º turno |
|---|---:|---:|
| Seções-turno VOTA lidas | 499.176 | 499.178 |
| Seções com “Problema ao desmontar a MR” | 1 | 497.702 |
| Eventos A brutos / únicos | 1 / 1 | 531.987 / 531.983 |
| Seções com “Falha ao desmontar mídia de resultado” | 0 | 212 |

A é registrada em 99,70% das seções de 2T. 12.651 seções aparecem no recorte amplo entre/após registros de voto, mas 39 eventos de mesma sessão reconstruída estão em arquivos históricos, e nenhum passa no recorte estrito do principal. 96/96 casos reconciliados BU/RDV/BWEB nos cargos comuns; oito diferenças de mensagens de LOG persistem (−106 registros, **não votos perdidos**). A causa das mensagens e das diferenças permanece indeterminada. Divergência de SHA-256 histórico da Bahia preservada.

## Conferência local (Python 3)

Clone o repositório ou baixe seu ZIP pelo botão Code. Entre nesta pasta:

```sh
cd reproducao-mr-v1
python3 VERIFICAR_MR.py
```

Verifica o manifesto da edição, 56 lotes, 84 comparações OIE × V7, reconta as 531.987 linhas do inventário anterior a partir do CSV, recorte temporal sanitizado, fases e casos. **Não** faz nova leitura de DAT/RDV, nem prova autenticidade ou completude dos arquivos oficiais.

O ZIP de referência foi fracionado sem alterar seus bytes (16 partes em `referencia/`). Para reconstruir o arquivo exato, com CRC e SHA-256 conferidos:

```sh
python3 VERIFICAR_MR.py --reconstruir V7_18N2_REFERENCIA_INVENTARIO_MR.zip
```

SHA-256 da referência: `8771e3f8722dc96fba283d634064a80bb5c793631dcd388255608b1cb7d2b548`.

## Código histórico e reexecução dos insumos

Os notebooks originais sem outputs estão em [codigo/](codigo/). Podem ser abertos no Colab; preservam a lógica e as âncoras originais. São registros da execução, não notebooks autônomos do pacote de consulta.

1. Estruture o acervo no Drive conforme a primeira célula de configuração de cada notebook (pastas Auditoria_2026, Logs_2026, Verificacao_V7_RETESTE_CERTIFICACAO). Adapte a raiz para seu próprio Drive; não use credenciais da OIE. Reconstrua o ZIP acima na pasta V7_ETAPA18N2_AUDITORIA_TEMPORAL_MR.
2. Insumos originais: pacotes oficiais ZIP de resultados/logs/RDV/VSC e BWEB, URLs, inventários e âncoras nos notebooks. Os arquivos disponíveis em Drive são conferidos; faltantes podem ser obtidos na fonte TSE permitida pelo motor. A 18N.2 é a releitura inicial; os aceleradores 6X/R2 e recuperação R3 são retomadas. A BA2 tem diagnóstico à parte. Comece com um lote (RR2 ou SE2) antes do processamento nacional.
3. A N4 espera o ZIP integral R3 com o hash histórico; N5 espera R3/N4; N6 espera R3/N4/N5. Os pins foram mantidos. Uma execução independente pode gerar bytes diferentes por timestamps ou republicações: preserve os seus arquivos e hashes, compare as métricas, e documente qualquer alteração de fonte/âncora. Não ignore falhas de hash; não há promessa de reexecução idêntica sem o acervo integral original.
4. O fechamento da publicação usa a tabela de 56 lotes e os resultados da N4–N6. O script de verificação pode ser executado sem Drive nem Colab. A leitura original integral foi concluída pelo projeto; reprodução integral por terceiros continua aberta.

## Limites do acervo e interpretação

O original de cinco páginas é preservado, com a fonte BRFacts indicada no próprio relatório. O inventário PDF de 5.283 páginas está representado pela extração tabular integral com hash do PDF e do ZIP em PROVENIENCIA_OIE.json; o PDF volumoso permanece no acervo original da equipe. A comparação amostral de 2022 e o perfil de 134 seções são declarações da fonte anterior não reexecutadas aqui. Os guias de treinamento não são republicados nem tratados como prova causal nesta edição.

Não estão neste repositório os ZIP brutos integrais da auditoria, registros de sequência individual de voto, autenticadores do recorte N4, nem dependências privadas. Os CSV públicos contêm eventos técnicos MR, agregados por seção e referência de arquivo/linha, e resultados agregados por cargo/opção. A publicação preserva os códigos, a referência estruturada e as evidências necessárias à **conferência dos resultados agregados**; não equivale a republicar cada byte dos insumos brutos. A fonte para reaquisição dos dados é a pública do TSE.

Os dados não demonstram, por si, interferência eletromagnética, adulteração de votos, fraude ou diagnóstico de falha física. Quesitos técnicos permanecem em aberto. A investigação sobre a matéria catalogada em 18N.3 constitui outra trilha.

Não se atribui licença aberta automaticamente. Contribuições e correções via Issues, sem dados pessoais ou cronologias individuais de voto.
