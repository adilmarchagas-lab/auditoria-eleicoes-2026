# Relatório técnico complementar — mídia de resultado (V7 18N.15)

**Auditoria Eleições 2026 · Observatório Independente Eleitoral (OIE)**

Edição pública R1 revisada · Base de execução `18N15_R1_20261221`

[Relatório em PDF](OIE_V7_18N15_RELATORIO_MENSAGENS_MR_R1.pdf) · [Acervo técnico](dados/) · [Verificador](verificar.py) · [Manifesto SHA-256](SHA256SUMS.txt)

## Síntese técnica

**Fechamento da releitura com ressalvas.** A etapa 18N.15 releu 998.354 LOG.JEZ em 56 lotes e reconciliou, por seção-turno, os eventos A e B do dia do turno de origem com a referência R3. No fechamento publicado, os 168 controles agregados de cobertura e literais coincidiram. A extensão metodológica é a reconstrução da transição entre GAP e VOTA, com critérios distintos para solicitação ao INIT e início efetivo do aplicativo. [Cobertura por lote](dados/COBERTURA_POR_LOTE.csv) · [Proveniência](dados/PROVENIENCIA.json)

**Achados da releitura dirigida.** A ausência de A após o reconhecimento da mídia foi confirmada em 16 sessões com início efetivo do VOTA. A verificação dos dois A sem vínculo explicou o limite da janela automática. Nas 47 ocorrências de B relidas, a falha de execução do VOTA é registrada na linha anterior. A causa da falha e o significado do número `19` permanecem indeterminados no escopo dos arquivos examinados. [Releitura de A](dados/RELEITURA_A_SEM_VINCULO.csv) · [Sessões sem A](dados/RELEITURA_SESSOES_SEM_A.csv) · [Releitura de B](dados/RELEITURA_B.csv)

**Enquadramento na V7.** A estrutura acompanha o relatório integrado de MR 18N.7 R2, com universo e critérios antes dos resultados, confronto com a referência, recortes geográfico e operacional, releituras e cadeia de evidências. O inventário geral e a apresentação das ressalvas seguem o fechamento editorial da V7. O protocolo do Relatório I orienta a distinção entre aplicativo declarado na mídia, solicitação e início observado. [Relatório V7](../../consulta-r1/V7_RELATORIO_EDICAO_PUBLICA_CANDIDATA_R1.pdf) · [18N.7 R2](../documentos/V7_18N7_RELATORIO_INTEGRADO_OIE_MR_R2.pdf) · [Relatório I](../identificadores-r1/OIE_V7_RELATORIO_MR_ID_DOIS_TURNOS_R1.pdf)

## Universo, fontes e unidades de contagem

| Turno de origem | Inventário R3 | SA fora da releitura | LOG.JEZ relidos | Via ZIP | Via EA18 |
|---|---:|---:|---:|---:|---:|
| 1º turno | 499.207 | 31 | 499.176 | 497.755 | 1.421 |
| 2º turno | 499.207 | 29 | 499.178 | 498.322 | 856 |
| **Total** | **998.414** | **60** | **998.354** | **996.077** | **2.277** |

Os 56 lotes correspondem a 27 unidades federativas e ao exterior (`ZZ`) em cada turno. A chave seção-turno vincula a releitura ao inventário. A incidência por seção usa o total lido no turno pertinente. Eventos, sessões e chaves de seção-turno são unidades distintas e podem se repetir em um mesmo equipamento. [Cobertura por lote](dados/COBERTURA_POR_LOTE.csv) · [Inventário e fechamento V7](../../consulta-r1/V7_RELATORIO_EDICAO_PUBLICA_CANDIDATA_R1.pdf)

### Unidades de medida

