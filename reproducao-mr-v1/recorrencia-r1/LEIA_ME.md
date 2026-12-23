# OIE | ACUrna V7 — 18N.19 R1
## Recorrência nacional de mensagens MR
23/12/2026 • Desenvolvimento Adilmar Chagas/OIE

Recontagem derivada de 18N.15 R1 e dos produtos R3; não é nova leitura
dos logs brutos nem demonstração de fraude, perda ou alteração de votos.
A = "Problema ao desmontar a MR"; B = "Falha ao desmontar mídia de resultado".
São contagens de mensagens literais; uma sequência pode produzir várias
mensagens, portanto não se deduz quantidade de falhas independentes.

**Principal:** mensagens atribuídas ao ID BWEB da seção no intervalo
entre turnos + dia do 2T. Universo 499.178 identificadores distintos.
**Principal no dia:** apenas DIA_2T, excluídos históricos.
**Log da seção no dia:** inclui registros históricos aninhados; não atribuir
automaticamente todas as mensagens à urna BWEB da seção.

## Arquivos
- UNIVERSO_2T.csv: 499.178 registros, completos inclusive zero e um.
- RECORRENTES_POR_UF: 28 CSVs (27 UFs + exterior ZZ), 496.844 registros
  com total_principal >= 2. Os hashes de cada registro estão no universo.
- ALTA_RECORRENCIA_10MAIS.csv: 145 registros no principal.
- AMBOS_A_B_PRINCIPAL.csv: 664 casos com A > 0 AND B > 0.
- B_2MAIS_PRINCIPAL.csv: 11 registros com B >= 2 no principal.
- ALTA_RECORRENCIA_DIA2_PRINCIPAL_10MAIS.csv: 33 registros.
- AMBOS_A_B_DIA2_PRINCIPAL.csv: 210 registros.
- ALTA_RECORRENCIA_DIA2_LOG_10MAIS.csv: 101 registros de seção-log.
- AMBOS_A_B_DIA2_LOG.csv: 212 registros de seção-log.
- RESSALVAS_LOG_BWEB.csv: sete registros marcados REVER na R3 (preservados).
- CONSOLIDADO_UF.csv, DISTRIBUICAO_*.csv e RESUMO_RECONTAGEM.json:
  agregações. Todas as contagens podem ser refeitas a partir do universo.
- LITERAIS_UNICOS.csv, LITERAIS_ESCOPO.csv, RESUMO_18N15.json,
  R3_FECHAMENTOS.json: arquivos extraídos sem alteração do ZIP-fonte.
- SECOES_COM_B_NO_PRINCIPAL.csv: tabela pública OIE, conferida por SHA-256,
  B entre turnos e dia 2T, cruzada individualmente com os 664 casos.
- MANIFESTO_ENTRADAS.csv: hashes dos 28 selos e produtos-validados.
- SHA256SUMS.txt: hashes dos arquivos entregues (exceto o próprio manifesto).
- recontar.py: recontagem reproduzível com insumos originais da auditoria.
- relatorio.py: geração do PDF via Python/ReportLab.

## Dicionário
CSV delimitado por ponto e vírgula, UTF-8 com BOM nas tabelas derivadas.
Importar município TSE, zona, seção, chave e urna_bweb como texto.
Municípios são códigos oficiais presentes na referência, não nomes
inferidos. turno=2; chave=município+zona+seção; modelo conforme 18N.15.
A_entre_principal e B_entre_principal: ENTRE_TURNOS.
A_dia2_principal e B_dia2_principal: DIA_2T.
A_principal e B_principal: soma dos respectivos períodos.
total_principal = A_principal + B_principal.
total_dia2_principal = A_dia2_principal + B_dia2_principal.
A_dia2_log, B_dia2_log: contagens de todo o log da seção no dia 2T,
incluindo históricos; total_dia2_log = soma de A e B.
recorrente_* = 1 quando o total daquele escopo >= 2; 0 caso contrário.
ambos_* = 1 quando A > 0 E B > 0 naquele escopo; 0 caso contrário.
vinculo_log e log_bweb = valores da R3, sem reclassificação.
sha256_jez e sha256_logd = hashes do acervo 18N.15; sha256_jez também
conferido com R3. Modelo em branco quando fonte não fornece modelo.
No consolidado, campos lidas, A, B, total, recorrentes, ambos, alto10,
alto15, alto20, maximo referem-se ao principal entre turnos + dia 2T.
Campos principal_dia_* = urna principal no dia 2T; dia_* = log inteiro no
dia 2T. A_dia2 e B_dia2 no consolidado = mensagens do principal no dia.

## Reprodução dos resultados
O acervo original (não duplicado neste pacote) contém por lote de 2T:
<UF>2.csv.gz = produto de seção 18N.15; <UF>2.sel = selo de fechamento;
<UF>2.r3.csv.gz = SECOES.csv.gz do fechamento R3 correspondente.
Renomear/copiar os produtos originais para esses nomes e conferir hashes
no MANIFESTO_ENTRADAS.csv. ZIP-fonte nacional:
V7_18N15_RESULTADOS_MR.zip, SHA-256:
21a68c1670586d5487cabac71525e266cd37e255026c13c72cbde0ebc6a3b810.
Repositório público:
https://github.com/adilmarchagas-lab/auditoria-eleicoes-2026
Tabela de B:
https://github.com/adilmarchagas-lab/auditoria-eleicoes-2026/blob/main/reproducao-mr-v1/mensagens-r1/dados/SECOES_COM_B_NO_PRINCIPAL.csv
SHA-256 da tabela B: bce90efb2511938ba290124990ac6af1b0d67b3efcfc1dbc5728750ea975a594.

python recontar.py DIRETORIO_INSUMOS V7_18N15_RESULTADOS_MR.zip DIRETORIO_SAIDA SECOES_COM_B_NO_PRINCIPAL.csv
python relatorio.py DIRETORIO_SAIDA OIE_V7_18N19_RELATORIO_RECORRENCIA_MR_R1.pdf

A recontagem valida hash dos insumos, selo, cobertura, igualdade de hashes
JEZ e contagens A/B do dia, chaves e IDs BWEB distintos, e concilia B
entre turnos/dia com a tabela pública. Os hashes provam identidade dos
arquivos comparados, não ausência de problemas no sistema eleitoral.
O relatório preserva sete ressalvas de LOG/BWEB; não as interpreta como
erros de MR nem como alteração de votos. Não há novo teste primário.
