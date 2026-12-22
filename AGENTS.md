# AGENTS.md — Auditoria Eleições 2026 / ACUrna V7

**Desenvolvimento Adilmar Chagas • OIE (Observatório Independente Eleitoral)**  
Instruções para Codex e colaboradores técnicos. Escopo: todo o repositório.  
Revisão inicial: 22/12/2026.

## 1. Objetivo e modo de trabalho

Desenvolver ferramentas reprodutíveis para auditoria independente dos arquivos eleitorais públicos do TSE, abrangendo os dois turnos, todas as UFs e exterior. Trabalhar com neutralidade técnica: procurar explicações e contraprovas, registrar resultados favoráveis, desfavoráveis e inconclusivos com os mesmos critérios. Não presumir fraude, regularidade absoluta ou causa de uma falha a partir de suspeita, coincidência temporal ou mensagem isolada.

A V7 é a referência histórica. Manter as frentes ACUrna, MR, relógio, BU/RDV/BWEB e demais módulos separadas; cruzamentos exigem uma etapa nova, com chaves e regras explícitas. O contexto autorizado do trabalho é este repositório e os insumos fornecidos pelo responsável; não presumir acesso às conversas do ChatGPT ou ao Drive privado.

## 2. Mapa inicial de navegação

Antes de alterar código, ler os READMEs aplicáveis e a proveniência da edição, conferir o commit de base e identificar o motor/verificador correto.

| Caminho | Função |
| --- | --- |
| `README.md` | Índice e estados públicos das frentes. |
| `consulta-r1/` | Edição original da V7, seus relatórios, base e manifestos; preservar bytes. |
| `reproducao-v1/` | Reprodução ACUrna, pilotos, recorte nacional, testes e notebooks. |
| `reproducao-v1/fechamento/` | Evidências da reconciliação nacional dos 102 casos. |
| `reproducao-v1/conformidade-18k/` | Complemento documental DPC-PC e ressalvas de conformidade. |
| `reproducao-mr-v1/` | Relatório integrado MR 18N.7 R2, referência R3, tabelas, verificadores e notebooks históricos. |
| `reproducao-mr-v1/identificadores-r1/` | Relatório I (censo de identificadores, rastreabilidade, cronologia, classificação 18N.16–18N.18). |
| `reproducao-mr-v1/mensagens-r1/` | Relatório técnico 18N.15 R1 revisada, mensagens A/B, sessões e releituras. |
| `mr/` | Portal público MR no GitHub Pages; separar atualizações de cada relatório. |
| `carta-aberta/` | Publicação editorial preservada. |

## 3. Marcos públicos de referência (22/12/2026)

Estes números são pontos de partida para regressão, não valores a hardcodear para fazer um teste passar. Consultar as tabelas, manifestos e definições de cada edição.

- Inventário: 998.414 seções-turno. Universo elegível de logs: 998.354 (499.176 no 1T, 499.178 no 2T); 60 SA fora da releitura. 56 lotes (27 UFs e exterior por turno).
- ACUrna: 199.942 registros do recorte R1 reproduzidos após reconciliação seletiva de 102 diferenças de representação DER; preservar o resultado histórico original e a reconciliação. Vencimento nominal, validade temporal, confiança da cadeia, revogação, política de uso excepcional e assinatura matemática são controles distintos. Consultar a etapa 18K antes de interpretar o vencimento.
- MR 18N.7 R2: 1 A único no dia 1T; no dia 2T, 531.987 linhas brutas A, 531.983 eventos únicos A e 497.702 seções com A; 212 seções com B. Recortes amplos não equivalem a ocorrência estrita dentro de votação. As oito diferenças residuais de LOG não são votos perdidos.
- 18N.15: 998.354 logs, 56 lotes; 168 controles agregados conferem com R3. No principal entre turnos e no dia 2T, 1.622.680 A, 1.622.622 ligados à solicitação VOTA2 pela janela original, 56 a VOTA1 e 2 sem vínculo automático (releitura explica o limite da regra). 16 sessões com início VOTA sem A após reconhecimento. A publicação R1 revisada relata 47 ocorrências B relidas; não extrapolar o recorte amostral.
- Relatório I: 286 identificadores textuais comuns às duas janelas; 285 com geração comum; 981 logs relidos, 1.113 ocorrências, 19 seriais com início ADH nos dois períodos; dois casos ADH nos dias de votação de ambos. Não há início VOTA nos dois períodos associado ao mesmo serial no recorte. Identificador textual não prova identidade física. O cruzamento com A/B é uma frente distinta, não fechada pelo Relatório I.

## 4. Regras de integridade e interpretação

