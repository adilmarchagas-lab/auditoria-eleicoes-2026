# V7 — Nota complementar 18K: política de certificação e excepcionalidade

**Desenvolvimento Adilmar Chagas** · 17/12/2026

## Atualização de interpretação

A cópia recebida da DPC-PC AC URNA v1, versão 1.1 (40 páginas), traz referência ao Parecer CTTI nº 388 (3756469). Os itens 4.5.2 (p. 16–17) e 6.3.2 (p. 29–30) preveem reconhecimento excepcional da validade do certificado AC URNA após sua expiração nominal, enquanto os modelos legados dependentes continuarem em operação oficial. A política abrange os modelos UE2009, UE2010, UE2011, UE2013 e UE2015 (item 1.1, p. 9).

Essa disposição deve ser considerada na interpretação do achado de vencimento nominal. Não é correto deduzir, apenas do notAfter, que a utilização foi desprovida de previsão documental ou que os votos sejam inválidos. Em resposta de 27/11/2026, o TSE já havia informado uso excepcional, sem renovação ou substituição do certificado, e ausência de comprometimentos identificados à autenticidade, integridade ou validação criptográfica dos arquivos.

## Recontagem de cronologia

O fechamento criptográfico R1 permanece preservado: 199.942 registros seção-turno associados à AC URNA de referência, notAfter 18/07/2026 21:59:57 UTC. Os 98 casos prioritários (54 certificados DER distintos) têm notBefore posterior àquele instante.

A recontagem 18K, utilizando os VSC preservados e a base R1, reconferiu os 98 elos folha–AC. A cópia recebida da DPC declara criação e modificação em 03/09/2026 15:56:24 UTC. Em relação **apenas a esse metadado**:

| Classificação | Ocorrências | Certificados distintos |
|---|---:|---:|
| notBefore anterior | 48 | 26 |
| notBefore posterior | 50 | 28 |
| Total | 98 | 54 |

O notBefore não comprova a data real de emissão ou instalação; o metadado PDF não comprova aprovação, promulgação, publicação ou eficácia. Portanto, esses números **não** demonstram emissão sem autorização, retroatividade ou descumprimento. O item 6.3.2 também contém regra de uso da chave privada durante a validade do certificado e previsão excepcional; requer-se esclarecer documentalmente o alcance dessa previsão quanto à emissão de novas folhas, e não apenas à aceitação de certificados.

## Pendências documentais

- Parecer CTTI nº 388 (3756469), ato de aprovação, processo administrativo, histórico de versões e vigência.
- Documentação existente de emissão/inserção e vínculo de equipamentos dos 54 certificados (itens 4.3.1, 4.3.2, 5.4 e 5.5).
- LCRs aplicáveis ao período eleitoral e registros de distribuição (4.5.2, 4.9.7); a LCR da raiz recebida em dezembro de 2026 tem janela de 04/10/2024 a 03/11/2024, não cobrindo as datas eleitorais.
- Atas e hashes públicos para autenticação independente das ACs (6.1.4); o reteste matemático da raiz e de seu elo com a AC URNA é conferente, mas a discrepância de SHA-512 com a referência HOLOCRON permanece sem reconciliação.
- Documentação do alcance da excepcionalidade, do item 5.6, da parametrização dos verificadores e auditorias de conformidade (8.1).

## Fonte e rastreabilidade

Cópia recebida: DPC-PC-ACURNA.pdf, 718.152 bytes, SHA-256 `be71fa8dff6b42158c17c155c00ea821bf5a383cb788e44efe7a380a472cd8f1`, SHA-512 `0c13e8b1ab463a3a51d01cbe94623bc57c90e9c06e65ff52b62613e2c4f7fcf31357d1bc210d83b2fb8edd86bbcdfd17400a45721b0b921e63e1e901130ebadb`. Origem indicada: [repositório AC URNA do TSE](https://acurna.tse.jus.br/index.html). A cópia não foi autenticada diretamente no repositório e não contém assinatura PDF identificada. O hash identifica os bytes recebidos, não a proveniência institucional nem a vigência.

Pacote local 18K V1: SHA-256 `1d4359b0d967c2b3d74e090f775e4ce1523f36a8533593eb1cbfc16cfc44ca83`. Esta nota publica resultados agregados; não redistribui a íntegra das DPCs, documentos privados, e-mails ou identificadores de protocolo.

**Status: conformidade documental em apuração.** Nenhum ato conclusivo de aprovação da excepcionalidade foi recuperado nesta busca. A nota complementa a edição histórica R1 e o fechamento de 16/12; não altera os arquivos originais nem o motor congelado. Não constitui homologação integral, nem prova de fraude, adulteração ou invalidade dos votos.
