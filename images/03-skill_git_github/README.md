# Skill Git e GitHub

Teste da skill `git-github` no Hermes.

## Arquivos desta pasta (em ordem)

| Arquivo | Descrição |
|---|---|
| `01-pergunta_inicial.png` | Prompt pedindo como “voltar tudo” após commits errados na branch. |
| `02-leitura_skill.png` | Agente lê `skills/git-github/SKILL.md` e verifica o repositório com `git status`/`git remote`. |
| `03-resposta.png` | Agente explica que o caminho depende do contexto e pergunta se os commits já foram enviados (push) ou estão só locais. Rodapé confirma `read 1 file · ran 2 commands`. |

## Resultado

A skill garantiu que o agente:
- **lesse a skill** antes de recomendar qualquer comando;
- **verificasse o estado real do repositório** (`git status` e `git remote`);
- **perguntasse o contexto** (local vs. já publicado no GitHub) antes de agir;
- **evitasse comandos destrutivos** como `reset --hard` e `push --force` sem explicação de risco.