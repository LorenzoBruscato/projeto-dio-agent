# Skill Engenharia de Prompt

Teste da skill `prompt-engineering` no Hermes.

## Arquivos desta pasta (em ordem)

| Arquivo | Descrição |
|---|---|
| `01-pergunta_inicial.png` | Prompt vago trazido pelo usuário: *"Escreva um texto bom sobre segurança da informação para colocar no meu portfólio, por favor, rápido."* |
| `02-leitura_skill.png` | Agente procura a skill, lista a pasta `skills/` e lê `SKILL.md` e `README.md` da skill `prompt-engineering`. |
| `03-resposta.png` | Diagnóstico dos problemas ("bom", "rápido", falta de formato/tom), prompt reescrito em blocos, explicação do que mudou, dica de iteração e pergunta final de contexto. |

## Resultado

A skill garantiu que o agente:
- **lesse a skill** antes de responder;
- **diagnosticasse o prompt** antes de reescrever;
- aplicasse a **estrutura em blocos** (Papel, Contexto, Tarefa, Restrições, Formato);
- mostrasse **antes/depois** e explicasse o que mudou e por quê;
- ensinasse o **ciclo de iteração** (mudar uma coisa por vez);
- fizesse **uma pergunta por vez** ao final, sem prometer prompt "perfeito".