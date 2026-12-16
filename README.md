# Auditoria Eleições 2026 — V7

**Desenvolvimento Adilmar Chagas** · Edição de consulta R1 · 15/12/2026

Auditoria independente dos arquivos eleitorais dos dois turnos. Esta edição documenta resultados, metodologia, evidências e ressalvas. Não constitui homologação integral.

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

Os identificadores legados não equivalem a certificados DER distintos. Os registros seção-turno não equivalem a urnas físicas distintas ou votos inválidos. O campo notBefore não prova a data efetiva de emissão. O vencimento não comprova fraude, adulteração ou nulidade de votos. A raiz antiga, revogação histórica e autenticação SW/CEPESC permanecem com ressalvas.

## Carta aberta à sociedade brasileira

- [Carta aberta do OIE — versão integral revisada e consulta pública](https://adilmarchagas-lab.github.io/auditoria-eleicoes-2026/carta-aberta/) · 16/12/2026.
- [Texto integral no repositório](carta-aberta/CARTA_ABERTA_OIE_2026.txt).

## Reprodução técnica independente — V1

- [Ambiente público de reprodução](https://adilmarchagas-lab.github.io/auditoria-eleicoes-2026/reproducao-v1/)
- [Manual, código e casos piloto](reproducao-v1/README.md)
- [Abrir notebook Colab](https://colab.research.google.com/github/adilmarchagas-lab/auditoria-eleicoes-2026/blob/main/reproducao-v1/REPRODUCAO_V7.ipynb)

Piloto com dois casos e arquivos originais fornecidos pelo executor; não é reprodução nacional nem homologação integral.

## Acervo e reprodução

- [Arquivos publicados no GitHub](https://github.com/adilmarchagas-lab/auditoria-eleicoes-2026/tree/main/consulta-r1)
- [Espelho público no Google Drive](https://drive.google.com/drive/folders/1k41hETtt4GiILeO0O65Gk4cAMQgbgc2h) — nove arquivos da edição R1.
- [Relatório técnico R1 (316 páginas)](https://drive.google.com/file/d/1cSj7icKC5WZJsHPTzkGd88h1Lqkgsm4V/view)
- [Resumo executivo](https://drive.google.com/file/d/1nZj-Px44HPX0wO4i0sH2vC6PS5-NxBaE/view)
- [Base ZIP](https://drive.google.com/file/d/1WsV5_XvEfXK7DiOrondOVFyzTd1_32Tt/view)

SHA-256 da base ZIP: `f6c47be4772e79ddd9fa4adcc772c20878370e4a0462cfa001ead69705a8198b`.

A edição preserva os arquivos R1 sem alterar seus bytes. Para reproduzir, baixe o ZIP e o verificador da mesma edição, execute `python VERIFICAR_BASE_V7.py V7_CANDIDATOS_DADOS.zip` e compare os hashes externos com referência confiável. O verificador não reexecuta a criptografia eleitoral nacional.

## Escopo da publicação

A versão de consulta não inclui o acervo privado, os oito motores históricos, as duas dependências do TSE nem os binários amostrais. Não foi atribuída licença aberta automaticamente. Correções e contribuições técnicas podem ser apresentadas nas Issues, sem divulgar dados pessoais. O relatório registra a resposta institucional do TSE de 27/11/2026; o andamento posterior do recurso não foi reconferido nesta edição.
