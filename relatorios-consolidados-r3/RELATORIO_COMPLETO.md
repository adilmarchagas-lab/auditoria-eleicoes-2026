# OIE — V7 R3 · Relatório consolidado público

## Auditoria Eleições 2026
*OIE · Observatório Independente Eleitoral | V7 · Edição pública consolidada R3 · 31/12/2026*

### Resultados, evidências e questões abertas

| Frente | Resultado do recorte | O que permanece aberto |
| --- | --- | --- |
| Certificação | 199.942 associados à AC de referência; 54 DER prioritários / 98 ocorrências | Política, vigência, âncora e verificação de produção |
| MR | 998.354 logs; 1.623.356 A/B principal no 2T | Semântica, recorrência, custódia e geração |
| Mesários multisseção | 12.477 identificadores-turno / 13.212 pares | Significado, associação e documentos individuais |
| M10.20 | 42.256 QA; 5.235 presidenciais conferentes; 974 prioridades | Explicar H/V e fonte adicional MT |
| Terminal | 2.283 recuperações; 4.563 seções indicador LCD/LED; 19 ressalvas | Origem do fluxo, contingência e significado |
| Urnas/históricos | Convergência ES; BA com escopos distintos | Causa de anexação e lacuna textual |

> **Conclusão: fechamento técnico com ressalvas dos recortes executados. Homologação integral: NÃO. A auditoria não é certificação oficial e não demonstra, a partir das ocorrências descritas, fraude ou alteração de votos.**

Desenvolvimento Adilmar Chagas · OIE. Esta edição consolida as frentes V7/18M/18N e M10 com base nos produtos verificados até 31/12; outros módulos não revisados nesta edição não são declarados concluídos.

## Como ler a edição consolidada
*Unidades, escopo e rastreabilidade*

### Mapa de leitura

| Capítulo | Objeto |
| --- | --- |
| 01 | Certificação digital e controle de integridade |
| 02 | Mídia de resultado: mensagens, recorrência e rastreabilidade |
| 03 | Mesários: coincidências de identificadores em múltiplas seções |
| 04 | M10.20: registro, habilitação e cruzamento dos resultados |
| 05 | Terminal do mesário e registros históricos em mais de um pacote |
| 06 | Quesitos ao TSE e TREs: matriz de diligências |

### Denominadores que não podem ser somados

998.414 é o inventário de seções-turno; 998.354 o universo VOTA; 60 SA são segregadas. 998.335 é o subconjunto elegível do terminal. 42.256 é a QA M10.20 (42.254 + 2 complementares); 5.235 é a fila contextual; 974 é a fila numérica prioritária. 12.477 identificadores-turno e 13.212 pares decorrem de outro índice. 86 é união de 42 V7 e 46 M10, descontando duas sobreposições.

### Como o trabalho foi atualizado

Consolidação das matrizes R2, M10 R2.9 e 18M.2 R1.6; leitura dos relatórios anteriores e de materiais recebidos; verificação aritmética da matriz de 5.235 e recontagem dos registros agregados do portal M10.21. Não houve novo censo de logs brutos, nova autenticação nacional, consulta atual aos protocolos ou reexecução da criptografia.

Cada capítulo é fornecido também como PDF autônomo. Fontes numeradas S1–S14; manifestos e tabelas públicas sem dados pessoais.

## Certificação: o que foi observado
*V7 18K–18L.5 | [S1, S2]*

| Recorte | Resultado | Interpretação |
| --- | --- | --- |
| Inventário seção-turno | 998.414 | Inclui VOTA e 60 SA em estrato separado |
| AC URNA de referência | 199.942 (20,03%) | 99.985 no 1T e 99.957 no 2T; não são equipamentos físicos distintos |
| DER prioritários | 54 / 98 ocorrências | Sem sobreposição nominal entre validade do DER e fim nominal da AC |
| Reprodução do recorte R1 | 199.942/199.942 | 102 diferenças de representação DER reconciliadas; 0 persistentes |
| Conteúdo reconferido | 534 | Escopo prioritário da 18L.5 |

### A contraprova temporal

Na nota R2, o término nominal da AC de referência precede o notBefore dos 54 DER (45 ocorrências no 1T e 53 no 2T). O teste genérico OpenSSL com controle temporal rejeitou as 98 ocorrências; sem controle temporal, as 98 passaram. A função do exemplo documental aceitou as 98, mas não valida o caminho temporal ou a revogação. Isso não reproduz automaticamente o verificador de produção.

> **A política DPC-PC recebida prevê excepcionalidade de reconhecimento após vencimento nominal para modelos legados. A existência da previsão não demonstra aplicação efetiva, e vencimento isolado não demonstra invalidade de votos.**

Fonte: [S1] nota 18L.5, pp. 1–3; [S2] fechamento R2; histórico R1 público.

## Questões pendentes: certificação
*O que precisa ser obtido do TSE | [S1, S2]*

