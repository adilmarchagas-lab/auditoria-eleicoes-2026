# Reprodução dos sete casos iniciais — V1

Desenvolvimento Adilmar Chagas. Etapa posterior aos dois pilotos. O catálogo reconcilia os registros históricos V5.8, V6.1/V6.2 e controles de origem V3, sem publicar arquivos privados. Cada caso tem nome oficial do VSC, chave seção-turno, hashes SHA-256/SHA-512, certificado DER, serial, datas, URL, tamanho e ETag histórico do ZIP oficial. **Esses são resultados de referência, não nova execução.**

[Colab dos sete casos](https://colab.research.google.com/github/adilmarchagas-lab/auditoria-eleicoes-2026/blob/main/reproducao-v1/sete-casos/SETE_CASOS.ipynb).

O modo remoto lê somente partes necessárias dos ZIPs do TSE, aceita apenas HTTP 206, Content-Range exato e ETag histórico; se a fonte mudar, o caso fica não concluído. A alternativa local lê VSCs com o nome oficial ou ZIPs estaduais com o nome oficial da URL, sem alterar arquivos. A comparação de hashes identifica correspondência com a referência histórica; CRC do membro não equivale a CRC ou SHA integral do ZIP.

Por padrão, a AC URNA é carregada da cópia pública preservada em referencias/acurna.pem, com SHA-256 DER fixado; a cópia coincide byte a byte com a referência histórica. Fonte secundária: DataUrnas-BR, arquivo data/certificados/ac/acurna.pem, blob Git b302a4c3fd9a03ff4712724b11d2371984e51ac3. Registre origem e forneça seu próprio exemplar via --ac se desejar. Não é uma autenticação da raiz. O script extrai a folha por emissor, verifica a assinatura X.509 e compara 15 controles por caso (105 previstos). Não verifica assinaturas de conteúdo, cadeia superior, revogação, software ou votos. Não é uma validação externa nem nacional.

```sh
pip install -r reproducao-v1/requirements.txt requests==2.32.5
python reproducao-v1/sete-casos/reproduzir_sete.py --out resultado_novo
# alternativa local:
python reproducao-v1/sete-casos/reproduzir_sete.py --local /caminho/arquivos --ac /caminho/acurna.pem --origem-ac "origem real" --sem-remoto --out resultado_local
```

O resultado é um JSON por caso, RESUMO.json e SHA256SUMS.txt. Falhas e divergências são preservadas. O Colab registra o commit e empacota os resultados. Nesta preparação, as sete tentativas de conexão ao CDN falharam por DNS no ambiente local. Isso não demonstra indisponibilidade geral do TSE. A nova execução real dos sete casos está pendente.

## Correção V1.1

A primeira execução Colab (16/12/2026) retornou 0/7, AC vazia e 7 casos não concluídos. A causa específica não consta no resumo recebido. A V1.1 remove a dependência do download remoto da AC, preserva a pinagem e exibe erros individuais. Nenhuma verificação eleitoral foi aprovada por aquela execução.

## Reconciliação DER — V1.2 (16/12/2026)

A execução V1.1 reportada pelo executor obteve 3/7 e 101/105, sem erros de acesso. Quatro diferenças de SHA-256 foram investigadas em nova leitura dos mesmos VSCs. Em Ibotirama, São José de Ribamar, Sarandi e Franca, o campo HW certificadoDigital continha 946 bytes, dos quais 945 pertencem ao objeto DER e um byte final 00. Os hashes de ambos os intervalos foram reproduzidos. Não se atribui uma finalidade ao byte adicional. Os sete VSCs e elos X.509 conferiram segundo as saídas recebidas. Resultado reconciliado: 7/7 e 105/105 considerando o diagnóstico complementar, não uma execução V1.2 ainda. O JSON [reconciliacao_der.json](reconciliacao_der.json) é a transcrição estruturada das referências e do diagnóstico recebido, não os arquivos originais de saída do Colab.

A V1.2 mantém casos.json intacto e compara separadamente os dois hashes, o sufixo exato e os comprimentos observados, como subcontroles do controle composto de representação. Nenhum byte divergente é aceito por normalização genérica. A execução integral V1.2 e a incorporação dos ZIPs originais de resultado permanecem pendentes. A validação da cadeia superior, revogação, software, conteúdo dos VSCs e votos não integra este escopo.

## Fechamento da execução V1.2

Em 16/12/2026, às 05:11:06 UTC, o executor reportou 7/7 casos reproduzidos, 105/105 controles e zero divergências ou casos não concluídos em uma única execução do commit fccd8cffeec10c16db6982e90b296ef0ee071b43. O [registro transcrito](resultado_v12_reportado.json) inclui a representação dos sete certificados. O ZIP original ainda não foi recebido para conferência de integridade e incorporação. A AC é uma referência pública preservada, não autenticada até a raiz. Este fechamento se restringe aos controles da etapa 2; não equivale a homologação integral ou validação dos votos.
