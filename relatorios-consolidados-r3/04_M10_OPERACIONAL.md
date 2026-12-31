# M10.20: registro, habilitação e cruzamento dos resultados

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