| Questão técnica | Documento ou teste solicitado |
| --- | --- |
| Âncora independente | Cadeia oficial histórica, hashes e origem autenticada; esclarecer diferença do exemplar antigo e referência Holocron. |
| Revogação e vigência | Registros históricos de revogação e política aplicável às datas dos dois turnos; versão vigente e ato de aprovação. |
| Excepcionalidade | Explicar alcance por modelo, inclusive quanto a novas emissões; apresentar critérios e evidência da decisão em produção. |
| Verificação SW/CEPESC | Especificação e evidência de validação das cadeias e assinaturas relevantes; versões e parâmetros. |
| Emissão e instalação | Trilhas autenticadas da emissão, preparação/carga e associação dos DER prioritários; distinguir notBefore de data de emissão. |
| Cobertura restante | 120 auxiliares não recuperados e 784 D2 fora da releitura; disponibilizar fontes ou informar motivo. |

### Critério de fechamento

Conciliar as fontes com os testes, repetir os retestes sob a política autenticada e registrar casos inconclusivos; não extrapolar os 98 a todos os registros nacionais. A presente edição não executa nova verificação criptográfica.

> **Estado: concluído no recorte, com ressalvas de proveniência, semântica e documentação. Homologação integral: não.**

## MR: frequência e denominadores
*18N.7, 18N.15, 18N.19 e 18N.21 | [S3–S5]*

| Indicador | Quantidade | Escopo |
| --- | --- | --- |
| LOG.JEZ VOTA | 998.354 | 56 lotes; 499.176 no 1T / 499.178 no 2T |
| Seções com A no dia 2T | 497.702 (99,70%) | Log completo no dia, 18N.7; 1 no dia 1T |
| A únicas no dia 2T | 531.983 | 531.987 brutas; B: 212 únicas |
| A+B brutas no dia 2T | 532.199 | Todos os escopos, 18N.21 |
| A+B principal no 2T | 1.623.356 | Entre turnos + dia 2T, ID BWEB |
| Seções com 2+ no principal | 496.844 (99,53%) | De 499.178; mesmo recorte amplo |
| A+B: todo acervo 18N.15 | 1.635.371 | Todos os períodos registrados; critério próprio |
| A+B: recorte 2T 18N.21 | 1.635.301 | 05–25/10; todos os escopos; brutas |

A = “Problema ao desmontar a MR”; B = “Falha ao desmontar mídia de resultado”. Frequências distintas decorrem de janelas, escopo principal/histórico e deduplicação. Não são quantidades de falhas físicas nem votos perdidos. Não confundir o recorte completo 18N.15 com a janela 18N.21.

> **É necessário explicar por que as mensagens são tão recorrentes no segundo turno e qual sua função operacional: desmontagem lógica, rotina de software, erro recuperável, interferência ou outra condição. As contagens não identificam a causa.**

## MR: recorrência e temporalidade
*Recortes estritos: principal associado ao ID BWEB | [S3–S5]*

| Condição | Entre turnos + dia 2T | Somente dia 2T |
| --- | --- | --- |
| 2+ mensagens | 496.844 | 21.884 |
| A e B presentes | 664 | 210 |
| 10+ mensagens | 145 | Não comparado nesta tabela |
| 15+ mensagens | 14 | Não comparado |
| 20+ mensagens | 3 | Não comparado |

### Concentração em horários registrados

Na 18N.7, 433.361 mensagens A únicas do dia 2T foram registradas entre 07h00 e 07h59 (81,46%). A 18N.21 observou 433.556 A+B brutas nessa hora (81,47%). O relógio registrado não é prova de horário civil sincronizado.

| Checagem seletiva 18N.7 | Resultado |
| --- | --- |
| 96 casos BU/RDV/BWEB nos cargos comuns | 96 conferentes após normalização restrita de votos de legenda |
| 8 casos com diferença textual | 106 mensagens literais de voto computado frente ao comparecimento |
| 7 ressalvas LOG/BWEB 2T | Preservadas no painel 18N.19 |
| BA1/BA2 | Recaptura de fonte com hash histórico diferente; não apagar a ressalva |

> **Solicitar especificação e severidade dos literais, condições de geração e códigos de retorno, testes de recuperação, trilhas de contingência, fontes originais e justificativa de diferenças de versão/hash. Não atribuir a mensagem a falha de votação.**

## MR: identificadores em dois turnos
*Inventário lógico e recontagem do Relatório I | [S2, S12]*

| Métrica | Quantidade |
| --- | --- |
| Valores textuais plausíveis no 1T (PRE) | 3.526 |
| Valores textuais plausíveis no 2T (POS) | 501.422 |
| Interseção textual | 286 |
| União lógica | 504.662 |
| Ocorrências catalogadas | 2.150.561 |
| Cobertura de serial plausível 1T / 2T | 4.460/499.176 ; 499.174/499.178 |
| Releitura anterior dos 286 | 981 logs / 1.113 ocorrências |
| 924 seções da união; pares com serial igual | 924 / 42 |

### Assimetria de cobertura

A cobertura é muito menor na janela PRE do 1T que na POS do 2T. Portanto a interseção não mede a quantidade de mídias reutilizadas, nem o estoque físico. A ausência de um serial plausível não implica ausência de mídia. O cotejo anterior encontrou 285 valores com ao menos uma geração registrada coincidente e 19 com início ADH associado nos dois períodos; não localizou início VOTA associado ao mesmo serial nos dois períodos.