| Termo | Regra de leitura nesta edição |
|---|---|
| LOG.JEZ e LOGD | Pacote fonte e registro principal dentro do pacote. Os arquivos aninhados formam o escopo histórico. |
| BWEB | Boletim de Urna da Web, referência usada pela R3 para o identificador da urna efetivada. A análise de início e adjacência usa esse identificador no LOGD principal. |
| A e B | A busca usa os literais “Problema ao desmontar a MR” e “Falha ao desmontar mídia de resultado”. B é procurada nas duas codificações previstas pelo motor. |
| Evento único | Linha deduplicada por SHA-256 dentro do LOG.JEZ para cada literal e período. O total por escopo preserva a classificação em principal e histórico. |
| Evento físico do principal | Ocorrência em uma linha física do LOGD do equipamento efetivado, usada nas tabelas de adjacência. |
| Período e turno-fonte | Período é a data registrada na linha. Turno-fonte é o lote de origem do LOG.JEZ. Um arquivo do segundo turno pode carregar registros com data do primeiro. |
| Sessão | Trecho delimitado por marcos observáveis do GAP. Os resultados identificam destino solicitado, fechamento da janela e início observado. |

As datas de corte são 4 e 25 de outubro de 2026. Os períodos são antes do primeiro turno, dia do primeiro turno, entre os turnos, dia do segundo turno e após o segundo turno. As horas permanecem no relógio do registro. O cálculo separa equipamentos, preserva recuos detectados e evita interpretar hora de log como hora oficial nacional de votação. [Literais únicos](dados/LITERAIS_UNICOS.csv) · [Literais por escopo](dados/LITERAIS_ESCOPO.csv) · [Regras temporais do Relatório I](../identificadores-r1/OIE_V7_RELATORIO_MR_ID_DOIS_TURNOS_R1.pdf)

## Protocolo de leitura e classificação

| Controle | Procedimento aplicado na 18N.15 |
|---|---|
| Referência por lote | A tabela de seções R3 tem seu SHA-256 conferido antes da leitura. O alvo conserva chave, turno, identificador BWEB e as contagens A/B da referência. |
| Aceitação do arquivo | O SHA-256 do LOG.JEZ precisa coincidir com o valor R3 para a seção-turno. A recuperação pela fonte EA18 segue a mesma exigência. Um ZIP de origem divergente só contribui com membros cujo hash individual confere. |
| Reconciliação por seção | Os literais únicos no dia do turno-fonte são recontados em todos os fragmentos e comparados com os valores A/B de R3. A consolidação exige 56 lotes completos e a cobertura integral dos 998.354 LOGs esperados. |
| Vínculo direto | Busca pela solicitação ao INIT nas cinco linhas físicas seguintes, com diferença de zero a cinco segundos, no mesmo GAP e no mesmo identificador. Mudança de aplicativo ou identidade, recuo, novo reconhecimento, novo A e marcos de finalização ou início interrompem a procura. |
| Adjacência | Solicitação na linha física seguinte e no mesmo segundo. Os casos dentro da janela, mas fora desse critério, são classificados como vinculados sem adjacência. |
| Sessão GAP ampla | Início explícito, mudança de data, recuo, marcos de ligação ou desligamento, finalização e início do aplicativo delimitam a sessão. Janelas sem fechamento são identificadas separadamente. |
| Início efetivo | O VOTA precisa emitir o próprio marcador de início. O motor associa início observado à solicitação anterior em até 120 segundos, respeitando os limites da sessão. |
| Recorte de metadados | Aplica o critério 18N.14. Os campos de geração são procurados em até 12 linhas do cabeçalho. A geração declarada deve ser posterior a 4/10, até 25/10 e anterior ou simultânea à observação. O grupo exige serial válido, computador registrado, VOTA presente e reconhecimento explícito de MR 2T. A é avaliada após esse reconhecimento. |

A versão e o modelo usados nas tabelas correspondem aos marcadores observados no log. Os agregados conservam as janelas incompletas. A opção de recontagem local confere as tabelas e as âncoras publicadas. O motor da execução nacional e o verificador público são componentes distintos. [Adjacência](dados/ADJACENCIA_EVENTOS.csv) · [Sessões GAP](dados/SESSOES_GAP.csv) · [Sessões de metadados](dados/SESSOES_MR_METADADOS.csv) · [Proveniência do motor](dados/PROVENIENCIA.json)

## Confronto com o fechamento V7 e R3

