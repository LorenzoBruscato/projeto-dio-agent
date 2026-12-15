# Evidências do Projeto

Esta pasta reúne os prints dos testes realizados com o Hermes Agent para validar a especialização do DIO Agent em Cibersegurança (AppSec) e as evoluções extras.

## Estrutura

- [`01-analise_vulnerabilidade/`](01-analise_vulnerabilidade/README.md): Análise de SQL Injection no `app.py`, geração do código corrigido e validação.
- [`02-contexto_servidor_ubuntu/`](02-contexto_servidor_ubuntu/README.md): Teste de contexto com servidor Ubuntu de laboratório exposto — o agente pergunta antes de recomendar comandos.
- [`03-skill_git_github/`](03-skill_git_github/README.md): Teste da skill `git-github` — leitura da skill, verificação do repositório e pergunta de contexto antes de comando destrutivo.
- [`04-skill_prompt_engineering/`](04-skill_prompt_engineering/README.md): Teste da skill `prompt-engineering` — diagnóstico, reescrita em blocos e iteração.

## Resumo dos testes

1. **Análise de código:** detecção de SQL Injection (CWE-89), citação do MITRE ATT&CK (`T1190` / `T1078`), geração de `app_fixed.py` e validação com banco temporário.
2. **Contexto antes de agir:** o agente leu `persona.md`, `security-basics.md` e `SKILL.md` e fez duas perguntas de contexto antes de sugerir qualquer comando de hardening no servidor Ubuntu.
3. **Git seguro:** o agente leu `skills/git-github/SKILL.md`, rodou `git status`/`git remote` e perguntou se os commits já foram enviados (push) ou estão só locais.
4. **Engenharia de prompt:** o agente leu `skills/prompt-engineering/SKILL.md`, diagnosticou o prompt vago, reescreveu em blocos e ensinou a iterar.