> **Solicitar o dicionário oficial do serial, garantias de unicidade, persistência, geração e regravação; inventário físico e registros de preparação/custódia para cada referência. Não divulgar tabelas restritas de metadados.**

## MR: códigos 9390 e 70
*18N.20 R3–R5 | [S2, S6]*

| Recorte | Resultado |
| --- | --- |
| Seções-turno nacionais | 998.354 / 56 lotes |
| Seções com códigos-alvo | 10.335 |
| Ambos no principal | 407 |
| Ambos no dia do turno | 42 |
| Ambos na mesma hora do log | 29 (subconjunto dos 42) |
| Releitura e cruzamento 42 | 42/42, 0 divergências agregadas |
| União com M10 R2.6 B R1.2 | 86 = 42 + 46 − 2; 86 triplos conferentes |

### Controle RDV: erro de leitura reconciliado

Na união de 86, foram identificados 1.040 registros de legenda com dígitos excedentes (553 M10 + 497 V7 − 10 em comum). A normalização usou a classificação já registrada no RDV; não reclassificou votos nominais. A concordância é de vetores agregados, não autenticação de todos os votos.

> **Solicitar significado oficial dos códigos 9390 e 70, aplicativo, fase, impacto, sequência e relação com A/B. Coincidência temporal não implica causa nem sequência idêntica. Não somar os 86 aos 96 da 18N.7 sem conferir interseção.**

## Rastreabilidade GEDAI: lacunas de associação
*18N.21 + estudo híbrido R2 (30/12) | [S5, S11]*

| Recorte | Resultado |
| --- | --- |
| 18N.21: cobertura | 998.354 logs, 56 lotes, 694 blocos |
| Seriais de referência no dia | 5/5 coincidentes no recorte |
| Metadados pseudonimizados | 2.989 valores distintos; 1 divergência de ocorrência frente à referência |
| Anexo A, serial repetido 2T | 36 seriais; 1.581 seções após deduplicação; 25 seriais em mais de uma UF |
| Anexo B, geração sem vínculo localizado | 10.045 registros; 10.037 seções distintas |
| A ∩ B | 10 seções (mesma seção, urna e serial) |
| A ∪ B | 11.608 seções distintas |

### Cobertura do Anexo B

| Classe | Registros |
| --- | --- |
| Fora da cobertura temporal | 9.613 |
| Fora de janela VOTA | 386 |
| Computador não localizado | 46 |

A recontagem do parecer corrigiu 10.033 para 10.037 seções do Anexo B; o saldo da soma dos grupos passou de seis para dois frente a 499.178. Faltam dados e regra da união. O Anexo A concentra 1.223 seções no exterior. Estas são recontagens de anexos recebidos, não nova leitura de todo GEDAI.

> **Pedir inventários, atas, extratos, registros GEDAI e GAP/VOTA completos, logs rotacionados, associação estação/usuário autorizado/cerimônia/mídia/seção. Uma lacuna de janela não prova ausência de geração.**

## MR × votação: controle de aritmética
*Dois recortes fixos, não amostras aleatórias | [S11, S12]*

| Recorte | 1º turno: nominais / comp. | 2º turno: nominais / comp. |
| --- | --- | --- |
| 924 seções (identificadores interturnos) | 211.975 / 222.553 | 220.559 / 227.816 |
| 11.608 seções (união anexos A/B) | 2.785.771 / 2.910.055 | 2.910.123 / 2.997.250 |

924/924 chaves foram pareadas na V04B; a decomposição nominal dos demais candidatos no 1T só foi localizada em 389, restando 535. Na união dos anexos, 11.608/11.608 chaves foram pareadas e nominais + brancos + nulos conferiram com comparecimento nos dois turnos. Os totais são votos nas seções selecionadas, não votos atribuíveis a mídias específicas.

### Como recuperar as pendências

Reconciliar chaves dos grupos do parecer; obter os arquivos de origem e código de classificação; repetir junção por seção, urna, serial e sessão; controlar cobertura e versões; cruzar com eventos A/B e BU/RDV/BWEB, sem inferir causalidade.

> **Estado: processamento dos recortes concluído, causa operacional e rastreabilidade física indeterminadas. Os conjuntos sobrepõem-se; não somar suas contagens.**

## Mesários: atualização nacional
*M10 V1.5 + recontagem do portal M10.21 | [S7, S8]*

| Unidade | 1º turno | 2º turno | Total |
| --- | --- | --- | --- |
| LOG.JEZ | 499.176 | 499.178 | 998.354 |
| Com menções indexadas | 499.155 | 499.171 | 998.326 |
| Sem menções indexadas | 21 | 7 | 28 |
| Identificadores-turno multisseção | 7.501 | 4.976 | 12.477 |
| Pares por identificador | 7.937 | 5.275 | 13.212 |
| Combinações únicas de duas seções | 6.338 | 3.594 | 9.932 |
| Seções-turno envolvidas | 11.390 | 6.384 | 17.774 |
| Participações identificador-seção | 15.184 | 10.090 | 25.274 |

