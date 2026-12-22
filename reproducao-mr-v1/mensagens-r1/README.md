# Relatório técnico 18N.15 — mensagens da mídia de resultado

**Auditoria Eleições 2026 · Observatório Independente Eleitoral (OIE)**

V7 · Edição pública R1 · Base `18N15_R1_20261221`

[Relatório em PDF](OIE_V7_18N15_RELATORIO_MENSAGENS_MR_R1.pdf) · [Acervo técnico](dados/) · [Verificador](verificar.py) · [Manifesto SHA-256](SHA256SUMS.txt)

## Síntese técnica

A mensagem A, “Problema ao desmontar a MR”, aparece com frequência imediatamente antes da **solicitação** de início do VOTA no segundo turno. Na releitura dirigida, houve também 16 sessões em que o VOTA começou efetivamente sem que A aparecesse entre o reconhecimento da mídia de resultado (MR) e o início do aplicativo. [Tabela de adjacência](dados/ADJACENCIA_EVENTOS.csv) · [Tabela de sessões](dados/SESSOES_MR_METADADOS.csv)

Nas 47 ocorrências relidas da mensagem B, “Falha ao desmontar mídia de resultado”, o registro anterior já indicava **falha na execução do VOTA do segundo turno**. B apareceu com o número `19`. Todas as sequências relidas apresentaram uma nova ligação e, depois, um início do VOTA no mesmo dia. A origem da falha de execução e o significado do número `19` dependem de esclarecimento técnico. [Seções com B no principal](dados/SECOES_COM_B_NO_PRINCIPAL.csv) · [Releitura das 47 ocorrências](dados/RELEITURA_B.csv)

## Cobertura e critérios

A execução da 18N.15 processou **998.354 logs em 56 de 56 lotes UF-turno**, sem registros na tabela de pendências. As 60 seções identificadas como SA no inventário ficaram fora da releitura. As 168 comparações por lote com a referência R3, relativas à quantidade de logs lidos e às ocorrências de A e B no dia do turno correspondente, coincidiram. A conferência do pacote verificou ainda o SHA-256 do ZIP e dos 73 arquivos listados em seu manifesto. [Proveniência da execução](dados/PROVENIENCIA.json) · [Cobertura e controle R3 por lote](dados/COBERTURA_POR_LOTE.csv)

Para vincular uma mensagem a uma solicitação, o programa procura nos cinco registros físicos seguintes, em até cinco segundos, no mesmo equipamento e dentro de uma sequência contínua do aplicativo GAP. Uma troca de aplicativo, um recuo do relógio ou determinados marcos de encerramento interrompem a procura. O programa identifica o início do VOTA por um marcador próprio, emitido pelo VOTA. [Termo de fechamento e metodologia R3](../RELATORIO.md) · [Tabelas de adjacência](dados/ADJACENCIA_EVENTOS.csv)

Os resultados abaixo distinguem ocorrências, sessões e seções-turno. Uma seção pode conter mais de uma ocorrência ou sessão. As contagens do log principal usam o identificador de equipamento efetivado no BWEB. Os registros de fragmentos históricos aparecem quando indicado. [Tabela por escopo de log](dados/LITERAIS_ESCOPO.csv)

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

## Limites da interpretação

Os registros permitem comparar a ordem e o intervalo entre marcos observáveis. O texto de A e B e a ordem dos eventos deixam em aberto o estado físico da mídia, a causa da falha de execução e os efeitos na operação da seção. A etapa 18N.15 trata dos logs de transição entre GAP e VOTA. O estudo de identificadores de MR tem evidências próprias e o cruzamento entre os dois estudos exige uma análise específica. [Relatório integrado de MR](https://github.com/adilmarchagas-lab/auditoria-eleicoes-2026/blob/main/reproducao-mr-v1/RELATORIO.md) · [Relatório I — Identificadores de MR](https://github.com/adilmarchagas-lab/auditoria-eleicoes-2026/tree/main/reproducao-mr-v1/identificadores-r1)

## Quesitos técnicos ao Tribunal Superior Eleitoral

Para subsidiar a interpretação dos logs eleitorais, solicita-se esclarecimento sobre as mensagens abaixo na versão `10.23.0.0` do GAP e sobre eventuais diferenças por modelo de urna.

1. **Mensagem A.** Qual condição do software gera “Problema ao desmontar a MR”? Que estado ou resultado da operação a frase representa e qual ação o GAP executa em seguida?
2. **Sessões com e sem A.** Qual procedimento pode explicar que a mesma versão do GAP, em sessões do mesmo equipamento com serial e geração de mídia coincidentes nos logs, registre A em algumas sessões e chegue à solicitação do VOTA sem A em outras? Há temporizadores ou registros intermediários que permitem distinguir essas sequências?
3. **Mensagem B e número 19.** Qual tabela, componente ou interface define o número `19` registrado em “Falha ao desmontar mídia de resultado (19)” na rotina `DesmontarMRSemDesabilitar()`? Qual condição gera o retorno e quais estados da MR são compatíveis com ele?
4. **Falha de execução anterior a B.** Nos trechos que registram primeiro “Falha na execução do aplicativo” e depois B, quais registros permitem identificar a causa da falha inicial? Qual é a relação documentada entre a falha de execução, a chamada de desmontagem e a orientação de desligar e ligar a urna?
5. **Início posterior e contingência.** Quais marcadores demonstram a transição da solicitação de início para o funcionamento do VOTA? Há registros oficiais complementares para verificar a hora de abertura, o eventual acionamento de contingência ou a substituição de equipamento nas seções com B no dia do segundo turno?

Solicita-se, quando disponível, a indicação do manual, catálogo de mensagens ou nota técnica aplicável, com versão e referência suficientes para conferência independente.


## Acervo e verificação

| Conteúdo | Arquivo no GitHub |
|---|---|
| Cobertura, benchmark R3, fontes ZIP e EA18 | [COBERTURA_POR_LOTE.csv](dados/COBERTURA_POR_LOTE.csv) |
| Ocorrências por UF, principal e histórico | [OCORRENCIAS_POR_UF.csv](dados/OCORRENCIAS_POR_UF.csv) |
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

Os sete agregados copiados da execução nacional mantêm os bytes de origem. As tabelas derivadas expõem totais, chaves administrativas de seção-turno, carimbos ou intervalos operacionais e referências de integridade. O acervo público contém agregados e evidências selecionadas. A reexecução integral da leitura nacional depende dos arquivos originais referenciados na proveniência. [Proveniência](dados/PROVENIENCIA.json)
