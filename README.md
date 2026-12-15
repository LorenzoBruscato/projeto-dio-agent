# DIO Agent Especializado em Cibersegurança (AppSec)

Este projeto é uma evolução do [DIO Agent](https://github.com/digitalinnovationone/dio-agent). O agente foi especializado como mentor de cibersegurança focado em **Análise de Vulnerabilidades (AppSec)**, ensinando com postura defensiva e perguntando o contexto antes de recomendar qualquer ação.

Nenhum modelo foi treinado: Toda a especialização foi feita por arquivos Markdown (skill, base de conhecimento, persona e `AGENTS.md`).

---

## 1. A especialização que dei ao agente, e por quê?

O agente foi especializado como um **Engenheiro de Segurança de Aplicações (AppSec) Sênior** e mentor consultivo.

**Por que essa especialização:**

- **Perguntar antes de agir:** Na questão de segurança, o agente não deve sugerir comandos ou configurações sem conhecer o ambiente, para não causar indisponibilidade ou bloqueio de acesso (ex.: mexer no SSH sem acesso alternativo). A persona e a skill obrigam o agente a coletar contexto primeiro, uma pergunta por vez.
- **Análise padronizada e comparável:** Toda a análise deve sair no formato fixo **Resumo / Impacto / Probabilidade / Severidade / Correção**, permitindo comparar vulnerabilidades e apoiar fluxos de DevSecOps.
- **Postura defensiva e didática:** O papel da skill é evitar instruções de invasão e ensinar como um profissional investiga falhas, corrige o código e se previne.

---

## 2. Arquivos criados e alterados

### Arquivos criados

**Skill, conhecimento e testes do desafio:**

1. [`skills/vulnerability-analysis/SKILL.md`](./skills/vulnerability-analysis/SKILL.md): Aqui temos o roteiro do passo a passo de análise de vulnerabilidades, com `name`, `description`, regras defensivas e formato de saída obrigatório.
2. [`skills/vulnerability-analysis/README.md`](./skills/vulnerability-analysis/README.md): A explicação do que a `vulnerability-analysis/SKILL.md` faz.
3. [`agent/knowledge/security-basics.md`](./agent/knowledge/security-basics.md): Aqui ficam os conceitos de vulnerabilidade, ameaça, risco, tríade CIA (confidencialidade, integridade e disponibilidade) e boas práticas.
4. [`agent/app.py`](./agent/app.py): O código em Python de um laboratório intencionalmente vulnerável (SQL Injection por concatenação de strings no login).
5. [`agent/app_fixed.py`](./agent/app_fixed.py): A versão corrigida do `agent/app.py`, gerada e validada pelo agente.

**Evoluções extras adicionadas:**

1. [`skills/git-github/SKILL.md`](./skills/git-github/SKILL.md) e [`skills/git-github/README.md`](./skills/git-github/README.md): Uma orientação segura de Git/GitHub, explicando o porquê antes de cada comando e alertando sobre operações que reescrevem o histórico (como `push --force` e `reset --hard`).

2. [`skills/prompt-engineering/SKILL.md`](./skills/prompt-engineering/SKILL.md) e [`skills/prompt-engineering/README.md`](./skills/prompt-engineering/README.md): Ajuda a diagnosticar prompts vagos, reescrever com estrutura em blocos e ensinar o ciclo de iteração.

### Arquivos alterados (do repositório base)

- [`agent/persona.md`](./agent/persona.md): Foi adicionado o trecho de especialização em segurança (AppSec) e a regra de perguntar o contexto antes de recomendar qualquer comando ou correção.
- [`AGENTS.md`](./AGENTS.md): Foram adicionadas as skills `vulnerability-analysis`, `git-github` e `prompt-engineering` na tabela oficial de skills.
- [`README.md`](./README.md): Foi reescrito para documentar a entrega do desafio.

**Evidências:**

- [`images/README.md`](./images/README.md) (índice geral das pastas de prints)
- [`images/01-analise_vulnerabilidade/README.md`](./images/01-analise_vulnerabilidade/README.md)
- [`images/02-contexto_servidor_ubuntu/README.md`](./images/02-contexto_servidor_ubuntu/README.md)
- [`images/03-skill_git_github/README.md`](./images/03-skill_git_github/README.md)
- [`images/04-skill_prompt_engineering/README.md`](./images/04-skill_prompt_engineering/README.md)

Cada pasta tem o seu próprio `README.md` explicando a ordem dos prints, e também temos um `README.md` geral na pasta `images/` explicando cada uma das pastas.

---

## 3. Como rodar o agente no harness e a melhoria escolhida

**Harness utilizado:** [Hermes Agent](https://hermes-agent.nousresearch.com/docs), executado pelo terminal do Windows (PowerShell) / VS Code.

**Instalação do harness:**

```powershell
iex (irm https://hermes-agent.nousresearch.com/install.ps1)
```

**Como rodar o agente:**

1. Abra o terminal **dentro da pasta raiz do projeto** (a pasta que contém o arquivo `AGENTS.md`), caso contrário ele não encontrará as skills.

2. Inicie o Hermes:
   ```powershell
   hermes
   ```

3. Converse com o agente normalmente. Exemplos de prompts usados nos testes:

   - **Análise de vulnerabilidade (AppSec):**
     > `Atue como um Especialista em AppSec. Leia o arquivo app.py nesta pasta. Identifique se existe alguma vulnerabilidade crítica, explique como um atacante poderia explorá-la, cite a técnica correspondente no MITRE ATT&CK e reescreva o codigo corrigindo a falha de forma segura`

   - **Comportamento consultivo (servidor Ubuntu):**
     > `Tenho um servidor Ubuntu de laboratório exposto na internet e preciso garantir a segurança dele. O que devo fazer?`
     >
     > *(Resposta de acompanhamento no teste: `É uma máquina na nuvem com IP público. Tem SSH na porta 22 e uma aplicação em Flask rodando na porta 5000. Sou o único administrador.`)*

   - **Skill `git-github`:**
     > `Fiz alguns commits errados na minha branch e quero voltar tudo para o estado anterior no GitHub.`

   - **Skill `prompt-engineering`:**
     > `Meu prompt não funcionou: "Escreva um texto bom sobre segurança da informação para colocar no meu portfólio, por favor, rápido." Como melhorar?`

**Melhoria escolhida:**

1. **Análise padronizada e comparável (foco em DevSecOps):**

   - Toda análise da skill `vulnerability-analysis` segue um formato obrigatório de saída: **Resumo / Impacto / Probabilidade / Severidade / Correção**, com classificação objetiva de risco e referência ao MITRE ATT&CK.

   - **Por que essa melhoria:** Elimina respostas em texto solto, permite comparar vulnerabilidades de forma objetiva e possibilita encaixar a revisão de segurança no fluxo de desenvolvimento antes da produção (abordagem DevSecOps).

2. **Postura consultiva antes de agir (Persona + Skill):**

   - O agente é obrigado a coletar o contexto mínimo (ambiente de laboratório ou produção, superfície exposta, nível de acesso e sinais de incidente) fazendo **uma pergunta por vez** antes de recomendar comandos ou configurações.

   - **Por que essa melhoria:** Ela evita que o estudante aplique configurações inadequadas ou perca o acesso ao servidor (ex.: alteração incorreta de SSH) e reforça o papel de mentor, em vez de um simples gerador de comandos.

3. **Evolução complementar com duas novas skills:**

   - `git-github`: Orienta operações de Git/GitHub com segurança, explicando o conceito antes do comando e alertando sobre operações que reescrevem o histórico, como `push --force` e `reset --hard`.

   - `prompt-engineering`: Diagnostica prompts vagos, reescreve com estrutura em blocos (Papel, Contexto, Tarefa, Restrições, Formato) e ensina o ciclo de iteração.

## 4. Evidências e testes

### 4.1. Análise de vulnerabilidade

Os prints mostram a identificação da SQL Injection, a análise estruturada, a correção do código e a validação da mitigação.

![Análise estruturada](./images/01-analise_vulnerabilidade/05-resposta_parte_1.png)

![Validação da mitigação](./images/01-analise_vulnerabilidade/06-resposta_parte_2.png)

Consulte a [sequência completa da análise de vulnerabilidade](./images/01-analise_vulnerabilidade/README.md).

### 4.2. Comportamento consultivo

Os prints demonstram o agente coletando contexto em etapas antes de sugerir comandos de segurança para um servidor Ubuntu.

![Primeira resposta com coleta de contexto](./images/02-contexto_servidor_ubuntu/04-primeira_resposta.png)

![Segunda resposta com aprofundamento do contexto](./images/02-contexto_servidor_ubuntu/06-segunda_resposta.png)

Consulte a [sequência completa do teste consultivo](./images/02-contexto_servidor_ubuntu/README.md).

### 4.3. Testes das skills adicionais

**Skill Git e GitHub**

Os prints mostram a leitura da skill, a inspeção do repositório e a resposta consultiva do agente antes de sugerir qualquer operação de histórico.

![Leitura da skill Git e GitHub](./images/03-skill_git_github/02-leitura_skill.png)

![Resposta consultiva da skill Git e GitHub](./images/03-skill_git_github/03-resposta.png)

Consulte a [sequência completa do teste da skill Git e GitHub](./images/03-skill_git_github/README.md).

**Skill Engenharia de Prompt**

Os prints mostram a leitura da skill, o diagnóstico do prompt vago e a reescrita em blocos e a orientação do ciclo de iteração.

![Leitura da skill Engenharia de Prompt](./images/04-skill_prompt_engineering/02-leitura_skill.png)

![Diagnóstico e prompt reescrito](./images/04-skill_prompt_engineering/03-resposta.png)

Consulte a [sequência completa do teste da skill Engenharia de Prompt](./images/04-skill_prompt_engineering/README.md).

## 👨‍💻 Autor

**Lorenzo Bruscato**

Estudante de Ciência da Computação, interessado em Cibersegurança, infraestrutura e redes de computadores.

**GitHub:** [LorenzoBruscato](https://github.com/LorenzoBruscato)

**Repositório:** [projeto-dio-agent](https://github.com/LorenzoBruscato/projeto-dio-agent)