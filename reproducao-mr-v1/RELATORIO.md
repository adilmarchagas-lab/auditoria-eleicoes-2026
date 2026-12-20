# Relatório técnico integrado — MR (V7 18N.7 R2)

## Relatório técnico integrado Mídia de resultado (MR)

Desenvolvimento Adilmar Chagas • OIE  |  20 de dezembro de 2026

998.354 Seções-turno VOTA lidas (1T + 2T) · 497.702 Seções-turno com A (2T) · 531.983 Eventos A únicos (2T)

**Fechamento computacional com ressalvas** — Os resultados centrais do trabalho anterior da OIE foram reproduzidos em leitura própria. A presença das mensagens está documentada; causa, impacto operacional e alcance dos controles ainda exigem esclarecimentos. Não se identificou evidência de alteração de votos atribuível às mensagens.

Síntese técnica


### Síntese técnica

A mensagem “Problema ao desmontar a MR” aparece em 99,70% das seções com log no segundo turno. No primeiro turno, apenas uma seção registra a mesma frase. A segunda mensagem, “Falha ao desmontar mídia de resultado”, aparece em 212 seções do segundo turno.

A distribuição temporal é fortemente concentrada na inicialização. A separação de sessões e arquivos históricos altera a interpretação de ocorrências entre registros de voto ou depois do último registro. O contraste entre turnos é uma questão técnica relevante, sem que sua causa possa ser deduzida da frequência.

A revisão dirigida de 96 casos reconciliou BU, RDV e BWEB nos cargos comuns. Oito casos mantiveram diferença entre mensagens literais no LOG e comparecimento BWEB (−106 registros no total). A diferença não representa 106 votos perdidos.

Estrutura


### Estrutura

Escopo e método • confronto com documentos OIE • distribuição por UF • horários e fases • modelos e contexto • reconciliação • oito casos residuais • cadeia de evidências • quesitos e reprodução.

Edição integrada R2: complementa, sem substituir ou reatribuir, o relatório original de 09/12 e o fechamento V7 18N.7 R1.


## Leitura própria, não reaproveitamento de conclusões

O universo processado compreende os dois turnos e 28 unidades (27 UFs e exterior, ZZ), 56 lotes. São 998.414 registros no inventário, incluindo 60 registros SA separados do universo VOTA. Os denominadores das incidências são 499.176 seções-turno lidas no 1º turno e 499.178 no 2º turno.

| Sigla ou categoria | Uso nesta auditoria |
| --- | --- |
| MR / A / B | MR: mídia de resultado. A: “Problema ao desmontar a MR”. B: “Falha ao desmontar mídia de resultado”. Frases literais, medidas separadamente. |
| LOG.JEZ / DAT | Pacotes de registros e fragmentos principal e arquivados. Marcadores técnicos situam os eventos; um arquivo pode incluir sessões distintas. |
| BU / RDV / BWEB | Boletim de Urna, Registro Digital do Voto (agregado por cargo e opção) e base de boletins publicada. Comparados nos cargos comuns. |
| VSC | Vínculo e verificações de evidências conforme o motor; não é certificação integral de assinatura nesta publicação. |
| Seção-turno / ocorrência | A seção entra uma vez por mensagem e turno. Eventos brutos incluem cópias; únicos aplicam a identidade de evento usada no motor. |
| Janela e fases | Dia local registrado no LOG; fase do fragmento e fase operacional são critérios distintos. Relógios de equipamentos distintos não são fundidos. |

Protocolo


### Protocolo

18N.2: obtenção e leitura própria dos arquivos, checagens de integridade, identificação de mensagens e comparação com inventário anterior. R3: recuperação de pendências com fonte registrada, preservando checkpoints e relendo Bahia. N4: recontagem temporal e 96 casos. N5: normalização de legenda e revisão de LOG/identidade. N6: cronologia dos oito casos restantes. N7: consolidação e manifesto.

A janela é baseada no dia de votação registrado no equipamento; não se converte automaticamente horário da urna em horário oficial nacional. Eventos fora do dia foram preservados nos contadores de controle, mas não entram na incidência.


## O que foi confirmado e o que permanece distinto

Fontes anteriores: relatório “Mensagens nos logs de urna” (09/12/2026, 5 páginas, tabulações BRFacts e logs do TSE declarados) e inventário nacional “Problema ao desmontar a MR” (5.283 páginas, 531.987 linhas). A equipe OIE forneceu ambos. O relatório original é preservado como fonte histórica; esta edição incorpora as equivalências verificadas.