| Controle | Referência V7/R3 | Resultado 18N.15 | Estado |
|---|---:|---:|---|
| LOG.JEZ VOTA lidos no 1º turno | 499.176 | 499.176 | Confere |
| LOG.JEZ VOTA lidos no 2º turno | 499.178 | 499.178 | Confere |
| A no dia do 1º turno, fontes 1T | 1 | 1 | Confere |
| B no dia do 1º turno, fontes 1T | 0 | 0 | Confere |
| A no dia do 2º turno, fontes 2T | 531.983 | 531.983 | Confere |
| B no dia do 2º turno, fontes 2T | 212 | 212 | Confere |
| Três campos em cada um dos 56 lotes | 168 | 168 | Confere |

O confronto soma logs lidos e eventos únicos A e B no dia do turno-fonte. O relatório integrado registra 531.987 linhas brutas de A no segundo turno, correspondentes a 531.983 eventos únicos. Este confronto usa a contagem de únicos. Os 84 controles dos 28 lotes do segundo turno integram os 168 desta edição, com métricas definidas acima. O cotejo de 84 campos do relatório 18N.7 R2 entre OIE e V7 usou incidência de seções A e B e tem seu próprio quadro. [Fechamento R3 por lote](../dados/R3_POR_LOTE.csv) · [Comparação OIE × V7](../dados/COMPARACAO_OIE_UF_2T.csv) · [Cobertura 18N.15](dados/COBERTURA_POR_LOTE.csv)

## Comparativo geográfico do dia do segundo turno

O quadro mostra os eventos da releitura e conserva, em colunas próprias, as incidências por seção do relatório integrado. A incidência A usa somente as seções VOTA lidas no segundo turno, excluindo SA. As duas colunas de eventos incluem principal e histórico do turno-fonte. [Confronto V7 × 18N.15 por UF](dados/CONFRONTO_V7_18N15_2T.csv) · [Fonte de seções A e B](../dados/COMPARACAO_OIE_UF_2T.csv)

| UF | Logs 2T | Seções A (V7) | A / logs (V7) | Eventos A (18N.15) | Seções B (V7) | Eventos B (18N.15) |
|---|---:|---:|---:|---:|---:|---:|
| AC | 2.270 | 2.259 | 99,52% | 2.386 | 0 | 0 |
| AL | 7.101 | 7.081 | 99,72% | 7.598 | 6 | 6 |
| AM | 8.157 | 8.107 | 99,39% | 8.543 | 2 | 2 |
| AP | 1.914 | 1.914 | 100,00% | 2.015 | 0 | 0 |
| BA | 35.476 | 35.463 | 99,96% | 39.126 | 20 | 20 |
| CE | 23.765 | 23.764 | 100,00% | 25.384 | 9 | 9 |
| DF | 6.969 | 6.748 | 96,83% | 7.297 | 3 | 3 |
| ES | 9.844 | 9.814 | 99,70% | 10.429 | 5 | 5 |
| GO | 15.686 | 15.570 | 99,26% | 16.613 | 3 | 3 |
| MA | 18.093 | 18.072 | 99,88% | 19.505 | 4 | 4 |
| MG | 52.062 | 52.041 | 99,96% | 55.304 | 10 | 10 |
| MS | 7.106 | 7.096 | 99,86% | 7.509 | 5 | 5 |
| MT | 8.287 | 8.284 | 99,96% | 8.828 | 3 | 3 |
| PA | 20.827 | 20.800 | 99,87% | 22.425 | 22 | 22 |
| PB | 10.712 | 10.688 | 99,78% | 11.482 | 2 | 2 |
| PE | 21.418 | 21.408 | 99,95% | 23.000 | 14 | 14 |
| PI | 10.225 | 10.200 | 99,76% | 10.868 | 1 | 1 |
| PR | 27.142 | 26.964 | 99,34% | 28.937 | 8 | 8 |
| RJ | 37.675 | 37.610 | 99,83% | 40.228 | 9 | 9 |
| RN | 8.115 | 8.097 | 99,78% | 8.669 | 0 | 0 |
| RO | 4.698 | 4.632 | 98,60% | 4.832 | 0 | 0 |
| RR | 1.519 | 1.519 | 100,00% | 1.612 | 0 | 0 |
| RS | 27.547 | 27.445 | 99,63% | 28.831 | 7 | 7 |
| SC | 17.326 | 17.321 | 99,97% | 18.348 | 9 | 9 |
| SE | 5.923 | 5.923 | 100,00% | 6.347 | 1 | 1 |
| SP | 103.656 | 103.278 | 99,64% | 109.999 | 68 | 68 |
| TO | 4.384 | 4.381 | 99,93% | 4.551 | 0 | 0 |
| ZZ | 1.281 | 1.223 | 95,47% | 1.317 | 1 | 1 |
| **Total** | 499.178 | 497.702 | 99,70% | 531.983 | 212 | 212 |