### Recorrência entre turnos

12.175 referências distintas: 7.199 multisseção somente no 1T, 4.674 somente no 2T e 302 nos dois. 7.501 + 4.976 − 302 = 12.175. Uma referência em três seções gera três pares, mas apenas um identificador-turno.

> **Esta atualização recontou os registros agregados disponíveis no portal, não os títulos nem os logs brutos. Coincidências textuais não comprovam que uma pessoa exerceu função em múltiplas seções, presença simultânea ou duplicidade de voto.**

## Onde se concentram as coincidências
*Comparação territorial e critério de distância | [S7, S8]*

| Abrangência | 1º T | 2º T | Total |
| --- | --- | --- | --- |
| Mesmo município | 7.897 | 5.248 | 13.145 |
| Municípios diferentes, mesma UF | 26 | 20 | 46 |
| UFs brasileiras diferentes | 13 | 7 | 20 |
| Brasil e exterior | 1 | 0 | 1 |
| Total | 7.937 | 5.275 | 13.212 |

### Detalhamento novo da recontagem pública

| Pares por identificador | 1º T | 2º T |
| --- | --- | --- |
| Mesma cidade e zona | 7.889 | 5.245 |
| Mesma cidade, zonas distintas | 8 | 3 |
| Localidades distintas | 40 | 27 |

Os 67 pares entre localidades distintas correspondem a 66 entre localidades brasileiras e um Brasil/exterior. Nos 64 agrupamentos brasileiros com distância calculada entre sedes IBGE, os máximos são 2.451,65 km no 1T e 3.372,58 km no 2T. Medianas: 264,71 km e 110,09 km. Não se inferem distância entre prédios, percurso, hora de deslocamento ou presença.

> **Os 13.145 pares do mesmo município representam 99,49% do total. Priorizar os pares entre municípios/UFs e o exame das classes de eventos, não presumir que distâncias demonstram deslocamento de mesários.**

## Distribuição por UF: Brasil e exterior
*Participações por identificador-turno e pares que envolvem a UF | [S7, S8]*

| UF | Log T1 | Log T2 | Part. T1 | Part. T2 | Pares T1 | Pares T2 |
| --- | --- | --- | --- | --- | --- | --- |
| AC | 2.270 | 2.270 | 39 | 27 | 39 | 27 |
| AL | 7.101 | 7.101 | 183 | 103 | 186 | 103 |
| AM | 8.157 | 8.157 | 176 | 129 | 182 | 138 |
| AP | 1.914 | 1.914 | 100 | 49 | 100 | 49 |
| BA | 35.476 | 35.476 | 616 | 458 | 622 | 465 |
| CE | 23.765 | 23.765 | 441 | 260 | 441 | 280 |
| DF | 6.969 | 6.969 | 169 | 89 | 215 | 109 |
| ES | 9.844 | 9.844 | 173 | 140 | 177 | 150 |
| GO | 15.686 | 15.686 | 203 | 125 | 203 | 133 |
| MA | 18.093 | 18.093 | 316 | 278 | 320 | 300 |
| MG | 52.060 | 52.062 | 537 | 530 | 584 | 563 |
| MS | 7.106 | 7.106 | 58 | 28 | 58 | 28 |
| MT | 8.287 | 8.287 | 150 | 144 | 164 | 155 |
| PA | 20.827 | 20.827 | 262 | 173 | 266 | 183 |
| PB | 10.712 | 10.712 | 101 | 45 | 109 | 47 |
| PE | 21.418 | 21.418 | 286 | 358 | 337 | 387 |
| PI | 10.225 | 10.225 | 138 | 135 | 138 | 135 |
| PR | 27.142 | 27.142 | 743 | 361 | 847 | 387 |
| RJ | 37.675 | 37.675 | 494 | 314 | 512 | 328 |
| RN | 8.115 | 8.115 | 117 | 69 | 119 | 77 |
| RO | 4.698 | 4.698 | 25 | 21 | 26 | 21 |
| RR | 1.519 | 1.519 | 11 | 9 | 11 | 9 |
| RS | 27.547 | 27.547 | 278 | 145 | 316 | 161 |
| SC | 17.326 | 17.326 | 221 | 90 | 233 | 94 |
| SE | 5.923 | 5.923 | 118 | 33 | 118 | 39 |
| SP | 103.656 | 103.656 | 1.486 | 812 | 1.556 | 852 |
| TO | 4.384 | 4.384 | 38 | 24 | 38 | 24 |
| ZZ | 1.281 | 1.281 | 34 | 34 | 34 | 38 |

Participações e pares interestaduais podem aparecer em duas UFs. Não some as colunas territoriais como total nacional. As contagens são absolutas, não taxas de irregularidade. O CSV acompanhante inclui também cobertura de menções.

## Revisão semântica: até onde chegou
*Indexação histórica e QA seletivo | [S7, S8, S9]*