| Indicador | OIE anterior | V7 própria | Estado |
| --- | --- | --- | --- |
| A — seções 1T | 1 | 1 | Confere |
| A — seções 2T | 497.702 | 497.702 | Confere |
| A — brutos 2T | 531.987 | 531.987 | Confere |
| A — únicos 2T | 531.983 | 531.983 | Confere |
| B — seções 1T / 2T | 0 / 212 | 0 / 212 | Confere |
| 2T — denominador | 499.178 | 499.178 | Confere |
| UF/exterior (2T), 3 campos | 28 × 3 | 28 × 3 | 84/84 |
| PDF: linhas no mesmo arquivo | 531.987 | 531.987 | Confere |
| Fase diferente PDF × V7 | — | 0 | Confere |

Cautelas na integração


### Cautelas na integração

O relatório anterior registra 525.613 eventos únicos no recorte principal original, 531.982 com arquivos históricos e 531.983 após incorporar SP. Na V7, a origem dos únicos é 525.614 principais e 6.369 arquivados. São compatíveis com a etapa final, sem confundir os recortes predecessores.

As 134 seções com perfil de ausência de ERRO no principal e a comparação amostral de 2.800 seções de 2022 constam do original. Não foram reexecutadas nesta etapa e por isso não constituem resultados independentes da V7. A comparação por modelo usa unidades diferentes (seções por modelo no original; eventos por modelo na V7).

Dados: COMPARACAO_OIE_UF_2T.csv e PROVENIENCIA_OIE.json. A identificação arquivo/linha foi confrontada pelo motor R3; a recontagem final foi auditada em N4.


## Comparativo geográfico — 2º turno (AC a PA)

| UF | Seções lidas | Seções A | Eventos A únicos | Seções B | A / lidas |
| --- | --- | --- | --- | --- | --- |
| AC | 2.270 | 2.259 | 2.386 | 0 | 99,52% |
| AL | 7.101 | 7.081 | 7.598 | 6 | 99,72% |
| AM | 8.157 | 8.107 | 8.543 | 2 | 99,39% |
| AP | 1.914 | 1.914 | 2.015 | 0 | 100,00% |
| BA | 35.476 | 35.463 | 39.126 | 20 | 99,96% |
| CE | 23.765 | 23.764 | 25.384 | 9 | 100,00% |
| DF | 6.969 | 6.748 | 7.297 | 3 | 96,83% |
| ES | 9.844 | 9.814 | 10.429 | 5 | 99,70% |
| GO | 15.686 | 15.570 | 16.613 | 3 | 99,26% |
| MA | 18.093 | 18.072 | 19.505 | 4 | 99,88% |
| MG | 52.062 | 52.041 | 55.304 | 10 | 99,96% |
| MS | 7.106 | 7.096 | 7.509 | 5 | 99,86% |
| MT | 8.287 | 8.284 | 8.828 | 3 | 99,96% |
| PA | 20.827 | 20.800 | 22.425 | 22 | 99,87% |

A tabela de cada UF reproduz o denominador e as duas incidências do relatório OIE; acrescenta o número de eventos A únicos obtido na V7. São seções-turno e eventos de registro, não urnas físicas distintas.

Primeiro turno


### Primeiro turno

Toda a leitura nacional do primeiro turno está em R3_POR_LOTE.csv. Apenas SC1 registra A: São João Batista (zona 53, seção 54), às 19:48:23 do relógio registrado, em UE2020. O evento foi classificado em outra sessão, após encerramento. Nenhuma seção registra B no 1º turno.


## Comparativo geográfico — 2º turno (PB a ZZ)

| UF | Seções lidas | Seções A | Eventos A únicos | Seções B | A / lidas |
| --- | --- | --- | --- | --- | --- |
| PB | 10.712 | 10.688 | 11.482 | 2 | 99,78% |
| PE | 21.418 | 21.408 | 23.000 | 14 | 99,95% |
| PI | 10.225 | 10.200 | 10.868 | 1 | 99,76% |
| PR | 27.142 | 26.964 | 28.937 | 8 | 99,34% |
| RJ | 37.675 | 37.610 | 40.228 | 9 | 99,83% |
| RN | 8.115 | 8.097 | 8.669 | 0 | 99,78% |
| RO | 4.698 | 4.632 | 4.832 | 0 | 98,60% |
| RR | 1.519 | 1.519 | 1.612 | 0 | 100,00% |
| RS | 27.547 | 27.445 | 28.831 | 7 | 99,63% |
| SC | 17.326 | 17.321 | 18.348 | 9 | 99,97% |
| SE | 5.923 | 5.923 | 6.347 | 1 | 100,00% |
| SP | 103.656 | 103.278 | 109.999 | 68 | 99,64% |
| TO | 4.384 | 4.381 | 4.551 | 0 | 99,93% |
| ZZ | 1.281 | 1.223 | 1.317 | 1 | 95,47% |
| TOTAL | 499.178 | 497.702 | 531.983 | 212 | 99,70% |