O primeiro turno conserva um evento A em SC1 e zero B em fontes 1T no respectivo dia. O carimbo de 4/10 também aparece em 19 linhas A de fontes 2T. Essas linhas preservam a origem 2T na tabela e ficam fora da comparação de incidência do primeiro turno. [Literais por turno-fonte e período](dados/LITERAIS_UNICOS.csv)

## Distribuição por UF e período

Os registros de A e B na tabela abaixo pertencem ao log principal do equipamento efetivado. As colunas de cobertura contam logs por lote de origem. As colunas de mensagens usam o período do carimbo da linha. `ZZ` identifica o exterior. A tabela ampliada inclui ocorrências de fragmentos históricos por UF e período. [Ocorrências por UF](dados/OCORRENCIAS_POR_UF.csv) · [Cobertura dos 56 lotes](dados/COBERTURA_POR_LOTE.csv)

| UF | Logs 1T | Logs 2T | A entre turnos | A no dia 2T | B entre turnos | B no dia 2T | Seções-turno com B |
|---|---:|---:|---:|---:|---:|---:|---:|
| AC | 2.270 | 2.270 | 4.626 | 2.376 | 0 | 0 | 0 |
| AL | 7.101 | 7.101 | 14.719 | 7.509 | 15 | 6 | 21 |
| AM | 8.157 | 8.157 | 16.852 | 8.478 | 6 | 2 | 8 |
| AP | 1.914 | 1.914 | 2.261 | 2.008 | 0 | 0 | 0 |
| BA | 35.476 | 35.476 | 78.536 | 38.349 | 34 | 20 | 54 |
| CE | 23.765 | 23.765 | 47.989 | 25.133 | 15 | 9 | 24 |
| DF | 6.969 | 6.969 | 14.693 | 7.220 | 1 | 3 | 4 |
| ES | 9.844 | 9.844 | 30.116 | 10.287 | 7 | 5 | 12 |
| GO | 15.686 | 15.686 | 32.846 | 16.461 | 8 | 3 | 11 |
| MA | 18.093 | 18.093 | 36.417 | 19.244 | 12 | 4 | 16 |
| MG | 52.060 | 52.062 | 106.122 | 54.777 | 37 | 10 | 47 |
| MS | 7.106 | 7.106 | 13.887 | 7.444 | 9 | 5 | 14 |
| MT | 8.287 | 8.287 | 16.809 | 8.750 | 8 | 3 | 11 |
| PA | 20.827 | 20.827 | 44.949 | 22.165 | 38 | 22 | 56 |
| PB | 10.712 | 10.712 | 21.815 | 11.286 | 12 | 2 | 14 |
| PE | 21.418 | 21.418 | 45.198 | 22.730 | 31 | 13 | 44 |
| PI | 10.225 | 10.225 | 19.559 | 10.749 | 11 | 1 | 12 |
| PR | 27.142 | 27.142 | 59.711 | 28.508 | 21 | 8 | 29 |
| RJ | 37.675 | 37.675 | 95.157 | 39.732 | 34 | 8 | 42 |
| RN | 8.115 | 8.115 | 19.067 | 8.581 | 1 | 0 | 1 |
| RO | 4.698 | 4.698 | 10.894 | 4.792 | 0 | 0 | 0 |
| RR | 1.519 | 1.519 | 2.089 | 1.595 | 0 | 0 | 0 |
| RS | 27.547 | 27.547 | 83.085 | 28.543 | 16 | 7 | 23 |
| SC | 17.326 | 17.326 | 35.401 | 18.044 | 21 | 9 | 30 |
| SE | 5.923 | 5.923 | 12.223 | 6.233 | 6 | 1 | 7 |
| SP | 103.656 | 103.656 | 220.338 | 108.769 | 123 | 68 | 183 |
| TO | 4.384 | 4.384 | 9.100 | 4.542 | 0 | 0 | 0 |
| ZZ | 1.281 | 1.281 | 2.607 | 1.309 | 0 | 1 | 1 |
| **Total** | **499.176** | **499.178** | **1.097.066** | **525.614** | **466** | **210** | **664** |

