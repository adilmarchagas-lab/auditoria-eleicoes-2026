# Certificação digital e controle de integridade

## Certificação: o que foi observado
*V7 18K–18L.5 | [S1, S2]*

| Recorte | Resultado | Interpretação |
| --- | --- | --- |
| Inventário seção-turno | 998.414 | Inclui VOTA e 60 SA em estrato separado |
| AC URNA de referência | 199.942 (20,03%) | 99.985 no 1T e 99.957 no 2T; não são equipamentos físicos distintos |
| DER prioritários | 54 / 98 ocorrências | Sem sobreposição nominal entre validade do DER e fim nominal da AC |
| Reprodução do recorte R1 | 199.942/199.942 | 102 diferenças de representação DER reconciliadas; 0 persistentes |
| Conteúdo reconferido | 534 | Escopo prioritário da 18L.5 |

### A contraprova temporal

Na nota R2, o término nominal da AC de referência precede o notBefore dos 54 DER (45 ocorrências no 1T e 53 no 2T). O teste genérico OpenSSL com controle temporal rejeitou as 98 ocorrências; sem controle temporal, as 98 passaram. A função do exemplo documental aceitou as 98, mas não valida o caminho temporal ou a revogação. Isso não reproduz automaticamente o verificador de produção.

> **A política DPC-PC recebida prevê excepcionalidade de reconhecimento após vencimento nominal para modelos legados. A existência da previsão não demonstra aplicação efetiva, e vencimento isolado não demonstra invalidade de votos.**

Fonte: [S1] nota 18L.5, pp. 1–3; [S2] fechamento R2; histórico R1 público.

## Questões pendentes: certificação
*O que precisa ser obtido do TSE | [S1, S2]*

| Questão técnica | Documento ou teste solicitado |
| --- | --- |
| Âncora independente | Cadeia oficial histórica, hashes e origem autenticada; esclarecer diferença do exemplar antigo e referência Holocron. |
| Revogação e vigência | Registros históricos de revogação e política aplicável às datas dos dois turnos; versão vigente e ato de aprovação. |
| Excepcionalidade | Explicar alcance por modelo, inclusive quanto a novas emissões; apresentar critérios e evidência da decisão em produção. |
| Verificação SW/CEPESC | Especificação e evidência de validação das cadeias e assinaturas relevantes; versões e parâmetros. |
| Emissão e instalação | Trilhas autenticadas da emissão, preparação/carga e associação dos DER prioritários; distinguir notBefore de data de emissão. |
| Cobertura restante | 120 auxiliares não recuperados e 784 D2 fora da releitura; disponibilizar fontes ou informar motivo. |

### Critério de fechamento

Conciliar as fontes com os testes, repetir os retestes sob a política autenticada e registrar casos inconclusivos; não extrapolar os 98 a todos os registros nacionais. A presente edição não executa nova verificação criptográfica.

> **Estado: concluído no recorte, com ressalvas de proveniência, semântica e documentação. Homologação integral: não.**