Leitura dos denominadores


### Leitura dos denominadores

No 2º turno, 1.476 das 499.178 seções lidas não registraram A. Em AP, RR e SE, a incidência A atingiu 100% do universo lido; esses números descrevem os registros, não uma taxa comprovada de falha física de mídia.

212 seções registraram simultaneamente A e B. São 0,0425% das seções do segundo turno; não devem ser somadas às 497.702 para estimar a quantidade de seções afetadas pelas duas frases.


## Concentração horária, não prova de horário de votação

| Hora registrada | Eventos únicos A | Participação |
| --- | --- | --- |
| Antes de 06h | 5.999 | 1,13% |
| 06h | 67.918 | 12,77% |
| 07h | 433.361 | 81,46% |
| 08h | 7.437 | 1,40% |
| A partir das 09h | 17.268 | 3,25% |

O pico das 07h soma 433.361 eventos (81,46%). O recorte das 06h e 07h soma 501.279 eventos, 94,23% do total. Horários são do relógio registrado; a mesma hora em diferentes fusos ou equipamentos não implica simultaneidade real.

Distância de marcos técnicos


### Distância de marcos técnicos

Em 531.277 eventos A do 2º turno com a medida de intervalo de início disponível, mediana 15 segundos, percentil 5 de 13 s, percentil 95 de 22 s; mínimo 13 e máximo 169 s. Esse padrão descritivo sugere investigar a sequência de inicialização e o tratamento do retorno de desmontagem. Não determina a causa.

Fonte: R3_HORAS.csv, R3_QUANTIS_INICIO.csv e R3_INTERVALO_INICIO.csv. A mensagem B ocorre às 05h (2), 06h (18) e 07h (192).


## Onde o evento ocorre na sequência reconstruída

| Classe A — 2º turno | Eventos únicos | Seções (não aditivas) |
| --- | --- | --- |
| Início antes do primeiro voto | 511.019 | 497.588 |
| Antes do 1º voto, outro contexto | 279 | 231 |
| Reinício entre votos | 16.971 | 11.464 |
| Entre votos, sessões diferentes | 356 | 319 |
| Entre votos, mesma sessão (histórico) | 39 | 39 |
| Após último voto, sem encerramento prévio | 1.637 | 1.143 |
| Após encerramento, outra sessão | 372 | 331 |
| Relógio a revisar | 135 | 96 |
| Sem voto no fragmento | 1.175 | 420 |
| TOTAL | 531.983 | — |

**Ponto central da auditoria temporal** — O recorte amplo contém 12.651 seções com A entre/depois de registros de voto. Foram classificados 39 eventos entre votos na mesma sessão em arquivos arquivados. No recorte estrito do LOG principal, mesma sessão, houve zero seções entre votos e zero após encerramento formal. Isso não significa ausência de ocorrências em outros contextos.

Fase do fragmento (N4): 511.412 antes do primeiro voto; 17.379 entre votos; 2.010 depois do último; 1.182 sem voto no fragmento. Fase operacional usa marcadores de sessão e contexto; não se intercambiam as categorias.

Foram revisados 20.169 eventos prioritários no recorte N4. A publicação inclui uma projeção técnica desse recorte, sem os horários dos registros individuais de voto, autenticadores ou deltas para esses horários.


## Dois indicadores, quatro modelos e métricas diferentes

| Modelo | OIE: seções A¹ | V7: eventos A | V7: eventos B |
| --- | --- | --- | --- |
| UE2013 | 12.457 | 15.904 | 6 |
| UE2015 | 87.532 | 95.258 | 206 |
| UE2020 | 199.922 | 212.374 | 0 |
| UE2022 | 198.347 | 208.447 | 0 |
| Total | 498.258¹ | 531.983 | 212 |