- Nunca editar retrospectivamente execução congelada, dados primários, manifesto, hash esperado, relatório já publicado ou resultado histórico para fazê-lo conferir. Criar nova revisão, motor ou módulo, com motivo, data, e referência de commit e hash anteriores.
- Verificar SHA-256/SHA-512 conforme a âncora vigente e CRC de ZIP/membro de acordo com o escopo. Registrar URL oficial, instante de aquisição, tamanho, origem, identificador da seção, versão do motor, hashes de entrada e saída e cobertura. Não desativar TLS ou aceitar hash divergente silenciosamente. Recaptura/republicação oficial exige identificação separada, confronto e ressalva; preservar ambas as referências quando autorizado.
- Distinguir arquivo ausente, fonte indisponível, leitura incompleta, erro de parsing, incompatibilidade, divergência real e conferência aprovada. Ausência de observação não equivale à ausência de ocorrência. Nunca preencher dados faltantes com zero arbitrário.
- Preservar chaves como texto, incluindo zeros à esquerda (UF/turno, município, zona, seção, identificador de urna, serial MR). Não confundir seção-turno, urna física, linha, evento deduplicado, sessão, mídia e voto. Declarar denominadores, elegibilidade e exclusões; manter deduplicação determinística e regra de empate documentada.
- Em MR: A e B são literais distintos; código numérico exige linha que o registre, não inferência só pelo literal. Distinguir LOGD principal da urna BWEB e fragmentos históricos; preservar turno-fonte e período da linha. Usar ordem física e timestamp literal, identificar recuos/religações/substituições; não presumir fuso, relógio corrigido ou horário real. Diferenciar aplicativo declarado, solicitado e efetivamente iniciado. Respeitar critérios GAP/INIT e janelas 5 linhas/5 s e início 120 s quando a tarefa reproduzir 18N.15; nova regra exige nova versão e contraste.
- Para coincidência de seriais, separar geração, aplicativo, equipamento, seção, finalidade e período. Reutilização física e eventual desconformidade exigem documentação adicional. Para BU/RDV/BWEB, indicar exatamente quais cargos, registros e controles foram comparados; não afirmar conferência de todos os votos se apenas hashes, agregados ou subconjuntos foram verificados.
- Comparar com documentação oficial aplicável e vigente, incluindo contexto e exceções. Distinguir fato registrado, hipótese, interpretação, limitação e pergunta ao TSE. Não atribuir causa a interferência, equipamento, certificado ou ação humana sem evidência específica.

## 5. Colab, Drive e desempenho

- Não exigir credenciais para a recontagem pública. Insumos de grande volume ficam fora do Git; parametrizar caminhos e IDs conforme a instalação do executor. Não usar dados/contas do responsável sem autorização, nem compartilhar ou alterar permissões do Drive.
- Para execução longa, manter checkpoints atômicos, com identificador de execução, lote, motor e hash de referência. Verificar checkpoint antes de reutilizar. Permitir retomada idempotente, log de progresso (lotes e seções processadas, totais, percentuais, MiB/s, seções/s e ETA estimada) e fechamento somente com cobertura comprovada.
- Separar download, transferência, validação, leitura, reconciliação e fechamento ao medir gargalos. Aproveitar acervo verificado do Drive e cache local antes de baixar novamente. Persistir ZIPs completos após verificação quando houver espaço e autorização. Testar mudanças de concorrência em lote pequeno; respeitar limites do servidor, Range/Content-Range, tamanho, retries e backoff; diminuir ou pausar diante de respostas 429/503. Não sacrificar integridade por desempenho.
- Não executar download nacional ou alterar cloud/Drive automaticamente ao fazer testes locais. Tratar caminhos de Colab como configuração. Usar exemplos pequenos/sintéticos e indicar claramente o que não foi testado.

## 6. Testes e controles antes de entregar

Na raiz, executar os comandos abaixo **quando o módulo e seus arquivos publicados estiverem presentes**, em diretórios isolados ou subshells. Consultar os READMEs para a instalação das dependências e argumentos exatos. Não rodar operações pesadas sem solicitação.

```sh
(cd consulta-r1 && sha256sum -c SHA256SUMS.txt && sha512sum -c SHA512SUMS.txt && python3 VERIFICAR_BASE_V7.py V7_CANDIDATOS_DADOS.zip)
(cd reproducao-v1 && python3 -m unittest -v test_piloto.py)
(cd reproducao-mr-v1 && python3 VERIFICAR_MR.py)
(cd reproducao-mr-v1/mensagens-r1 && python3 verificar.py)
```

Relatório I: extrair o ZIP de evidências em pasta temporária, executar o `verificar.py` da própria edição. Conferir SHA-256 do ZIP antes, conforme seu README. Fechamento ACUrna: seguir `reproducao-v1/fechamento/README.md`.

Novas rotinas: testes positivos e negativos, amostra pequena, casos faltantes/ambíguos, alteração de hash, checkpoint incompatível e retomada, além do confronto de resultados com referência legítima. Testes de recontagem não equivalem a nova leitura primária; declarar os comandos que rodaram, saída, falhas ou impedimentos.

## 7. Fluxo Git e publicação

- Inspecionar `git status`, commit de base, README e regras locais. Desenvolver mudanças em branch própria (por exemplo `codex/18nXX-descricao`) e revisar diff. Não alterar `main`, publicar releases, atualizar GitHub Pages, mandar e-mails ou abrir solicitações em nome da OIE sem autorização específica.
- Preservar API, esquema CSV/JSON e compatibilidade histórica, inclusive códigos de erro e estados. Introduzir nova revisão quando houver mudança de semântica. Documentação técnica em português claro.
- Entregar código, testes, instruções de reprodução, manifesto quando pertinente, notas de versão, resultados reais e ressalvas. Identificar o commit e o estado do trabalho em PR para revisão humana. Não declarar conclusão nacional ou publicação sem evidências.
- Repositório público: não incluir credenciais, tokens, chaves privadas, IDs privados do Drive, e-mails pessoais, dados de eleitores, cronologias individuais de voto, logs brutos integrais ou documentos privados. Sanitizar evidências, saídas de notebook e paths antes do commit; preservar links públicos, hashes e registros técnicos mínimos. Respeitar direitos de terceiros e não atribuir licença automaticamente.
- Atribuir créditos conforme as edições existentes: Desenvolvimento Adilmar Chagas • OIE • ACUrna/V7.

## 8. Como devolver o trabalho ao ChatGPT/OIE

Criar um resumo de handoff no PR ou na documentação da etapa: objetivo, commit-base, branch, arquivos modificados, dados e âncoras, comandos/testes realizados, métrica anterior e nova (mesmo escopo), resultados/limites, pendências e próximo passo. Compartilhar esse resumo no chat do projeto para continuidade. O repositório é a fonte comum; não presumir sincronização de históricos entre Codex e ChatGPT.