No recorte do segundo turno, A soma 525.614 ocorrências no principal e 6.369 no histórico no dia da votação. Entre os turnos, são 1.097.066 no principal e 5.556 no histórico. Os eventos no primeiro dia, antes do primeiro turno e após o segundo permanecem no arquivo por escopo. Em particular, registros do dia do primeiro turno presentes em fontes de segundo turno preservam seu lote de origem. [Literais por lote e período](dados/LITERAIS_UNICOS.csv) · [Escopo dos registros](dados/LITERAIS_ESCOPO.csv)

## Modelos, períodos e marcos da transição

No recorte entre turnos e no dia do segundo turno, as tabelas de adjacência classificam todos os A e B do LOGD principal no aplicativo e fase GAP, com versão observada `10.23.0.0`. A tabela conta eventos físicos por modelo observado. A avaliação de incidência por modelo demandaria os denominadores de exposição de cada modelo e o controle de substituições de equipamentos. [Adjacência por modelo e período](dados/ADJACENCIA_EVENTOS.csv) · [Marcos operacionais](dados/MARCOS_OPERACIONAIS.csv)

| Modelo | A entre turnos | A no dia 2T | B entre turnos | B no dia 2T |
|---|---:|---:|---:|---:|
| UE2013 | 26.892 | 14.745 | 13 | 6 |
| UE2015 | 193.225 | 93.532 | 446 | 204 |
| UE2020 | 441.328 | 209.958 | 2 | 0 |
| UE2022 | 435.621 | 207.379 | 5 | 0 |
| **Total** | **1.097.066** | **525.614** | **466** | **210** |

No recorte estrito foram observadas 280.849 sessões fechadas UE2015 com solicitação e início do VOTA 2T. Em 16 delas, a mensagem A não foi registrada após o reconhecimento. O denominador é o de sessões que atenderam ao teste, com possíveis repetições de equipamento e mídia. [Sessões com metadados por modelo](dados/SESSOES_MR_METADADOS.csv)

## Janelas e sessões GAP

A classificação ampla usa os limites observáveis de sessão e inclui janelas abertas. O recorte estrito exige metadados de geração da mídia, reconhecimento da MR de segundo turno e os critérios de data aplicados pelo motor. O destino corresponde à solicitação registrada. O início efetivo é classificado separadamente. Nas tabelas, `ATUE` identifica o aplicativo de autoteste. [Sessões GAP](dados/SESSOES_GAP.csv) · [Sessões com metadados de MR](dados/SESSOES_MR_METADADOS.csv)

| Classe | Entre os turnos | Dia do segundo turno |
|---|---:|---:|
| GAP amplo, janela fechada | 1.659.340 | 526.323 |
| GAP amplo, janela aberta | 1.697.681 | 532.640 |
| Recorte estrito, VOTA solicitado e iniciado, com A após reconhecimento | 1.095.862 | 501.131 |
| Recorte estrito, VOTA solicitado e iniciado, janela fechada sem A | 12 | 4 |
| Recorte estrito, VOTA solicitado, A após reconhecimento, início sem marcador observado | 1.010 | 198 |
| Recorte estrito, ATUE solicitado e iniciado, janela fechada sem A | 508.631 | 53 |

As linhas do GAP amplo e as do recorte estrito correspondem a critérios sobrepostos. A planilha de sessões estritas preserva também as janelas incompletas e os destinos sem início observado. Os marcos operacionais ficam disponíveis por lote e período para cruzamentos reproduzíveis. [Sessões detalhadas](dados/SESSOES_MR_METADADOS.csv) · [Marcos operacionais](dados/MARCOS_OPERACIONAIS.csv) · [Métricas por lote](dados/METRICAS_POR_LOTE.csv)

## Mensagem A — “Problema ao desmontar a MR”

### Contagem nacional