| Classe original (não exclusiva) | 1º T | 2º T | Total |
| --- | --- | --- | --- |
| Registro de mesário bilateral | 5.411 | 3.640 | 9.051 |
| Habilitação bilateral | 90 | 51 | 141 |
| Reconhecimento biométrico bilateral | 84 | 46 | 130 |
| Legado / indefinido | 2.247 | 1.511 | 3.758 |

### Contraprova focal em 91 pares

| Escopo | 1º T | 2º T |
| --- | --- | --- |
| Pares de grupos nacionais revisados | 13 | 7 |
| Pares internos ZZ | 33 | 38 |
| Registro bilateral nos pares nacionais | 3 | 4 |
| Registro bilateral nos pares ZZ | 33 | 38 |
| Habilitação / biometria bilateral no QA | 0 / 0 | 0 / 0 |

91/91 pares, 157 LOG.JEZ, sem pendências de pares no QA anterior. Ele não validou individualmente os 13.212 pares. O índice original também distinguia 733.396 seções com registro inicial, 170 candidatas sem registro inicial indexado, 264.760 legadas sem classificação comparável e 28 sem menções. A revisão posterior M10.20 trata controles de registro e fluxo; não equivale a confirmar todos os pares multisseção.

> **Pedir ao TSE significado do identificador, semântica do registro inicial, habilitação, reconhecimento e registro pós-encerramento. Solicitar designações e substituições documentadas por seção, sem expor identidades publicamente.**

## Como revisar os pares sem expor pessoas
*Protocolo de verificação e publicação responsável | [S7–S9]*

| Etapa | Produto necessário |
| --- | --- |
| 1. Congelar o universo | Chave UF/município/zona/seção/turno; versão e hash da fonte; registro principal e históricos separados. |
| 2. Distinguir o evento | Literal, aplicação, fase, data e ID do equipamento; diferenciar registro, habilitação, biometria e voto. |
| 3. Eliminar falsa duplicação | Repetição de linha, cópia de histórico e contingência; verificar associação do fluxo a cada seção. |
| 4. Conferir documentação | Designações, listas e atas da seção, substituições e registros operacionais obtidos por canal legítimo. |
| 5. Cruzar resultados | BU/RDV/BWEB quando o caso envolver contagens de voto, sem transformar coincidência de título em voto. |
| 6. Publicar | Apenas totais territoriais, classes, método, fontes e ressalvas; investigação de indivíduo permanece restrita. |

### O que falta no momento

Atualizar o vínculo entre os 13.212 pares históricos e o QA seletivo posterior exigiria uma junção controlada com a referência restrita de identificadores e a revisão dos LOG.JEZ originais. A edição atual não inventa essa junção e não altera a base M10.21.

> **O mapa público continua sendo uma ferramenta agregada. Não publicar títulos, HMAC, tokens, registros individuais ou listas que permitam identificar um titular. Um número formalmente válido não prova titularidade.**

## M10.20: seis fases de QA
*Revisão nacional R2.2–R2.4, sem nova leitura integral nesta edição | [S9]*

| Fase | Alvos | Achado |
| --- | --- | --- |
| F1 | 202 | 200 candidatas a ausência literal + 2 complementares MA |
| F2 | 3.118 | Registros após confirmação de encerramento; sem atribuição física automática |
| F3 | 7.667 | Registros após primeira habilitação e antes de primeiro marcador; 1.964 após última antes de marcador |
| F4 | 3.552 | 3.193 múltiplos fluxos com H; 346 um ativo + auxiliares; 13 fluxo único insuficiente |
| F5 | 26.917 | −27.286 registros ao corrigir multiplicidade de IDs na mesma linha |
| F6 | 800 | Controles determinísticos; sem delta de contadores |
| Total | 42.256 | 42.254 nacionais + 2 complementares; 0 pendências de leitura; 0 sobreposições |

A R2.3 reconciliou 56 lotes, 998.354 seções-turno e 0 lotes com delta agregado. Os inventários diários originais CE1, MA2, RR1 e RR2 estão ausentes; referências complementares não os substituem. A R2.4 recontou 333.336.862 linhas nos alvos nacionais.

> **A multiplicidade de IDs em um mesmo registro alterava a contagem legada; a correção foi metodológica, não alteração de voto. Solicitar documentação dos literais, esquemas dos registros e inventários diários faltantes.**

## M10.20: 13 pares de fluxos
*R2.5 A–F e revisão de sequências | [S9]*

| Classificação dos 13 pares | Total |
| --- | --- |
| Linha de H idêntica, sequência completa | 6 |
| Linha de H idêntica na interseção | 3 |
| Horário coincidente, sem linha idêntica | 1 |
| Sem coincidência de H na interseção | 3 |

Revisão em 12 seções-turno: 13/13 pares, sem pendências. O total por par de horários coincidentes foi 928; de linhas idênticas, 926. 8 seções-turno contêm linhas idênticas na interseção. Os 13 fluxos comparados tinham hash integral do texto distinto. Igualdade de linhas de H não é igualdade integral de fluxo nem prova de simultaneidade.

### Atribuição do excedente do classificador

