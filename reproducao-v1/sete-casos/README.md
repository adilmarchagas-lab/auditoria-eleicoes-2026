# Reprodução dos sete casos iniciais — V1

Desenvolvimento Adilmar Chagas. Etapa posterior aos dois pilotos. O catálogo reconcilia os registros históricos V5.8, V6.1/V6.2 e controles de origem V3, sem publicar arquivos privados. Cada caso tem nome oficial do VSC, chave seção-turno, hashes SHA-256/SHA-512, certificado DER, serial, datas, URL, tamanho e ETag histórico do ZIP oficial. **Esses são resultados de referência, não nova execução.**

[Colab dos sete casos](https://colab.research.google.com/github/adilmarchagas-lab/auditoria-eleicoes-2026/blob/main/reproducao-v1/sete-casos/SETE_CASOS.ipynb).

O modo remoto lê somente partes necessárias dos ZIPs do TSE, aceita apenas HTTP 206, Content-Range exato e ETag histórico; se a fonte mudar, o caso fica não concluído. A alternativa local lê VSCs com o nome oficial ou ZIPs estaduais com o nome oficial da URL, sem alterar arquivos. A comparação de hashes identifica correspondência com a referência histórica; CRC do membro não equivale a CRC ou SHA integral do ZIP.

Por padrão, a AC URNA é obtida de espelho secundário com SHA-256 DER fixado; registre origem e forneça seu próprio exemplar via --ac se desejar. Não é uma autenticação da raiz. O script extrai a folha por emissor, verifica a assinatura X.509 e compara 15 controles por caso (105 previstos). Não verifica assinaturas de conteúdo, cadeia superior, revogação, software ou votos. Não é uma validação externa nem nacional.

```sh
pip install -r reproducao-v1/requirements.txt requests==2.32.5
python reproducao-v1/sete-casos/reproduzir_sete.py --out resultado_novo
# alternativa local:
python reproducao-v1/sete-casos/reproduzir_sete.py --local /caminho/arquivos --ac /caminho/acurna.pem --origem-ac "origem real" --sem-remoto --out resultado_local
```

O resultado é um JSON por caso, RESUMO.json e SHA256SUMS.txt. Falhas e divergências são preservadas. O Colab registra o commit e empacota os resultados. Nesta preparação, as sete tentativas de conexão ao CDN falharam por DNS no ambiente local. Isso não demonstra indisponibilidade geral do TSE. A nova execução real dos sete casos está pendente.