Entre os turnos e no dia do segundo turno, houve **1.622.680 ocorrências de A no log principal**. A regra da 18N.15 vinculou **1.622.622 (99,996%)** a uma solicitação do VOTA do segundo turno e 56 a uma solicitação do VOTA do primeiro turno. Duas ocorrências ficaram sem vínculo. Entre os vínculos com o VOTA do segundo turno, **1.385.624** eram adjacentes, ou seja, a solicitação estava na linha seguinte e no mesmo segundo. [Tabela de adjacência](dados/ADJACENCIA_EVENTOS.csv)

### Releitura das duas ocorrências sem vínculo

| Lote e seção | Linha de A no LOGD | Intervalo de A até a solicitação do VOTA 2T |
|---|---:|---:|
| MA2, zona 87, seção 192 | 6.568 | 1 s, duas linhas adiante |
| SC2, zona 31, seção 62 | 6.667 | 5 s, duas linhas adiante |

Nas duas ocorrências, registradas entre os turnos, a linha imediatamente posterior a A foi “Urna desligada pela chave”, emitida pelo `INITJE`. A troca de aplicativo encerrou a procura automatizada. A linha seguinte voltou ao GAP e registrou a solicitação do VOTA 2T. A releitura confirmou os hashes dos dois `LOG.JEZ`, dos logs principais e das linhas de A. O primeiro início posterior do VOTA observado em cada log ocorreu após uma nova ligação da urna. [Evidências das duas releituras](dados/RELEITURA_A_SEM_VINCULO.csv)

Esse resultado esclarece por que as duas ocorrências ficaram sem vínculo pela regra original. O total nacional conserva o critério publicado. [Proveniência da edição](dados/PROVENIENCIA.json)

### Sessões com início do VOTA e sem A após o reconhecimento da mídia

A releitura dos 16 logs originais confirmou a sequência **reconhecimento da MR → solicitação do VOTA 2T → finalização do GAP → início efetivo do VOTA**. A ficou ausente nesse trecho em quatro sessões do dia da votação e em 12 entre os turnos. As 16 sessões ocorreram em urnas UE2015 com o GAP na versão `10.23.0.0`. Nas quatro seções com sessão sem A no dia do segundo turno, a contagem de A daquele dia também foi zero nas fontes examinadas. [Tabela de sessões](dados/SESSOES_MR_METADADOS.csv) · [Releitura das 16 sessões](dados/RELEITURA_SESSOES_SEM_A.csv)

Nos mesmos logs, a releitura encontrou 33 sessões com A e início do VOTA 2T, com o mesmo equipamento, modelo, versão do GAP, serial e data/hora de geração da mídia registrados. As 33 sessões comparáveis ocorreram em datas diferentes das 16 sessões sem A. [Sessões com A usadas na comparação](dados/SESSOES_COM_A_COMPARADAS.csv)

| Intervalo | 16 sessões sem A | 33 sessões com A |
|---|---:|---:|
| Reconhecimento da MR → solicitação do VOTA | 12–29 s, mediana de 27 s | 8–21 s, mediana de 14 s |
| Solicitação → início observado do VOTA | 21–22 s | 21–22 s |

A diferença de tempo observada se concentrou antes da solicitação do VOTA. As datas distintas das sessões deixam em aberto diferenças de contexto operacional. Os tempos são derivados dos carimbos locais dos registros. [Sessões sem A](dados/RELEITURA_SESSOES_SEM_A.csv) · [Sessões comparáveis com A](dados/SESSOES_COM_A_COMPARADAS.csv)

## Mensagem B — “Falha ao desmontar mídia de resultado”

### Contagem nacional e seleção para releitura

| Escopo do log | Entre os turnos | Dia do segundo turno | Total |
|---|---:|---:|---:|
| Principal, equipamento efetivado | 466 | 210 | **676** |
| Fragmentos históricos | 9 | 2 | **11** |
| Total | **475** | **212** | **687** |

As 676 ocorrências do log principal correspondem a **664 seções-turno em 23 lotes**. Nenhuma recebeu vínculo com uma solicitação na janela de cinco linhas e cinco segundos. Por modelo, o log principal registra 650 ocorrências em UE2015, 19 em UE2013, cinco em UE2022 e duas em UE2020. São contagens de eventos, com denominadores próprios para qualquer comparação de incidência por modelo. [Tabela de adjacência](dados/ADJACENCIA_EVENTOS.csv) · [Tabela por escopo](dados/LITERAIS_ESCOPO.csv)