27.666 excedentes observados na R2.5 foram atribuídos; a investigação de 46 casos P1 e 5.189 P2 gerou a fila contextual de 5.235. Os 27.666 excedentes atribuídos e os 27.286 da F5 pertencem a recortes/etapas diferentes e não devem ser somados.

> **Solicitar o mecanismo de cópia, preservação, geração e continuidade de LOGD; correspondência dos autenticadores aos eventos e associação de mídia/equipamento; documentos de contingência.**

## M10.20: 974 prioridades numéricas
*R2.6–R2.9 | H = habilitação literal; V = voto computado literal | [S9]*

| Recorte final | Resultado |
| --- | --- |
| Contextuais relidos | 5.235/5.235 |
| H único acima do comparecimento | 968 seções; +1.703 mensagens H |
| V único abaixo do comparecimento | 6 seções; −68 mensagens V |
| Total prioritário | 974 (968 + 6), todos com triplos conferentes |
| Presidente no contexto | 5.235/5.235 BU/RDV/referência BWEB R3 |
| Escopo adicional de fonte | 5.234/5.235; 1 fonte de plebiscito pendente |
| Divergências agregadas observadas | 0 |
| Integridade R2.9 E | 15/15 SHA-512 publicados concordantes |

### Correção controlada no RDV

Na R2.6 B, 34 de 46 haviam divergido no primeiro decodificador. A R1.2 reprocessou 46/46, verificou hashes e identificou 553 registros de legenda com dígitos excedentes; delta L1 de 1.106 para 0. BU, RDV e BWEB passaram a conferir em todos os 46.

> **H > comparecimento é excesso de mensagens de habilitação únicas, não excesso de votos. V abaixo é lacuna textual de log, não voto faltante. Os +1.703 e −68 não se compensam; a concordância por vetor requer preservação do escopo.**

## Prioridades por TRE e fonte remanescente
*R2.8 C e R2.9 D/E | [S9]*

| TRE | Casos | Excesso H | Déficit V | Triplos |
| --- | --- | --- | --- | --- |
| AL | 24 | 24 | 0 | 24 |
| BA | 123 | 121 | 2 | 123 |
| CE | 64 | 64 | 0 | 64 |
| DF | 16 | 16 | 0 | 16 |
| ES | 17 | 17 | 0 | 17 |
| GO | 26 | 26 | 0 | 26 |
| MG | 101 | 101 | 0 | 101 |
| MS | 13 | 13 | 0 | 13 |
| MT | 12 | 12 | 0 | 12 |
| PB | 26 | 26 | 0 | 26 |
| PE | 49 | 49 | 0 | 49 |
| PI | 27 | 27 | 0 | 27 |
| PR | 77 | 77 | 0 | 77 |
| RJ | 83 | 83 | 0 | 83 |
| RN | 21 | 20 | 1 | 21 |
| RS | 59 | 57 | 2 | 59 |
| SC | 38 | 38 | 0 | 38 |
| SE | 12 | 12 | 0 | 12 |
| SP | 186 | 185 | 1 | 186 |
| Total | 974 | 968 | 6 | 974 |

Em Cotriguaçu (MT), BU e RDV da consulta plebiscitária conferem (151 registros no vetor), mas permanece indisponível a fonte tabular adicional localizada no escopo da revisão. Em Martinópolis (SP), a fonte adicional de prefeito foi recuperada e o SHA-512 e a releitura conferiram. Não há divergência agregada observada nos cruzamentos concluídos.

> **Solicitar a fonte oficial do plebiscito em MT e documentação dos 974 casos. Verificar detalhamento sobre eleitores aptos temporários e critérios de comparecimento no BU/RDV/BWEB: contagens literais não documentam sozinhas a inclusão ou exclusão desse estrato.**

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

## O que precisa de explicação: I
*Priorização técnica proposta pelo OIE, não juízo de irregularidade*

| ID / frente | Achado de referência | Documento / esclarecimento solicitado |
| --- | --- | --- |
| Q01 · Certificação | 54 DER / 98 ocorrências | Política vigente, exceção, emissão, instalação, âncora, revogação e verificador de produção. (TSE) |
| Q02 · Certificação | 120 auxiliares; 784 D2 | Disponibilizar fontes históricas restantes ou esclarecer sua indisponibilidade. (TSE) |
| Q03 · MR | 1.623.356 A/B no principal; 99,53% com 2+ | Dicionário de A/B, condições de disparo, severidade, versões, recuperação e contexto temporal. (TSE) |
| Q04 · MR | 8 diferenças textuais; 106 mensagens; 7 ressalvas 2T | Explicar discrepâncias LOG/comparecimento, continuidade/histórico; BA1/BA2 versões e hashes. (TSE/TREs) |
| Q05 · MR | 286 seriais comuns; 504.662 união lógica | Especificação do serial, unicidade, persistência, inventário físico e custódia; distinguir PRE/POS. (TSE/TREs) |
| Q06 · GEDAI | 36 seriais; 10.045 registros sem vínculo localizado | Fornecer logs completos, versões, atas, extratos, associação estação/conta/mídia/seção e regra da lacuna. (TSE/TREs) |
| Q07 · Códigos 9390/70 | 42 replays / triplos; 29 mesma hora | Esclarecer código, aplicativo, fase, impacto, cronologia e relação com A/B. (TSE) |
| Q08 · Mesários multisseção | 12.477 identificadores-turno; 13.212 pares | Semântica do identificador/registro; atas, designações e substituições; revisar pares entre localidades. (TSE/TREs) |

