# Terminal do mesário e registros históricos em mais de um pacote

## Terminal do mesário: fechamento nacional
*18M.2 R1.2–R1.6 | [S10]*

| Controle | Resultado |
| --- | --- |
| Inventário | 998.414 seções-turno; 56/56 lotes |
| VOTA | 998.354; 998.335 elegíveis ao indicador; 19 ressalvas |
| SA separados | 60 |
| Recuperação seletiva | 2.283/2.283 (CE2 239; MA1 1.422; MA2 622) |
| Provas dos membros | 4.566/4.566; 0 pendências de leitura/controle |
| Indicador principal LCD/LED | 4.563 seções-turno; 5.835 mensagens |
| Recorte LCD/LED qualquer ID | 4.755 seções-turno; 6.275 mensagens |

| Modelo | Base elegível | Seções LCD/LED | Por mil |
| --- | --- | --- | --- |
| UE2013 | 24.374 | 1.524 | 62,526 |
| UE2015 | 175.503 | 3.039 | 17,316 |
| UE2020 | 400.960 | 0 | 0 |
| UE2022 | 397.498 | 0 | 0 |
| AC URNA | 199.877 | 4.563 | 22,829 |
| Demais | 798.458 | 0 | 0 |

Indicador: mensagem LCD/LED na data, no mesmo ID do assinante, em VOTA elegível. Os grupos modelo e certificação sobrepõem-se. BEEP separado: 160 mensagens no recorte. Não equivale a inoperância, atraso confirmado ou causalidade da AC/modelo.

> **Solicitar especificação das mensagens LCD/LED/BEEP, versão de software, impacto operacional, medidas de recuperação e critérios de diagnóstico por modelo. A R1.6 atualiza o fechamento parcial registrado na V7 R2.**

## 19 casos VOTA: a origem dos fluxos
*R1.4/R1.5/R1.6 | [S10]*

| Classe de releitura | Casos |
| --- | --- |
| ID BWEB igual ao comparecimento; sem VOTA do assinante | 15 |
| ID BWEB igual, com registros de outros fluxos | 1 |
| Total igual, mas ID BWEB difere | 3 |
| Total | 19 |

Nos 19, o LOGD de raiz não contém registro literal de voto no dia; os registros constam de LOGD anexados. 96 referências lexicais: 42 prefixos específicos de contingência (20 detectada MV, 20 identificada urna, 2 urna de contingência) + 54 menções. Nenhum prefixo prova sozinho a materialização de substituição.

### Cruzamento com M10

253/5.235 com evento 18M.2 e hash comparável, todos conferentes; 4.982 sem hash no recorte de eventos. 72 casos no conjunto M10 têm o indicador principal (85 mensagens). Os 2 casos ES da revisão de 19 têm replays M10 conferentes.

> **Nove requerimentos completos aos TREs: AL 1, BA 1, ES 6, MS 1, PR 2, RJ 1, RN 1, SE 2, SP 4. Protocolos pendentes. Solicitar atas, designações, registros de substituição, recuperação, associação de fluxos e explicação literal.**

## Urnas em seções distintas: convergência de estudos
*Estudo recebido de 29/12 + M10 e 18M.2 | [S9, S10, S13]*

| Material recebido: universo próprio | Resultado reportado |
| --- | --- |
| Linhas abrangendo históricos | 8.016.795.488 |
| Números associados a seções distintas, Brasil | 424 no acervo; 360 dentro de pelo menos um turno |
| Registros de voto do dia em dois pacotes | 2 casos; linhas repetidas, uma seção atribuída em cada |
| Códigos MR com linha igual | 15 em 5 pares, 2T; 1 linha datada do dia 2T |
| Número final no BU brasileiro | 497.897 seções por turno, sem repetição reportada no teste |

### Santa Maria de Jetibá (ES), zona 9, seções 85 e 112

R1.5 reproduziu o SHA-256 idêntico do LOGD anexado ordinal 2 nos dois pacotes, coincidindo com o relatório recebido. São 304 registros V do fragmento comum; no pacote 85 há 612 V no total, 308 no ID BWEB; no pacote 112 há 304 V e zero no ID BWEB. Os cruzamentos BU/RDV/BWEB das duas seções conferem no M10. O material recebido associa o fragmento à seção 112 e descreve operações RED; isso exige confirmação documental.

SHA-256 comum: 0dd37a02c53a79a1e8c079055eb458d50171bcee4084a76382a47343f93e87de

> **Conclusão: cópia binariamente idêntica demonstrada no recorte. Não representa 304 votos computados duas vezes. Solicitar a justificativa da anexação, origem do histórico, atos de recuperação e a cadeia de custódia.**

## Teixeira de Freitas: por que o escopo importa
*BA, zona 183, seções 175 e 181 | [S9, S13]*

| Métrica na seção 175 | Quantidade | Fonte |
| --- | --- | --- |
| Comparecimento / BU / RDV presidente | 272 | S9/S13 |
| V total no pacote | 236 | S9/S13 |
| V total menos comparecimento | −36 | M10.20, métrica V único |
| V atribuíveis à própria seção | 136 | S13: 24 + 112 |
| V de outra seção no histórico | 100 | S13: atribuídos à seção 181 |
| Diferença por contexto próprio | −136 | S13: 136 menos 272 |
| V no ID BWEB | 112 | S9: ID final |

O relatório recebido aponta 100 eventos de voto idênticos nos pacotes de 175 e 181, atribuídos à seção 181, e descreve contingência. Uma consulta à matriz final M10 confirmou 236 V únicos, 112 no ID BWEB e comparecimento 272 na seção 175. Por escopo, −36 e −136 são diferenças distintas, não inconsistência aritmética entre estudos.

> **Solicitar atos de contingência/substituição e trilha de recuperação para explicar a lacuna dos registros próprios. Não inferir que a diferença de log representa votos perdidos, criados ou irregulares. O estudo de números repetidos tem universo próprio; não misturar 8 bilhões de linhas com a base OIE de LOG.JEZ.**