A releitura examinou **47 ocorrências em 35 logs originais**, com cobertura dos 23 lotes, dos quatro modelos e das duas janelas de tempo. A seleção incluiu as 11 seções-turno com mais de uma ocorrência no log principal e as sete dos modelos UE2020 e UE2022. As demais foram escolhidas por modelo, período e lote. A amostra foi dirigida e serve à comparação de sequências. [Seções com B no principal](dados/SECOES_COM_B_NO_PRINCIPAL.csv) · [Amostra relida](dados/RELEITURA_B.csv)

### Sequência observada nos logs originais

1. O GAP registra uma tentativa de iniciar o aplicativo de eleição oficial do segundo turno.
2. O GAP registra, em nível `ERRO`, “Falha na execução do aplicativo”. Em todas as releituras, essa é a linha imediatamente anterior a B, registrada entre zero e dois segundos antes.
3. O GAP registra B, em nível `WHAT`, com o número `19` e a rotina identificada como `DesmontarMRSemDesabilitar()`.
4. Em 46 ocorrências há um registro de desligamento seguido de nova ligação antes do próximo início do VOTA. Na exceção, em PR2, a primeira nova ligação aparece antes do primeiro desligamento posterior registrado. Nas 47 ocorrências há uma nova ligação seguida de início do VOTA 2T no mesmo dia. Duas ocorrências no mesmo log compartilham o registro de início posterior, totalizando 46 inícios distintos.

Nos 11 casos relidos do dia da votação, B ocorreu antes do primeiro início do VOTA 2T daquele dia observado no mesmo equipamento. O intervalo de B até esse início foi de **5min57s a 16min13s**, com mediana de **6min38s**. O intervalo mede a distância entre marcadores do log. A duração da indisponibilidade ao público e eventual uso de contingência exigem registros de operação da seção. [Releitura das ocorrências B](dados/RELEITURA_B.csv)

## Integridade, proveniência e cadeia de evidências

| Produto | Papel no encadeamento |
|---|---|
| `V7_18N2_RESULTADOS.zip` (R3) | Referência de inventário, tabelas por lote, vínculo com BWEB e hashes individuais por seção-turno. |
| `V7_18N15_RESULTADOS_MR.zip` | Execução nacional com resumo, contagens, manifesto de 73 arquivos e versão do motor. O pacote e os 73 hashes do manifesto foram conferidos na preparação da edição pública. |
| Acervo por seção (ZIP) | A proveniência registra o SHA-256 de `V7_18N15_EVIDENCIAS_SECOES.zip`, referência dos produtos por seção do acervo de execução. |
| Releituras da edição pública | 53 LOG.JEZ recuperados do portal e cotejados com as referências do LOG.JEZ e do LOGD. A primeira e a terceira releituras guardam também o SHA-256 da linha literal. Os 53 logs correspondem a 65 registros de releitura. |
| Manifesto público | Fixa o PDF, a versão textual, o verificador e as tabelas. Sete agregados da execução conservam os bytes da origem. |

