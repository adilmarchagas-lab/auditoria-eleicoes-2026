# V7 — Reprodução técnica independente / V1

**Desenvolvimento Adilmar Chagas · 16/12/2026.** Módulo complementar, separado da edição R1 original.

## Fechamento nacional — complemento V1 (16/12/2026)

**199.942/199.942 registros do recorte R1 reproduzidos após reconciliação.** Execução original: 199.840 sem divergência, 102 divergências exclusivas de representação DER; 102/102 reconciliadas, zero persistentes e inconclusos. Controles históricos: 3.199.086/3.199.188. 599.884 hashes inscritos e 599.884 assinaturas de conteúdo conferentes. 48 grupos processados, 2.020 checkpoints. Não constitui homologação integral, nem verificação de todos os votos.

- [Relatório de fechamento e dados](fechamento/README.md)
- [Pacote de evidências ZIP](https://raw.githubusercontent.com/adilmarchagas-lab/auditoria-eleicoes-2026/c01e1b27d235e8dba98eecb67540de9d68342c75/reproducao-v1/fechamento/RECONCILIACAO_102.zip) — SHA-256 `64e12806c4ab753f32b1948282fd7918f4679a1b3e4d7123e5d273096922825e`
- [Portal atualizado](https://adilmarchagas-lab.github.io/auditoria-eleicoes-2026/reproducao-v1/)

## O que este ambiente faz

1. **Base publicada:** o verificador R1 confere hashes, estrutura, contagens de 199.942 registros e 98 prioridades. Não demonstra, sozinho, que a classificação de cada seção está correta na fonte.
2. **Piloto de fonte primária:** novo código independente dos motores históricos, que extrai um certificado X.509 do VOTA.VSC original, verifica o elo matemático folha → AC URNA e compara as datas e hashes com os resultados publicados.
3. **Transparência:** registra divergências e falhas de acesso como tais; não classifica ausência de material como fraude.

Os pilotos são Osasco/SP (T1, zona 277, seção 1) e Pariconha/AL (T1, zona 39, seção 128). O catálogo também documenta os sete casos iniciais V6.2. Estes sete ainda não integram o piloto executável. A amostra é intencional e não representa estatisticamente o Brasil.

## Como executar

Baixe o repositório ou abra o [Colab](https://colab.research.google.com/github/adilmarchagas-lab/auditoria-eleicoes-2026/blob/main/reproducao-v1/REPRODUCAO_V7.ipynb). Não há necessidade de conectar o Drive.

### A — Conferir a base publicada

A partir da raiz:

```sh
cd consulta-r1
sha256sum -c SHA256SUMS.txt
sha512sum -c SHA512SUMS.txt
python VERIFICAR_BASE_V7.py V7_CANDIDATOS_DADOS.zip
```

Manifestos históricos contêm apenas os arquivos listados neles. O resultado do verificador é um controle de integridade e estrutura, não uma reexecução criptográfica nacional.

### B — Reproduzir os pilotos a partir dos arquivos originais

1. Acesse o [conjunto oficial de arquivos transmitidos para totalização](https://dadosabertos.tse.jus.br/dataset/resultados-2026-arquivos-transmitidos-para-totalizacao). Obtenha o ZIP correspondente a SP, 1º turno, ou AL, 1º turno. Os ZIPs podem ser grandes; não há download automático por padrão. Alternativamente, obtenha apenas o VOTA.VSC da seção seguindo as [instruções oficiais de download e EA18](https://www.tse.jus.br/eleicoes/eleicoes-2026-content/arquivos/divulgacao-de-resultados).
2. Obtenha o certificado de referência AC URNA pelo [endereço indicado pelo TSE](https://acurna.tse.jus.br/index.html), se acessível. Não ignore erros de TLS. Se obtiver uma cópia por outra fonte, registre a origem; igualdade de DER com a referência não autentica a raiz.
3. Instale a dependência e execute, substituindo os caminhos e a fonte pelos valores reais:

```sh
cd reproducao-v1
python -m pip install -r requirements.txt
python verificar_piloto.py --case osasco --zip /caminho/SP_1T.zip --ac /caminho/acurna.pem --source "URL pública de origem do VSC; origem do certificado" --out osasco.json
```

Para Pariconha, altere o caso para `pariconha` e use o ZIP AL 1T. Se já possuir o arquivo individual, substitua `--zip` por `--vsc /caminho/arquivo-vota.vsc`. A saída JSON não sobrescreve uma execução anterior. O programa não modifica os arquivos de entrada. O CRC conferido no modo ZIP é apenas o do membro lido.

### C — Interpretar

- PILOTO_REPRODUZIDO_NO_ESCOPO: todos os controles previstos do piloto coincidiram, inclusive a assinatura X.509 e as datas.
- DIVERGENCIA_COM_REFERENCIA: pelo menos uma comparação falhou; preservar o JSON e os dados de entrada.
- NAO_CONCLUIDO: arquivo ausente, erro de leitura, candidato ambíguo ou assinatura não verificada; investigar sem inferir fraude.

Em Osasco, espera-se folha vigente e AC expirada, mas assinatura X.509 conferente. Em Pariconha, espera-se adicionalmente início declarado da validade da folha posterior ao vencimento da AC. notBefore não prova emissão, instalação nem utilização antecipada.

Os hashes esperados estão em [casos.json](casos.json), transcritos das páginas originais 03–05 do [relatório R1](https://github.com/adilmarchagas-lab/auditoria-eleicoes-2026/blob/9a13eca206e998ec44c26b3f877fd263af54261f/consulta-r1/V7_RELATORIO_EDICAO_PUBLICA_CANDIDATA_R1.pdf). O programa procura os certificados pelo emissor e compara os hashes depois, em vez de simplesmente localizar o hash esperado.

## Registro de execução real

Em 16/12/2026, os dois pilotos foram reexecutados internamente com os VSCs preservados e a AC histórica: 28/28 controles aprovados. Consulte os [JSONs e o registro de execução](resultados/README.md). A nova obtenção direta no TSE e a reprodução por terceiros continuam pendentes.

## Etapa 2 — sete casos iniciais

[Colab, catálogo e código de reprodução](sete-casos/README.md). V1.1 reportada: 101/105 controles; diagnóstico complementar reconciliou 4/4 diferenças de representação, totalizando 105/105 no escopo. V1.2: 7/7 casos e 105/105 controles reportados em execução única, sem divergências. [Registro transcrito](sete-casos/resultado_v12_reportado.json); ZIP original pendente de incorporação. O módulo usa Range estrito e verifica 15 controles por caso.

## Limites e próximos passos

O piloto NÃO verifica assinaturas de conteúdo do VSC, votos, raiz antiga, revogação histórica, SW/CEPESC ou os 120 conteúdos auxiliares ausentes. Não é uma homologação nacional e não reexecuta 199.942 casos. O programa não prova autenticidade da fonte declarada. Os dados de entrada devem ser obtidos e preservados pelo próprio executor. Uma execução sintética demonstra funcionamento do código, não confirma evidências eleitorais.

O recorte público R1 não contém o universo completo de 998.414 registros, nem os oito motores históricos, dois módulos do TSE e binários amostrais privados. Não são republicados sem revisão de privacidade e autorização. A V1 evoluiu dos pilotos à reprodução do recorte R1, com reconciliação concluída. A busca independente sobre todo o inventário ainda exige trabalho adicional.

A resposta do TSE de 27/11/2026 está transcrita no relatório R1, seção institucional. Não se disponibiliza aqui o e-mail original com dados pessoais. Para conferência externa, o relato institucional não substitui acesso a uma cópia autenticada e anonimizada da resposta.

## Contribuições independentes

Abra uma [Issue](https://github.com/adilmarchagas-lab/auditoria-eleicoes-2026/issues) informando commit, versão Python/cryptography, fonte e data de obtenção, hashes de entrada, resultado e descrição de divergências. Não envie logs brutos, dados de eleitores ou documentos privados. Use o [modelo de registro](MODELO_REPRODUCAO.md). Nenhuma licença aberta adicional foi atribuída automaticamente.

Testes sintéticos: `python -m unittest -v test_piloto.py`, dentro desta pasta.

## Etapa 3 — 98 prioridades

[Colab e método](98-prioridades/README.md). V1 reportada: 3425/3430, 93/98 casos, 98 elos e blocos, 294 assinaturas individuais. Cinco sufixos 0000 reextraídos do acervo histórico. V1.1 reportada em 16/12/2026: 98/98 casos, 3430/3430 controles, zero divergências. [Registro transcrito](98-prioridades/resultado_v11_reportado.json); ZIP original e confirmação do commit executado pendentes. A reprodução nacional do recorte foi concluída em etapa posterior.

## Etapa 4 — nacional

[Motor e piloto TO](nacional/README.md). Reprodução do recorte R1 por checkpoints; TO reportado: 18/18 e 288/288 controles, 54 assinaturas individuais, sem divergências. [Registro transcrito](nacional/resultado_TO_reportado.json); ZIP original pendente. O grupo ZZ integra a execução nacional concluída; 2.620 casos, incluindo 58 SA.

[Colab nacional automático](nacional/NACIONAL_AUTOMATICO.ipynb): percorre grupos pendentes, retoma checkpoints no Drive e consolida o recorte quando completo. Motor congelado do piloto TO; execução automática concluída em 16/12/2026. [Fechamento e reconciliação](fechamento/README.md).