¹ OIE: soma por modelo em seções (556 seções aparecem em mais de um modelo); total nacional deduplicado 497.702. V7: eventos únicos, não seções. Para B, uma ocorrência por seção. Sem denominadores por modelo e controle de substituições não há taxa comparativa de falha por geração.

| Mensagem | Componente no registro | Nível | Eventos 2T |
| --- | --- | --- | --- |
| A | GAP | ERRO | 531.983 |
| B | GAP | WHAT | 212 |

Origem dos registros


### Origem dos registros

A no segundo turno: 525.614 eventos únicos no arquivo principal e 6.369 nos arquivados. B: 210 no principal e 2 arquivados. A severidade literal é uma característica do registro; isoladamente não indica impacto eleitoral.

Hipóteses a manter separadas


### Hipóteses a manter separadas

Rotina de inicialização, estado lógico da mídia no segundo turno, versão de software, recuperação de sessões, procedimento de contingência, hardware, energia ou interferência são hipóteses a investigar. A frequência ou o nível ERRO não distingue uma delas.


## 96 casos: o que mudou após releitura

| Etapa | Resultados |
| --- | --- |
| R3 / N4 | 96 casos inicialmente selecionados; 52 BU/RDV, 16 LOG/BWEB, 3 MT2 e 25 ID_BWEB. Releitura de todas as 96 fontes. |
| N4 / MT2 | Três casos BU/RDV antes incompletos foram reconciliados; três consultas sem correspondente adicional BWEB foram preservadas. |
| N5 / legenda | 73 casos antes marcados REVER em BU × RDV passaram a CONFERE; 1.072 representações de votos já classificados como legenda normalizadas, sem reclassificar votos ou alterar bruto. |
| N5 / cargos comuns | 96/96 BU × RDV e concordância BU × BWEB e RDV × BWEB nos cargos comuns efetivamente comparáveis. |
| N5 / LOG | 16 casos: 1 compatível pela urna efetivada (ES2, 308 contra 308, bruto 612); 7 confirmações de presidente compatíveis, com uma mensagem literal a menos em cada; 8 diferenças não explicadas. |
| N5 / identidade | 26 casos históricos com IDs de registros de outras urnas; BU, RDV e BWEB da mesma urna efetivada. Não se determina o motivo só pela presença histórica. |
| N6 / residual | 8/8 fontes relidas, zero falhas de releitura; diferença de registros persiste, sem causa comprovada. |

Os grupos de revisão não são uma contagem aditiva de urnas ou de votos. A expansão do grupo de identidade (25 casos originalmente selecionados para 26 registros revisados) decorre do novo agrupamento em N5. A resolução de uma representação documental não encerra as demais ressalvas.

O procedimento compara os agregados dos arquivos correspondentes; não revela escolhas individuais e não constitui prova de completude do log ou certificação integral da eleição.


## Oito seções em que o LOG não fecha com BWEB

| Lote | Zona | Seção | BWEB | LOG único | Dif. | MR A |
| --- | --- | --- | --- | --- | --- | --- |
| BA1 | 183 | 175 | 272 | 236 | -36 | 0 |
| BA2 | 173 | 235 | 217 | 204 | -13 | 6 |
| MA2 | 47 | 609 | 224 | 188 | -36 | 1 |
| RJ1 | 87 | 184 | 258 | 256 | -2 | 0 |
| RN1 | 29 | 28 | 242 | 241 | -1 | 0 |
| RS1 | 83 | 44 | 279 | 278 | -1 | 0 |
| RS2 | 17 | 191 | 92 | 90 | -2 | 3 |
| SP1 | 2 | 35 | 247 | 232 | -15 | 0 |
| TOTAL |  |  | 1.831 | 1.725 | −106 | 10 |

A diferença é de mensagens literais de computado deduplicadas em relação ao comparecimento BWEB. Não são votos perdidos. Os BU/RDV/BWEB dos cargos comuns conferem. Em RS1, 368 mensagens brutas se reduzem a 278 únicas (90 cópias entre fragmentos), ante 279 comparecimentos. Três casos (BA2, MA2, SP1) têm arquivo histórico de outra urna sem computados; as diferenças desses casos somam 64 registros.

MR nos oito casos


### MR nos oito casos

| Lote | Eventos A | Contexto |
| --- | --- | --- |
| BA2 | 6 | Cinco em histórico sem computados, um no início da urna efetivada. |
| MA2 | 1 | Início da urna efetivada. |
| RS2 | 3 | Dois em início de sessões distintas; um depois do último registro no histórico, sem encerramento prévio. |

