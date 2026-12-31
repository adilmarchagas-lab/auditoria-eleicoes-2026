# Auditoria Eleições 2026 — V7

**Desenvolvimento Adilmar Chagas** · Edição de consulta R1 · 15/12/2026

Auditoria independente dos arquivos eleitorais dos dois turnos. Esta edição documenta resultados, metodologia, evidências e ressalvas. Não constitui homologação integral.

## Atualização documental — etapa 18K (17/12/2026)

A DPC-PC AC URNA v1, versão 1.1, recebida após o fechamento, prevê reconhecimento excepcional do certificado após o vencimento nominal para modelos legados em operação oficial (itens 4.5.2 e 6.3.2). A previsão precisa integrar a interpretação dos resultados; o vencimento isolado não demonstra ausência de autorização. O Parecer CTTI nº 388, a vigência da política, o alcance sobre novas emissões e a revogação histórica ainda estão em apuração. [Nota complementar 18K](https://github.com/adilmarchagas-lab/auditoria-eleicoes-2026/tree/main/reproducao-v1/conformidade-18k).

## Fechamento nacional — complemento V1 (16/12/2026)

**199.942/199.942 registros do recorte R1 reproduzidos após reconciliação.** Execução original: 199.840 sem divergência, 102 divergências exclusivas de representação DER; 102/102 reconciliadas, zero persistentes e inconclusos. Controles históricos: 3.199.086/3.199.188. 599.884 hashes inscritos e 599.884 assinaturas de conteúdo conferentes. 48 grupos processados, 2.020 checkpoints. Não constitui homologação integral, nem verificação de todos os votos.

- [Relatório de fechamento e dados](reproducao-v1/fechamento/README.md)
- [Pacote de evidências ZIP](https://raw.githubusercontent.com/adilmarchagas-lab/auditoria-eleicoes-2026/c01e1b27d235e8dba98eecb67540de9d68342c75/reproducao-v1/fechamento/RECONCILIACAO_102.zip) — SHA-256 `64e12806c4ab753f32b1948282fd7918f4679a1b3e4d7123e5d273096922825e`
- [Portal atualizado](https://adilmarchagas-lab.github.io/auditoria-eleicoes-2026/reproducao-v1/)

## Resultados consolidados

| Indicador | Quantidade |
|---|---:|
| Registros seção-turno inventariados | 998.414 |
| Associados à referência AC URNA expirada | 199.942 (20,03%) |
| Primeiro turno | 99.985 |
| Segundo turno | 99.957 |
| Ocorrências temporais prioritárias | 98 |
| Identificadores legados distintos na base | 101.756 |
| Identificadores legados distintos nas 98 ocorrências | 54 |
| Fontes históricas reconferidas | 37 |

Os identificadores legados não devem ser confundidos com hashes DER; a recontagem nacional observou 101.756 valores distintos em cada categoria. Os registros seção-turno não equivalem a urnas físicas distintas ou votos inválidos. O campo notBefore não prova a data efetiva de emissão. O vencimento não comprova fraude, adulteração ou nulidade de votos. A raiz antiga, revogação histórica e autenticação SW/CEPESC permanecem com ressalvas.

## Carta aberta à sociedade brasileira

- [Carta aberta do OIE — versão integral revisada e consulta pública](https://adilmarchagas-lab.github.io/auditoria-eleicoes-2026/carta-aberta/) · 16/12/2026.
- [Texto integral no repositório](carta-aberta/CARTA_ABERTA_OIE_2026.txt).

## Reprodução técnica independente — V1

- [Ambiente público de reprodução](https://adilmarchagas-lab.github.io/auditoria-eleicoes-2026/reproducao-v1/)
- [Manual, código e casos piloto](reproducao-v1/README.md)
- [Abrir notebook Colab](https://colab.research.google.com/github/adilmarchagas-lab/auditoria-eleicoes-2026/blob/main/reproducao-v1/REPRODUCAO_V7.ipynb)

Os pilotos foram a etapa inicial; a reprodução nacional do recorte R1 e sua reconciliação foram concluídas. A reprodução por terceiros permanece aberta.

## Acervo e reprodução

- [Arquivos publicados no GitHub](https://github.com/adilmarchagas-lab/auditoria-eleicoes-2026/tree/main/consulta-r1)
- [Espelho opcional de segurança no Google Drive](https://drive.google.com/drive/folders/1k41hETtt4GiILeO0O65Gk4cAMQgbgc2h) — nove arquivos originais da edição R1 e subpasta separada do complemento V1.
- [Relatório técnico R1 (316 páginas)](https://github.com/adilmarchagas-lab/auditoria-eleicoes-2026/blob/9a13eca206e998ec44c26b3f877fd263af54261f/consulta-r1/V7_RELATORIO_EDICAO_PUBLICA_CANDIDATA_R1.pdf)
- [Resumo executivo](https://github.com/adilmarchagas-lab/auditoria-eleicoes-2026/blob/9a13eca206e998ec44c26b3f877fd263af54261f/consulta-r1/V7_RESUMO_EXECUTIVO_V6.pdf)
- [Base ZIP](https://github.com/adilmarchagas-lab/auditoria-eleicoes-2026/blob/9a13eca206e998ec44c26b3f877fd263af54261f/consulta-r1/V7_CANDIDATOS_DADOS.zip)

SHA-256 da base ZIP: `f6c47be4772e79ddd9fa4adcc772c20878370e4a0462cfa001ead69705a8198b`.

A edição preserva os arquivos R1 sem alterar seus bytes. Para reproduzir, baixe o ZIP e o verificador da mesma edição, execute `python VERIFICAR_BASE_V7.py V7_CANDIDATOS_DADOS.zip` e compare os hashes externos com referência confiável. O verificador não reexecuta a criptografia eleitoral nacional.

## Escopo da publicação

A versão de consulta não inclui o acervo privado, os oito motores históricos, as duas dependências do TSE nem os binários amostrais. Não foi atribuída licença aberta automaticamente. Correções e contribuições técnicas podem ser apresentadas nas Issues, sem divulgar dados pessoais. O relatório registra a resposta institucional do TSE de 27/11/2026; o andamento posterior do recurso não foi reconferido nesta edição.

## Auditoria nacional da mídia de resultado — MR (18N.7 R2)

- [Portal público do módulo MR](https://adilmarchagas-lab.github.io/auditoria-eleicoes-2026/mr/) · [atualizações da investigação e divulgação](https://adilmarchagas-lab.github.io/auditoria-eleicoes-2026/mr/#atualizacoes).
- [Relatório técnico integrado da OIE (12 páginas)](reproducao-mr-v1/documentos/V7_18N7_RELATORIO_INTEGRADO_OIE_MR_R2.pdf) · [texto e metodologia](reproducao-mr-v1/RELATORIO.md).
- [Acervo de reprodução MR](reproducao-mr-v1/README.md) · [dados](reproducao-mr-v1/dados/) · [verificador SHA-256 e recontagem](reproducao-mr-v1/VERIFICAR_MR.py) · [notebooks](reproducao-mr-v1/codigo/).
- [Relatório OIE anterior, preservado](reproducao-mr-v1/documentos/Relatorio_MR_2026_vertical.pdf) · [confronto dos 28 lotes](reproducao-mr-v1/dados/COMPARACAO_OIE_UF_2T.csv).

A leitura de 998.354 seções-turno VOTA identificou 497.702 seções com a mensagem A no segundo turno (99,70%) e 531.983 eventos únicos. O fechamento é computacional com ressalvas: oito casos mantêm diferenças de mensagens de LOG, não votos perdidos; causa operacional indeterminada. A publicação não certifica a eleição nem demonstra interferência ou alteração de votos. A reexecução integral requer os insumos originais; o verificador local recalcula a referência tabular e os agregados públicos.

## Relatório I — Identificadores de MR nos dois turnos (22/12/2026)

- [Relatório técnico R1 (13 páginas)](reproducao-mr-v1/identificadores-r1/OIE_V7_RELATORIO_MR_ID_DOIS_TURNOS_R1.pdf) · [acervo de evidências e recontagem](reproducao-mr-v1/identificadores-r1/OIE_V7_MR_ID_DOIS_TURNOS_ACERVO_R1.zip).
- [Metodologia, tabelas e código histórico](reproducao-mr-v1/identificadores-r1/README.md) · [Portal MR: identificadores](https://adilmarchagas-lab.github.io/auditoria-eleicoes-2026/mr/#identificadores).

286 identificadores textuais comuns às janelas dos dois turnos; 285 com ao menos uma geração registrada coincidente; 19 com início de ADH associado nos dois períodos. Dois casos de ajuste explícito de relógio nos dois dias de votação foram conferidos nos logs originais. Releitura do recorte completa: 981 logs, 1.113 ocorrências; 84/84 comparações com a 18N.15 após complemento SP2. O estudo não demonstra reutilização física irregular, alteração de votos ou divergência na totalização. O cruzamento com as mensagens A e B permanece uma etapa posterior.

## Relatório complementar — Identificadores de MR × votação presidencial (29/12/2026)

**924 seções distintas** cruzadas com as tabelas derivadas da V04B nos dois turnos, incluindo os **42 pares** publicados com serial textual coincidente. O acervo reúne os votos por seção, a consolidação territorial e o detalhamento nominal do 1T em 389 seções (535 pendentes). O cruzamento não demonstra reutilização física da mídia nem alteração de votos.

- [Relatório PDF (8 páginas)](reproducao-mr-v1/identificadores-votacao-r1/OIE_Relatorio_MR_Identificadores_Votacao_Dois_Turnos_R1.pdf) · [Tabelas e evidências ZIP](reproducao-mr-v1/identificadores-votacao-r1/OIE_MR_ID_VOTACAO_DOIS_TURNOS_BASES_R1.zip) · [Metodologia, fontes e manifesto](reproducao-mr-v1/identificadores-votacao-r1/README.md) · [Portal MR](https://adilmarchagas-lab.github.io/auditoria-eleicoes-2026/mr/#identificadores-votacao).

## Relatório técnico 18N.15 — Mensagens da mídia de resultado (R1 revisada)

Validação nacional de **998.354 logs em 56 lotes**, com tabelas por UF, período, modelo e escopo do log. A edição documenta as duas exceções de adjacência da mensagem A, as 16 sessões com início do VOTA sem A após o reconhecimento da mídia e a releitura de 47 ocorrências da mensagem B.

- [Relatório em PDF](reproducao-mr-v1/mensagens-r1/OIE_V7_18N15_RELATORIO_MENSAGENS_MR_R1.pdf) · [Método, confronto com a V7 e ressalvas](reproducao-mr-v1/mensagens-r1/README.md)
- [Ocorrências por UF](reproducao-mr-v1/mensagens-r1/dados/OCORRENCIAS_POR_UF.csv) · [Sessões GAP](reproducao-mr-v1/mensagens-r1/dados/SESSOES_GAP.csv) · [Sessões com metadados de MR](reproducao-mr-v1/mensagens-r1/dados/SESSOES_MR_METADADOS.csv)
- [Verificador](reproducao-mr-v1/mensagens-r1/verificar.py) · [Manifesto SHA-256](reproducao-mr-v1/mensagens-r1/SHA256SUMS.txt) · [Proveniência](reproducao-mr-v1/mensagens-r1/dados/PROVENIENCIA.json)

## Complemento 18N.15 — Universo nacional A/B (23/12/2026)

A recontagem de todos os períodos registrados nas fontes 18N.15 totaliza **1.635.371 registros A/B** (1.634.684 A e 687 B), incluindo 1.103.097 entre turnos e 532.195 no dia do 2T. Eventos deduplicados dentro de cada LOG.JEZ, não globalmente entre fontes; não equivalem a falhas físicas ou votos. [Nota técnica, tabela e verificador](reproducao-mr-v1/universo-r1/README.md) · [Portal MR — universo nacional](https://adilmarchagas-lab.github.io/auditoria-eleicoes-2026/mr/#universo-mensagens).


## Relatório 18N.19 R1 — Recorrência nacional de MR (23/12/2026)

Recontagem de 499.178 seções/IDs BWEB distintos do 2º turno. No principal, nos períodos entre turnos e dia 2T: **496.844 urnas com 2+ mensagens, 145 com 10+, 664 com A e B**. Somente no dia do segundo turno, são 21.884 com 2+ e 210 com A e B no principal. As contagens não são falhas independentes nem demonstram alteração de votos.

- [Portal MR — recorrência nacional](https://adilmarchagas-lab.github.io/auditoria-eleicoes-2026/mr/#recorrencia-mr)
- [Relatório técnico (37 páginas)](reproducao-mr-v1/recorrencia-r1/OIE_V7_18N19_RELATORIO_RECORRENCIA_MR_R1.pdf) · [acervo, tabelas por UF e reprodução](reproducao-mr-v1/recorrencia-r1/README.md).

## Consolidação pública V7 R3 — 31/12/2026

**Fechamento técnico com ressalvas · Homologação integral: NÃO.**

- [Página HTML da edição R3](https://adilmarchagas-lab.github.io/auditoria-eleicoes-2026/relatorios-consolidados-r3/) · [Índice e dados no GitHub](relatorios-consolidados-r3/README.md)
- [Relatório consolidado nacional — PDF](relatorios-consolidados-r3/OIE_V7_R3_RELATORIO_CONSOLIDADO_PUBLICO.pdf)
- [Mesários multisseção — relatório atualizado](relatorios-consolidados-r3/OIE_V7_R3_03_MESARIOS_MULTISSECAO.pdf)
- [Quesitos técnicos ao TSE e TREs](relatorios-consolidados-r3/OIE_V7_R3_06_QUESITOS.pdf)

A edição preserva as fontes e os fechamentos anteriores. Coincidências textuais e divergências de leitura não constituem prova de fraude, duplicidade de votos ou presença simultânea.
