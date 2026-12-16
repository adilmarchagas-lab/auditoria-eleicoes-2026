# V7 — Etapa 3: reprodução das 98 prioridades

Desenvolvimento Adilmar Chagas. Catálogo histórico reduzido da etapa 18D2: 98 registros seção-turno (45/53), 21 UF-turnos, 54 referências de certificados distintas. Os hashes de RESULTADOS_98.json e FONTES.json foram conferidos contra o manifesto histórico antes da seleção de campos; o arquivo público não inclui CN, eventos de log, binários nem dados de eleitores. A fonte da AC é a cópia pública preservada na etapa 2, com hash DER obrigatório.

[Executar Colab](https://colab.research.google.com/github/adilmarchagas-lab/auditoria-eleicoes-2026/blob/main/reproducao-v1/98-prioridades/REPRODUCAO_98.ipynb).

A obtenção remota usa URLs oficiais no padrão dos ZIPs de totalização, sondagem HTTP Range para ETag e tamanho atuais, Range estrito durante a leitura, e comparação obrigatória do SHA-256 do catálogo histórico (ordem do ZIP e campos nome, tamanho, tamanho comprimido, CRC e offset, método V5.8). ETag observado nesta execução não é ETag histórico. Se a fonte divergir, o grupo é interrompido, sem aceitar outra fonte silenciosamente. O CRC é o dos membros, não do ZIP integral. É possível usar ZIPs locais, sujeitos ao mesmo catálogo.

35 controles principais por ocorrência: 16 hashes/tamanhos/CRC dos quatro membros; 10 de certificado, elo X.509 e datas; 2 de bloco HW; 1 de quantidade listada; 6 de hashes inscritos e assinaturas de BU, RDV e LOG. Assinaturas HW ECDSA P521-SHA512 sobre digest SHA512, conforme método histórico; decodificação estrutural independente do TSE. Preservamos os dois hashes do certificado, classificação da representação e sufixo, aceitando apenas vazio ou exatamente 00, com correspondência ao hash histórico. Não se infere a finalidade do byte. A referência histórica não fixa ambos os hashes para todos os casos; a nova execução os registra. Controles negativos sintéticos não comprovam dados reais.

Meta: 98/98, 3430/3430 controles, 98 elos, 98 blocos, 294 hashes inscritos e 294 assinaturas individuais. Não constitui homologação integral; não autentica a raiz, revogação, SW/CEPESC ou votos. notBefore é início declarado de validade, não prova emissão ou instalação.

O Colab gera JSONs por caso, resumo, SHA256SUMS e commit. Use grupos opcionais para ensaios; não confunda lote parcial com resultado integral. Não publica arquivos brutos. Os resultados reais ainda não foram executados nesta nova etapa.