Dez eventos A em três das oito seções; zero B. Cinco eventos sem computados no fragmento, quatro em início e um após o último registro de voto sem encerramento prévio. Não existe base para atribuir a diferença à MR.


## Integridade, proveniência e limites

R3: 292 produtos e 56 fechamentos conferidos integralmente por N4. No N7, agregados e 56 fechamentos foram novamente confrontados com N4; N4/N5/N6 tiveram 38 produtos revalidados por CRC e SHA-256. As âncoras LOG/VSC dos 42 casos N5 conferem com N4, e as oito de N6 conferem com N5.

R3 | V7_18N2_RESULTADOS.zip

19cdeee97e18a57dcca836771ee1282e969293d8dec79ff799789963d1f6e6c1

N4 | V7_18N4_REVISAO_POS_R3.zip

45866e2dd154bdf375ba62420239829f68dc2edd99c681d1dbb3e12e850cfc77

N5 | V7_18N5_REVISAO_RESIDUAL.zip

c91b5118430971d54f71df19eac17584248618cc1785265986adcc8abcec9d4e

N6 | V7_18N6_CRONOLOGIA_8.zip

ae593c87e28ca919f7ae77ad42de47785027632a418251b7d062fd8f3585789c

Bahia: diferença preservada na fonte compactada


### Bahia: diferença preservada na fonte compactada

BA1 e BA2, 35.476 seções cada (70.952 no total), foram lidas do snapshot recapturado, cujo SHA-256 diverge do registro histórico. O inventário e as provas individuais foram verificados; as amostras cruzadas de 35 e 36 seções EA18 conferiram. A diferença de SHA não prova alteração eleitoral, mas impede declarar identidade binária com a fonte histórica.

BA1 histórico: caa5b6ade51e691c620b2193e3a50a756a9996d25613d39fc2d4be1e1f9bedf9

BA1 recaptura: 1f690b901b3fbf2f50e5d685ee169fc625ddb0a2e386b2140605add65ea8938f

BA2 histórico: 93ea6e25cee2e83e8fe252184b3106bf6403cdcc90015979a181fc83b49691d8

BA2 recaptura: a1f717dd927ccdd1dd6a0efef911078011b2c030af01081009f7f2d225b24e5f

Hash/CRC verificam identidade e integridade dos bytes em relação às âncoras, não autenticidade absoluta, completude ou certificação oficial. A fonte original histórica da Bahia não estava no cache local.


## O que deve ser esclarecido e como conferir

| Tema | Quesito técnico |
| --- | --- |
| Mensagens A e B | Qual condição de emissão, retorno, tratamento, repetição e impacto operacional de cada mensagem? |
| Contraste entre turnos | Qual rotina, versão ou procedimento explica a concentração em 2T e no início, inclusive os intervalos de 13–22 segundos? |
| Modelo / mídia / ambiente | Quais denominadores, controles de I/O, verificações de integridade, procedimentos de montagem e de diagnóstico, ensaios autorizados de energia e compatibilidade eletromagnética? |
| Histórico e contingência | Como são copiados e arquivados os logs e registradas sessões, substituições e recuperação? Esclarecer 26 IDs históricos e oito diferenças residuais. |
| Bahia | Qual versão ou republicação explica a diferença de SHA-256? Há manifesto de versões e evidências de publicação? |

Acervo público e reprodução


### Acervo público e reprodução

Repositório GitHub da OIE: adilmarchagas-lab/auditoria-eleicoes-2026, diretório reproducao-mr-v1. Publicação de relatório R2, original de cinco páginas, tabelas, recorte técnico, código dos notebooks utilizados, manifesto e verificador. O inventário tabular de 531.987 ocorrências está em ZIP fracionado, reconstruível sem modificar os bytes do ZIP original de referência.

O verificador recalcula hashes, incidências, confronto de 28 lotes, contagens de fases e casos. A reexecução dos notebooks requer os insumos TSE e artefatos de etapas precedentes, conforme as instruções; não é idêntica à mera verificação da publicação. Os ZIPs brutos, informações individuais dos votos e dependências privadas não são redistribuídos.

Conclusão


### Conclusão

A OIE confirma a elevada incidência e a assimetria temporal e entre turnos. O levantamento preserva diferenças operacionais e documentais sem inferir fraude, interferência ou perda de votos. Hipóteses da matéria técnica catalogada em 18N.3 deverão ser avaliadas em estudo independente, com evidência nova, sem reescrever os resultados.
