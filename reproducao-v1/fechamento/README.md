# Fechamento da reprodução nacional — V7 / R1

**OIE — Observatório Independente Eleitoral**  
**Desenvolvimento Adilmar Chagas**  
Complemento técnico V1 · 16 de dezembro de 2026

## Atualização documental — etapa 18K (17/12/2026)

A DPC-PC AC URNA v1, versão 1.1, recebida após o fechamento, prevê reconhecimento excepcional do certificado após o vencimento nominal para modelos legados em operação oficial (itens 4.5.2 e 6.3.2). A previsão precisa integrar a interpretação dos resultados; o vencimento isolado não demonstra ausência de autorização. O Parecer CTTI nº 388, a vigência da política, o alcance sobre novas emissões e a revogação histórica ainda estão em apuração. [Nota complementar 18K](https://github.com/adilmarchagas-lab/auditoria-eleicoes-2026/tree/main/reproducao-v1/conformidade-18k).

## 1. Conclusão e alcance

A execução nacional do projeto reproduziu os 199.942 registros seção-turno previamente selecionados na edição R1 por associação à referência AC URNA expirada. O recorte inclui 99.985 registros no primeiro turno e 99.957 no segundo, 199.884 VOTA e 58 SA, distribuídos em 48 grupos UF-turno não vazios. A R1 inventariou 998.414 registros seção-turno; o presente trabalho não repetiu a seleção sobre todo esse universo nem constitui uma auditoria de todos os votos. A proporção de 20,03% refere-se ao inventário R1, não a equipamentos físicos distintos.

A primeira reprodução nacional, encerrada às 15h22min48s (UTC−3) de 16/12/2026, examinou todos os registros do recorte. Foram 199.840 reproduções sem divergência e 102 reprovações exclusivas do controle de representação do certificado. A reconciliação seletiva, encerrada às 16h47min01s (UTC−3), confirmou os 102 casos, sem divergências persistentes ou casos inconclusos. Os resultados históricos permanecem intactos: não se altera retroativamente o resultado do motor congelado.

## 2. Recontagem e controles

| Indicador | Resultado |
|---|---:|
| Registros processados | 199.942 |
| Grupos UF-turno processados | 48/48 |
| Checkpoints selecionados e reconferidos pelo Colab | 2.020 |
| Controles originais aprovados | 3.199.086/3.199.188 |
| Elos matemáticos folha → AC de referência | 199.942 |
| Blocos HW com digest e assinatura conferentes | 199.942 |
| Assinaturas individuais de conteúdo conferentes | 599.884 |
| Hashes SHA-512 de conteúdo inscritos conferentes | 599.884 |
| Ocorrências prioritárias por condição temporal | 98 |
| Hashes de campo legado distintos observados | 101.756 |
| Hashes DER delimitado distintos observados | 101.756 |
| Divergências de representação originais | 102 |
| Divergências reconciliadas | 102 |
| Divergências persistentes / inconclusos | 0 / 0 |
| Registros reproduzidos após reconciliação | 199.942 |

Os dois totais de hashes distintos coincidem neste recorte, mas a identidade de hash do campo e a identidade DER são conceitos distintos. O número de registros não equivale a número de urnas físicas. O campo `grupos_concluidos` do progresso original conta 18 grupos sem qualquer reprovação; a cobertura é de 48 grupos processados, conforme ausência de pendências e a tabela individual de grupos. Os 102 controles de sufixo continuam falsos no histórico. A aprovação de 199.942 registros após reconciliação não equivale a reescrever 3.199.188 controles originais como aprovados.

## 3. Reconciliação dos 102 casos

Distribuição de bytes posteriores ao DER no recorte: 112.529 sem bytes adicionais; 74.795 com 00; 12.516 com 0000; 102 com 000000. A rotina original admitia no máximo dois bytes zero, além da coincidência do hash histórico. Todos os 102 casos exibiram campo de 946 bytes, DER delimitado de 943 bytes e três bytes zero após o DER. São 51 certificados DER distintos, observados nas mesmas 51 chaves UF/município/zona/seção nos dois turnos.

| UF | 1º turno | 2º turno | Total |
|---|---:|---:|---:|
| AM | 2 | 2 | 4 |
| BA | 4 | 4 | 8 |
| CE | 4 | 4 | 8 |
| DF | 2 | 2 | 4 |
| ES | 3 | 3 | 6 |
| GO | 3 | 3 | 6 |
| MA | 2 | 2 | 4 |
| MG | 4 | 4 | 8 |
| PA | 5 | 5 | 10 |
| PB | 1 | 1 | 2 |
| PE | 1 | 1 | 2 |
| PR | 2 | 2 | 4 |
| RJ | 6 | 6 | 12 |
| SP | 11 | 11 | 22 |
| ZZ | 1 | 1 | 2 |
| **Total** | **51** | **51** | **102** |

A reconciliação exige igualdade das medidas de VSC e conteúdos primários, identidade com R1, igualdade dos demais controles e dos campos históricos, DER delimitado e sufixo exato. Não se autoriza aceitação genérica de bytes adicionais. Foram realizadas quatro contraprovas por caso: sufixo alterado, hash DER alterado, comprimento DER alterado e elo X.509 reprovado. Na sessão final foram reexecutados 90 casos; 12 foram recuperados de uma sessão anterior, com conferência de evidências e assinaturas. A releitura anterior dos conteúdos primários dos 12 casos foi reaproveitada.

## 4. Evidências e cadeia de custódia documental

- Motor congelado: commit `42ca1137433786befc736157ee078d0c08396435`; SHA-256 composto `c842eb2e978791460042546564c6438836486112c3ce559cfe87acb89880177a`.
- Base R1: commit `9a13eca206e998ec44c26b3f877fd263af54261f`; SHA-256 ZIP `f6c47be4772e79ddd9fa4adcc772c20878370e4a0462cfa001ead69705a8198b`.
- Referência AC DER: SHA-256 `dc20a4c3b8aef01794b80efe8e143e1fbf719707e00bb0d4ba8865191dc2731d`. Cópia histórica de espelho, sem autenticação da cadeia superior.
- [Pacote original de reconciliação](https://raw.githubusercontent.com/adilmarchagas-lab/auditoria-eleicoes-2026/c01e1b27d235e8dba98eecb67540de9d68342c75/reproducao-v1/fechamento/RECONCILIACAO_102.zip): 6.798.610 bytes, 414 membros, 413 arquivos manifestados, 102 JSONs individuais e 306 evidências (VSC, campo integral e DER). SHA-256 `64e12806c4ab753f32b1948282fd7918f4679a1b3e4d7123e5d273096922825e`.
- SHA-512 do ZIP: `e68d381f49755972394eea72b087b3b990b72abd2711318d18c56c63843c4bac8b44e6084ca7ed60e84b5a9244787e4d1cf18831999e032f2b49ea0eec884834`.

A conferência complementar local verificou o CRC do pacote, todos os 413 hashes, os vínculos dos 102 JSONs com o catálogo e manifesto de checkpoints, igualdade das medidas entre execução original e reexecução, hashes dos VSCs, DER e campos completos, pares entre turnos e os 102 elos X.509 contra a referência histórica. Os 2.020 checkpoints foram reconferidos pelo Colab; não estão incluídos integralmente no pacote público, que preserva o manifesto de seus hashes. A conferência local não foi uma terceira releitura dos arquivos BU/RDV/LOG primários nem uma verificação independente por terceiros.

Arquivos públicos: [resumo final](RESUMO_RECONCILIACAO.json), [triagem](TRIAGEM.json), [progresso original](PROGRESSO_ORIGINAL.json), [catálogo original das divergências](CATALOGO_102.json), [manifesto dos checkpoints](CHECKPOINTS_SHA256.json), [manifesto do ZIP](SHA256SUMS.txt). O verificador deste complemento permite conferir a cópia baixada; os notebooks permitem nova execução a partir das fontes.

## 5. Ressalvas que permanecem

O vencimento da AC de referência (18/07/2026 às 21h59min57s UTC) antecede as duas datas eleitorais consideradas. A igualdade matemática das assinaturas não equivale à validação completa da cadeia de confiança, validade temporal, política de certificação ou revogação histórica. A condição notBefore posterior ao vencimento da AC foi reproduzida em 98 registros; não prova a data efetiva de emissão, instalação ou uso do certificado.

Continuam fora do fechamento a autenticação da raiz antiga e da cadeia superior, comprovação da revogação histórica, SW/CEPESC e conteúdos auxiliares não disponíveis, SHA integral de todos os ZIPs e a busca independente sobre os demais registros do inventário. A resposta institucional do TSE de 27/11/2026 consta do relatório histórico R1; não se presume desfecho do recurso ou nova resposta. Não se conclui fraude, adulteração, invalidade de votos, nem homologação integral. A reprodução foi executada no âmbito do próprio projeto e disponibilizada para escrutínio e reprodução por terceiros.

## 6. Reprodução e consulta

1. Baixe o [ZIP](https://raw.githubusercontent.com/adilmarchagas-lab/auditoria-eleicoes-2026/c01e1b27d235e8dba98eecb67540de9d68342c75/reproducao-v1/fechamento/RECONCILIACAO_102.zip) e execute `python verificar_fechamento.py /caminho/RECONCILIACAO_102.zip` nesta pasta. Com `--ac ../sete-casos/referencias/acurna.pem` e a dependência cryptography instalada, o verificador também testa os elos X.509 dos 102 DER.
2. Para reproduzir diretamente a partir das fontes: [Colab nacional](https://colab.research.google.com/github/adilmarchagas-lab/auditoria-eleicoes-2026/blob/main/reproducao-v1/nacional/NACIONAL_AUTOMATICO.ipynb), [Colab de reconciliação](https://colab.research.google.com/github/adilmarchagas-lab/auditoria-eleicoes-2026/blob/main/reproducao-v1/nacional/RECONCILIACAO_102_RETOMADA.ipynb). As fontes e versões são fixadas pelo motor original; preservar as saídas e os erros.
3. Consulte [manual e código](../README.md) e registre divergências nas Issues, sem publicar dados pessoais.

Este complemento não substitui nem modifica a edição R1, seus nove arquivos ou o motor congelado. A divulgação do pacote de evidências inclui arquivos VSC públicos de origem, não logs brutos ou títulos de eleitores. Nenhuma licença adicional foi atribuída automaticamente.

## Disponibilidade autônoma no GitHub

O ZIP original está versionado no [commit de publicação](https://github.com/adilmarchagas-lab/auditoria-eleicoes-2026/blob/c01e1b27d235e8dba98eecb67540de9d68342c75/reproducao-v1/fechamento/RECONCILIACAO_102.zip). O download não depende de conta ou acesso ao Google Drive. Os 16 fragmentos de transferência foram reagrupados pelo GitHub Actions, com SHA-256, SHA-512, CRC e 413 hashes internos conferidos. [Registro da montagem](https://github.com/adilmarchagas-lab/auditoria-eleicoes-2026/actions/runs/49895151789). O Drive é somente um espelho; a reprodução nacional em Colab continua usando armazenamento de checkpoints conforme as instruções do notebook.
