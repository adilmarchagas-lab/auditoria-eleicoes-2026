# V7 — Etapa 3: reprodução das 98 prioridades

Desenvolvimento Adilmar Chagas. Catálogo histórico reduzido da etapa 18D2: 98 registros seção-turno (45/53), 21 UF-turnos, 54 referências de certificados distintas. Os hashes de RESULTADOS_98.json e FONTES.json foram conferidos contra o manifesto histórico antes da seleção de campos; o arquivo público não inclui CN, eventos de log, binários nem dados de eleitores. A fonte da AC é a cópia pública preservada na etapa 2, com hash DER obrigatório.

[Executar Colab](https://colab.research.google.com/github/adilmarchagas-lab/auditoria-eleicoes-2026/blob/main/reproducao-v1/98-prioridades/REPRODUCAO_98.ipynb).

A obtenção remota usa URLs oficiais no padrão dos ZIPs de totalização, sondagem HTTP Range para ETag e tamanho atuais, Range estrito durante a leitura, e comparação obrigatória do SHA-256 do catálogo histórico (ordem do ZIP e campos nome, tamanho, tamanho comprimido, CRC e offset, método V5.8). ETag observado nesta execução não é ETag histórico. Se a fonte divergir, o grupo é interrompido, sem aceitar outra fonte silenciosamente. O CRC é o dos membros, não do ZIP integral. É possível usar ZIPs locais, sujeitos ao mesmo catálogo.

35 controles principais por ocorrência: 16 hashes/tamanhos/CRC dos quatro membros; 10 de certificado, elo X.509 e datas; 2 de bloco HW; 1 de quantidade listada; 6 de hashes inscritos e assinaturas de BU, RDV e LOG. Assinaturas HW ECDSA P521-SHA512 sobre digest SHA512, conforme método histórico; decodificação estrutural independente do TSE. Preservamos os dois hashes do certificado, classificação da representação e sufixo, aceitando apenas vazio ou exatamente 00, com correspondência ao hash histórico. Não se infere a finalidade do byte. A referência histórica não fixa ambos os hashes para todos os casos; a nova execução os registra. Controles negativos sintéticos não comprovam dados reais.

Meta: 98/98, 3430/3430 controles, 98 elos, 98 blocos, 294 hashes inscritos e 294 assinaturas individuais. Não constitui homologação integral; não autentica a raiz, revogação, SW/CEPESC ou votos. notBefore é início declarado de validade, não prova emissão ou instalação.

O Colab gera JSONs por caso, resumo, SHA256SUMS e commit. Use grupos opcionais para ensaios; não confunda lote parcial com resultado integral. Não publica arquivos brutos. A execução real V1 está registrada abaixo.

## Execução V1 e reconciliação DER — 16/12/2026

A execução reportada do Colab obteve 93/98, 3425/3430 controles, 98 elos, 98 blocos, 294 assinaturas HW e 294 hashes inscritos, sem interrupções. Cinco casos falharam exclusivamente no controle sufixo_controlado: a V1 aceitava somente vazio ou 00. Distribuição observada: 56 sem sufixo, 37 com 00, cinco com 0000. O [registro transcrito](resultado_v1_reportado.json) não substitui o ZIP original, ainda não recebido.

Os cinco VSCs foram recuperados do acervo histórico e reextraídos localmente, conferindo SHA256, SHA512, hash histórico do campo, serial, datas e assinatura X.509 contra a AC preservada. Em todos: campo 946 bytes, DER 944 bytes, sufixo exatamente 0000. São três certificados distintos. [Diagnóstico e referências congeladas](diagnostico_der_5.json). Não atribuímos uma finalidade ao sufixo, nem inferimos adulteração. Não foram reexecutadas localmente as assinaturas de conteúdo dos cinco; estas constam da execução reportada.

A V1.1 não flexibiliza o sufixo genericamente. Nos cinco casos identificados, exige SHA256 VSC e coincidência dos dois hashes, dos dois comprimentos e do sufixo exato. Nos demais mantém a regra V1. O catálogo histórico permanece idêntico. Testes negativos cobrem sufixos e hashes incompatíveis. Nova execução integral V1.1 pendente; não se declara 3430/3430 até recebê-la. Todas as ressalvas anteriores permanecem.

## Fechamento V1.1 — execução reportada em 16/12/2026

Às 05:58:19 UTC, o executor informou 98/98 casos, 3430/3430 controles, zero divergências e zero casos não concluídos em uma única execução da V1.1. Foram reportados 98 elos X.509, 98 blocos HW, 294 assinaturas individuais e 294 hashes inscritos conferentes; 54 referências históricas e 54 hashes DER distintos. A distribuição de sufixos permaneceu 56/37/5 (vazio/00/0000). Consulte o [registro transcrito da V1.1](resultado_v11_reportado.json), mantendo o resultado V1 e o diagnóstico anteriores. O ZIP original e COMMIT_EXECUTADO.txt ainda não foram recebidos para conferência; o commit indicado é a referência publicada, não uma comprovação do checkout efetuado pelo executor. Não houve corroboração externa nem homologação integral. O fechamento se limita às 98 ocorrências selecionadas e aos controles efetivamente implementados. A reprodução nacional permanece pendente.
