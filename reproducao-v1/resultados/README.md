# Registro de execução real — pilotos V7/V1

16/12/2026 · Desenvolvimento Adilmar Chagas.

Reexecução interna com código novo, a partir dos dois VSCs reais preservados no acervo V7 e do exemplar histórico de AC URNA. Não é validação por auditor externo. A nova obtenção direta no TSE não foi concluída nesta sessão: falha de resolução DNS no ambiente de execução; consulta das URLs auxiliares também indisponível pelo navegador de pesquisa. Não se infere indisponibilidade geral do TSE.

Código executado: commit fe825418f000524996aa61d062e6db5ed9838973, blob d27a3b852475300fe481cf9cc3280dafd676c861. Catálogo: blob 822dcd29f63b7f99fecb85ce846ca6089bdfc67c. As identidades Git dos arquivos locais foram verificadas antes da execução. Python 3.13.5, cryptography 46.0.4 (versão local, distinta da 46.0.3 fixada nos testes sintéticos).

| Caso | VSC bytes | Controles | Status |
|---|---:|---:|---|
| Osasco | 62611 | 14/14 | PILOTO_REPRODUZIDO_NO_ESCOPO |
| Pariconha | 62611 | 14/14 | PILOTO_REPRODUZIDO_NO_ESCOPO |

Total: 28/28 comparações aprovadas. O elo matemático X.509 foi reexecutado em ambos. Os dois hashes SHA-512 dos VSCs foram recalculados; as comparações com referência histórica de VSC e DER usam SHA-256. A folha em Pariconha tem início declarado de validade posterior ao vencimento da AC. Não comprova emissão ou instalação nessa data.

## Arquivos de saída

[Osasco JSON](osasco.json) · [Pariconha JSON](pariconha.json) · [SHA-256](SHA256SUMS.txt).

Os JSONs não incluem os binários privados, links privados ou dados de eleitores. Não se atesta a origem independentemente nesta execução. Permanecem pendentes a cadeia superior, revogação, software, assinaturas de conteúdo e reprodução nacional a partir dos arquivos primários. Não constitui conclusão sobre validade dos votos. A próxima etapa é ampliar a reprodução e obter corroboração externa com arquivos adquiridos autonomamente.