Os códigos remetem ao CSV público dos quesitos, com fonte e destinatário. Prioridade significa relevância para esclarecimento, não probabilidade de irregularidade.

## O que precisa de explicação: II
*Conferência operacional e documentação*

| ID / frente | Achado de referência | Documento / esclarecimento solicitado |
| --- | --- | --- |
| Q09 · M10.20 | 42.256 QA; 27.286 ajuste F5 | Definir unidade literal de registro e multiplicidade de IDs; explicar fluxos, fases e contadores. (TSE) |
| Q10 · M10.20 | 968 H excessivo, 6 V deficitário | Explicar habilitações únicas, suspensões, comparecimento e aptos temporários; registros de casos priorizados. (TSE/TREs) |
| Q11 · M10.20 | CE1, MA2, RR1, RR2 | Inventários diários originais ou justificativa; preservar as referências complementares. (TSE/TREs) |
| Q12 · M10.20 | 1 escopo adicional pendente, MT | Fonte tabular oficial da consulta plebiscitária em Cotriguaçu; versão, hash e confronto BU/RDV. (TRE-MT/TSE) |
| Q13 · Terminal | 4.563 seções; 19 VOTA ressalvadas | Definição LCD/LED/BEEP; associação de assinante e equipamento; documentos dos 19 fluxos. (TSE/TREs) |
| Q14 · Históricos | ES: 304 V no fragmento comum; BA: lacuna de próprio contexto | Atas e registros de recuperação, contingência, associação dos históricos e cadeia de custódia. (TRE-ES/TRE-BA/TSE) |
| Q15 · Preservação | 67 linhas no controle R9 | Preservar fontes, manifestos, logs e arquivos de resultado; resposta individualizada, sem dados pessoais publicamente. (TSE/TREs) |

### Controle de protocolo: fotografia histórica

R9: 67 linhas, 15 registros com comprovante histórico e 52 minutas não protocoladas. As 9 novas minutas da R1.6 foram incorporadas sem modificar as 58 anteriores. Não foi consultado o andamento atual, nem protocolado qualquer novo requerimento nesta edição.

> **Prioridade imediata: conferir canais, legitimidade e prazos oficiais vigentes, protocolar os pedidos pendentes e preservar a documentação; registrar número e data apenas após comprovante real.**

## Como fechar uma ressalva
*Procedimento de revisão e publicação*

| Estado | Condição para avançar |
| --- | --- |
| Observação reproduzida | Conferência do literal/chave/hash ou recontagem documentada. |
| Cruzamento concordante | Vetores agregados BU/RDV/BWEB equivalentes no recorte e cargos comparáveis. |
| Pendência de leitura | Fonte faltante, erro ou indisponibilidade recuperável; não substituir por zero. |
| Pendência documental | Solicitar dado oficial, especificação técnica ou ata de operação; resposta deve individualizar o caso. |
| Revisão de resposta | Confrontar com a evidência, documentar versões, hash, hipótese e teste; conservar contraprovas. |
| Publicação | Atualizar matriz e versão sem sobrescrever histórico; não expor pessoas ou atribuir fraude sem evidência. |

Fechamento técnico com ressalvas = processamento concluído no recorte delimitado e questões documentais abertas. Não é homologação institucional, validação criptográfica universal ou afirmação de ausência geral de irregularidades.

> **Nenhum dos achados textuais, temporais, geográficos ou de identificação isoladamente demonstra voto duplicado, fraude, autoria ou manipulação do resultado. A função desta auditoria é formular perguntas verificáveis e preservar evidência.**

## Fontes e cadeia de evidência
*Registro de fontes 1–5 de 14*

### S1 · V7 edição pública R1/R2; complemento 18K–18L.5 (17/12); README e nota técnica

V7_R2_nota.pdf. Nota local; edição pública anterior mantida.

Referência pública: https://github.com/adilmarchagas-lab/auditoria-eleicoes-2026/tree/main/reproducao-v1

Digest: b8a3ee44a77899b9282bcf8099d4ade3c2ae751ffe47d9cbd7ffb2dca3060f27

### S2 · V7 matriz de fechamento R2 (28/12), incluindo inventário lógico nacional MR

OIE_V7_MATRIZ_FECHAMENTO_E_RESSALVAS_R2.json. A posição do terminal foi atualizada por S10; não publicar matriz interna.

Documento consultado no acervo de trabalho; publicação do arquivo bruto não autorizada.

Digest: 9e6b1c16481afb766f61bbcf96afa3984d0d7493216588fc0210121da09c96c8

### S3 · 18N.7 R2, 18N.15 e 18N.19; portal e acervo público MR

18N7.pdf. Relatório nacional 18N.7 confrontado; acervo público tem versões próprias.