As fontes BA1 e BA2 são as recapturas fixadas em R3. A diferença em relação aos ZIPs históricos da Bahia permanece documentada no 18N.7 R2. A 18N.15 compara os hashes individuais com as âncoras R3 e conserva a origem ZIP ou EA18 nos totais de lote. Esse critério confirma correspondência de bytes com a referência usada na releitura. [Rastreabilidade da Bahia na V7](../RELATORIO.md#bahia-diferença-preservada-na-fonte-compactada) · [Proveniência e hashes completos](dados/PROVENIENCIA.json) · [Manifesto público](SHA256SUMS.txt)

## Fechamento e ressalvas

| Dimensão | Resultado e alcance |
|---|---|
| Cobertura e reconciliação | 56 lotes completos. Os totais de logs e de literais únicos A/B do dia do turno-fonte conferem com R3. |
| Transição de A | Forte associação com a solicitação do VOTA 2T no principal. As duas ausências de vínculo automático foram explicadas por uma troca de aplicativo na linha seguinte. |
| Início efetivo sem A | 16 sessões confirmadas. O contraste temporal com as sessões comparáveis está antes da solicitação. As datas diferentes limitam a atribuição causal. |
| Contexto de B | A amostra de 47 ocorrências registra falha de execução antes de B e início posterior no mesmo dia. A amostra é dirigida. A origem das falhas e a semântica de `19` ficam indeterminadas. |
| Interpretação eleitoral | O estudo caracteriza mensagens e marcos de aplicação. O estado físico da mídia, a abertura ao público e a eventual contingência exigem evidência operacional complementar. O cruzamento com os identificadores da MR conserva escopo próprio. |

O fechamento é computacional, no escopo dos arquivos lidos e das regras documentadas. O verificador público demonstra a consistência do acervo e a correspondência com as âncoras publicadas. A autenticação oficial dos resultados e a causalidade operacional extrapolam esse escopo. [Reprodução técnica da V7](../README.md) · [Relatório I de identificadores](../identificadores-r1/README.md)

## Acervo e verificação

| Conteúdo | Arquivo no GitHub |
|---|---|
| Cobertura, benchmark R3, fontes ZIP e EA18 | [COBERTURA_POR_LOTE.csv](dados/COBERTURA_POR_LOTE.csv) |
| Ocorrências por UF e confronto no dia do 2T | [OCORRENCIAS_POR_UF.csv](dados/OCORRENCIAS_POR_UF.csv) · [CONFRONTO_V7_18N15_2T.csv](dados/CONFRONTO_V7_18N15_2T.csv) |
| Distribuição de A e B por lote, período e escopo | [LITERAIS_UNICOS.csv](dados/LITERAIS_UNICOS.csv) · [LITERAIS_ESCOPO.csv](dados/LITERAIS_ESCOPO.csv) |
| Adjacência por destino, fase, modelo e versão | [ADJACENCIA_EVENTOS.csv](dados/ADJACENCIA_EVENTOS.csv) |
| Sessões, metadados de MR e marcos operacionais | [SESSOES_GAP.csv](dados/SESSOES_GAP.csv) · [SESSOES_MR_METADADOS.csv](dados/SESSOES_MR_METADADOS.csv) · [MARCOS_OPERACIONAIS.csv](dados/MARCOS_OPERACIONAIS.csv) |
| Registros por seção e amostra de B | [SECOES_COM_B_NO_PRINCIPAL.csv](dados/SECOES_COM_B_NO_PRINCIPAL.csv) · [RELEITURA_B.csv](dados/RELEITURA_B.csv) |
| Releituras de A e grupos comparáveis | [RELEITURA_A_SEM_VINCULO.csv](dados/RELEITURA_A_SEM_VINCULO.csv) · [RELEITURA_SESSOES_SEM_A.csv](dados/RELEITURA_SESSOES_SEM_A.csv) · [SESSOES_COM_A_COMPARADAS.csv](dados/SESSOES_COM_A_COMPARADAS.csv) |
| Referências SHA-256 e verificação | [PROVENIENCIA.json](dados/PROVENIENCIA.json) · [SHA256SUMS.txt](SHA256SUMS.txt) · [verificar.py](verificar.py) |

No checkout do [repositório da V7](https://github.com/adilmarchagas-lab/auditoria-eleicoes-2026), execute a conferência com Python 3 e a biblioteca padrão.

```sh
cd reproducao-mr-v1/mensagens-r1
python3 verificar.py
```

O verificador confere os hashes do manifesto, reconcilia as tabelas nacionais com as de UF e de seção-turno e reconta os recortes de releitura. Para comparar com arquivos públicos do TSE obtidos separadamente, informe `--logs /caminho/dos/logs` e nomeie os arquivos `LOTE-CHAVE.log.jez`, usando a chave textual de 13 dígitos da tabela. Com essa opção, o verificador compara o SHA-256 de cada LOG.JEZ fornecido, do LOGD principal e, nas releituras que registram a linha literal, da linha de A ou B. A saída informa quantos logs locais foram conferidos. [Código de verificação](verificar.py)

Os sete agregados copiados da execução nacional mantêm os bytes de origem. As tabelas derivadas expõem totais, chaves administrativas de seção-turno, carimbos ou intervalos operacionais e referências de integridade. O acervo público contém agregados e evidências selecionadas. A reexecução integral da leitura nacional requer o motor e os arquivos originais identificados na proveniência. [Proveniência](dados/PROVENIENCIA.json)
