# Análise de Vulnerabilidade e Correção

Teste focado em AppSec: o agente recebe o pedido para analisar `agent/app.py`, identificar vulnerabilidade crítica, explicar exploração, citar MITRE ATT&CK e reescrever o código de forma segura.

## Arquivos desta pasta (em ordem)

| Arquivo | Descrição |
|---|---|
| `01-pergunta_inicial.png` | Prompt inicial pedindo a análise como Especialista em AppSec. |
| `02-leitura_dos_arquivos.png` | Agente localiza `agent/app.py` e lê o código + `SKILL.md`. |
| `03-codigo_vulneravel_app.png` | Código vulnerável original (`app.py`) com SQL Injection por concatenação. |
| `04-geracao_codigo_seguro.png` | Agente criando `agent/app_fixed.py` com consulta parametrizada e hash de senha. |
| `05-resposta_parte_1.png` | Análise estruturada (Resumo, Impacto, Probabilidade, Severidade, Correção) e citação do MITRE ATT&CK. |
| `06-resposta_parte_2.png` | Continuação com o antes/depois da query e resultado do teste de mitigação (`assertions passaram`). |
| `07-codigo_corrigido_app.png` | Código corrigido completo gerado pelo agente. |

## Resultado validado

- **Vulnerabilidade**: SQL Injection (CWE-89) em `fazer_login`.
- **MITRE ATT&CK**: `T1190` (Exploit Public-Facing Application) e `T1078` (Valid Accounts).
- **Correção**: consulta parametrizada (`?`), hash PBKDF2-HMAC-SHA256, comparação em tempo constante e mensagem genérica.
- **Teste local**: no código original os payloads retornavam `Permitido`; no corrigido, `Negado`.