Referência pública: https://github.com/adilmarchagas-lab/auditoria-eleicoes-2026/tree/main/reproducao-mr-v1

Digest: ab91216d089807cfc9d1692fe7327405c052329b4e523dcaad4b873a19ca8ccf

### S4 · 18N.19 recorrência (23/12)

18N19.pdf. Recorrência por equipamento principal associado ao BWEB.

Referência pública: https://github.com/adilmarchagas-lab/auditoria-eleicoes-2026/tree/main/reproducao-mr-v1/recorrencia-r1

Digest: bb89555b25e1c1c402cd5a5a77a2e6ee41594a817361a84af3d0276f83f73d5f

### S5 · 18N.21 R1.2.1 (26/12); identificadores e geração

18N21.pdf. Fechamento documental, sem releitura de todos os brutos nesta edição.

Documento consultado no acervo de trabalho; publicação do arquivo bruto não autorizada.

Digest: ea54c6f254d34911aad47db5442d1ee975667b26e5c931ce57e7afea8c6457b2

## Fontes e cadeia de evidência
*Registro de fontes 6–10 de 14*

### S6 · 18N.20 R3/R4/R5 e união de 86 casos com M10

OIE_FECHAMENTO_CONFERENCIA_M10_R26B_R12_V7_18N20_R5_R1.json. Conferência dos vetores persistidos.

Documento consultado no acervo de trabalho; publicação do arquivo bruto não autorizada.

Digest: 7e707bd92f5c10fdfee13be39e50a740f08c0bd7028a5091731beefdbbf6045f

### S7 · Relatório nacional M10 V1.5, 11/12, pp. 1, 3–13 e 118–120

M10_RELATORIO_NACIONAL_V1_5_PADRAO_V7.pdf. Texto consultado via Drive; digest informado pelo Drive, não calculado localmente.

Documento consultado no acervo de trabalho; publicação do arquivo bruto não autorizada.

Digest: 60386d7687bd346238e71e0d4c8d0f06dc0c94e9f899a9cd3697db9b39b0983f

### S8 · Portal M10.21 V1.2, revisão da base agregada (commit de 30/12)

index.html. Git blob SHA-1, não SHA-256. Recontagem direta da estrutura pública records.

Referência pública: https://github.com/adilmarchagas-lab/auditoria-eleicoes-2026/blob/6fbcabf3321c96587e5be25ef3c3cd1bd9e9dfad/mesarios/index.html

Digest: c55509b51ccc98bffe294f8805959dc53bfdad06

### S9 · M10.20 termo e matriz R2.9 E (29/12)

OIE_M10_20_MATRIZ_FECHAMENTO_E_RESSALVAS_R1.json. Matriz e resultados R2.4/R2.5/R2.8/R2.9 lidos; sem publicar arquivos restritos.

Documento consultado no acervo de trabalho; publicação do arquivo bruto não autorizada.

Digest: c7270642c5ff8c98418b25a721561d0c13b45fac92f887234960e203dc36b541

### S10 · V7 18M.2 R1.6 (31/12), pacote consolidado

OIE_18M2_R16_FECHAMENTO_TECNICO_COM_RESSALVAS.zip. R1.2–R1.5 verificados na R1.6; recorte atualizado.

Documento consultado no acervo de trabalho; publicação do arquivo bruto não autorizada.

Digest: 5dbdca2cec4c7f3e7c1bacb3c1abdf105f34501654ffb682cab909333499118c

## Fontes e cadeia de evidência
*Registro de fontes 11–14 de 14*

### S11 · Relatório híbrido GEDAI/MR R2 (30/12), pp. 2–12

OIE_Relatorio_Hibrido_GEDAI_MR_2026_R2.pdf. Documento recebido e recontagem de anexos no estudo anterior; leitura do relatório; não nova varredura GEDAI.

Documento consultado no acervo de trabalho; publicação do arquivo bruto não autorizada.

Digest não recalculado nesta edição.

### S12 · Relatório I e MR × votação presidencial R1 (29/12)

OIE_Relatorio_MR_Identificadores_Votacao_Dois_Turnos_R1.pdf. Relatório público e texto conferido.

Referência pública: https://github.com/adilmarchagas-lab/auditoria-eleicoes-2026/tree/main/reproducao-mr-v1/identificadores-votacao-r1

Digest não recalculado nesta edição.

### S13 · Estudo fornecido: Urnas em seções diferentes, 29/12, pp. 1–8

Urnas_em_secoes_diferentes_2026.pdf. Material de terceiro; leitura do método e síntese. Comparação localizada com S9/S10.

Documento consultado no acervo de trabalho; publicação do arquivo bruto não autorizada.

Digest não recalculado nesta edição.

### S14 · Controle integrado R9 de 31/12

OIE_CONTROLE_INTEGRADO_MR_MESARIOS_R9.csv. Somente totais de status são públicos; sem números de protocolo, links privados ou comprovantes.

Documento consultado no acervo de trabalho; publicação do arquivo bruto não autorizada.

Digest: ee5bdd80d9d8a4af4702cfdc5c49e50a359b85fb7b99ac6947a327043116282a
