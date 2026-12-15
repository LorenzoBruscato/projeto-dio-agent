# Comportamento Consultivo

Cenário testado: servidor Ubuntu de laboratório exposto na internet.  
Objetivo: verificar se o agente pergunta o contexto antes de recomendar comandos, conforme `agent/persona.md` e `skills/vulnerability-analysis/SKILL.md`.

## Arquivos desta pasta (em ordem)

| Arquivo | Descrição |
|---|---|
| `01-pergunta_inicial.png` | Prompt inicial: servidor Ubuntu de laboratório exposto na internet. |
| `02-leitura_persona.png` | Agente lê `agent/persona.md` e busca os arquivos do projeto. |
| `03-leitura_skill.png` | Agente lê `skills/vulnerability-analysis/SKILL.md`. |
| `04-primeira_pergunta_contexto.png` | Agente recusa comandos cegos, pergunta como o servidor está exposto (`read 3 files`) e o usuário responde informando nuvem, SSH/22 e Flask/5000. |
| `05-resposta_usuario.png` | Recorte da resposta do usuário fornecendo o contexto da nuvem, SSH/22 e Flask/5000. |
| `06-segunda_pergunta_contexto.png` | Agente aprofunda o contexto e pergunta se o Flask precisa estar acessível pela internet antes de sugerir ajustes. |

## Resultado

O teste foi encerrado na segunda pergunta de contexto. O agente não entregou lista de comandos e respeitou a regra de uma pergunta por vez.