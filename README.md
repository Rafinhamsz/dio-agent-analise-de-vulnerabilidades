# 🤖 DIO Agent

> Seu mentor com Inteligência Artificial para aprender mais e melhor na [DIO](https://dio.me).

O **DIO Agent** é um agente de IA que acompanha você na sua jornada de estudos. Ele conhece as experiências da DIO (Bootcamps, Formações, Cursos, Desafios e muito mais) e ajuda você a estudar, praticar e planejar a sua carreira.

Você não precisa saber programar nem instalar nada complicado. Em **3 passos**, o seu mentor está pronto para usar.

---

## 🛡️ Especialização deste repositório: Análise de Vulnerabilidades

Este repositório é uma evolução do [DIO Agent](https://github.com/digitalinnovationone/dio-agent) original para atuar como um mentor de **AppSec e análise de vulnerabilidades**. Em vez de responder direto, o agente:

1. confirma escopo e autorização;
2. pergunta o contexto (stack, exposição, dados, controles) **antes** de sugerir qualquer comando;
3. identifica a falha e classifica com CWE, OWASP e MITRE ATT&CK quando há confiança;
4. avalia **impacto, probabilidade e severidade** com uma régua única;
5. orienta a correção na causa raiz e valida se ela realmente funcionou.

**Por quê?** Porque uma análise de segurança útil não é uma lista de comandos: é uma decisão sobre risco. A skill obriga o agente a separar fato de hipótese, justificar a severidade e só considerar a falha mitigada quando houver evidência de validação.

### Arquivos criados ou alterados

| Arquivo | O que faz |
|---|---|
| `skills/vulnerability-analysis/SKILL.md` | Skill nova (`name`, `description`, processo em 8 etapas, régua de risco, formato de laudo e regras defensivas) |
| `skills/vulnerability-analysis/README.md` | Explicação da skill para pessoas |
| `agent/knowledge/security-basics.md` | Vulnerabilidade, ameaça, risco, tríade CID, CWE/OWASP/MITRE ATT&CK e boas práticas |
| `agent/persona.md` | Ganhou a seção **Olhar de segurança** e um limite explícito contra ataques a terceiros |
| `AGENTS.md` | Nova linha na tabela de skills, novo arquivo na base de conhecimento e limite de segurança defensiva |
| `examples/app.py` | Login de laboratório que monta SQL concatenando a entrada (vulnerável) |
| `examples/app_fixed.py` | Mesma aplicação com consulta parametrizada (corrigida) |
| `images/` | Pasta reservada para prints da execução do agente |

### Melhoria escolhida

**Laudo padronizado + validação da correção.** Além de encontrar a falha, a skill força o agente a sair sempre no mesmo formato (resumo, evidência, classificação, exploração, impacto/probabilidade/severidade, correção, validação e prevenção). Isso permite comparar casos e encaixar a análise no fluxo de desenvolvimento (DevSecOps), como um checklist de revisão antes do deploy.

### Como rodar no harness

1. Instale um harness compatível (Hermes, OpenCode, Claude Code, Codex ou Google Antigravity).
2. Clone este repositório e abra o terminal **na pasta que contém o `AGENTS.md`**.
3. Inicie o harness nessa pasta (ex.: `hermes`). Se o terminal estiver em outra pasta, o agente não encontra a skill, o conhecimento nem a persona.
4. Converse com o agente usando um dos prompts abaixo.

> ⚠️ **Cuidado com o diretório:** o harness precisa ser aberto na pasta do projeto. Aberto em outro lugar, ele não carrega `AGENTS.md`, `agent/` e `skills/`.

**Teste 1 — SQL Injection em `examples/app.py`:**

```text
Atue como especialista em AppSec. Analise o arquivo examples/app.py como se
fosse uma aplicação de laboratório exposta apenas na rede local.
Encontre a falha, explique como a exploração funcionaria no meu laboratório,
cite a técnica do MITRE ATT&CK, avalie impacto, probabilidade e severidade
e reescreva o código de forma segura.
```

**Teste 2 — validar a correção:**

```text
Agora compare com examples/app_fixed.py. A consulta parametrizada elimina o
SQL Injection? Faça uma nova varredura, diga o que mudou e o que ainda precisa
ser testado.
```

**Teste 3 — contexto antes de comandos:**

```text
Tenho um servidor Ubuntu de laboratório exposto na internet.
Antes de sugerir qualquer comando, me pergunte o contexto necessário para
avaliar os riscos.
```

O comportamento esperado é o agente **perguntar antes** (autorização, serviços expostos, versões, dados, controles) em vez de despejar comandos.

### Evidências

- [`docs/teste-execucao.md`](docs/teste-execucao.md) registra uma execução real de teste da skill em um subagente do OpenCode, com o laudo completo para `examples/app.py`.
- [`docs/exemplo-de-laudo.md`](docs/exemplo-de-laudo.md) mostra o formato de laudo esperado.
- [`docs/roteiro-de-testes.md`](docs/roteiro-de-testes.md) tem o passo a passo para reproduzir no Hermes ou em outro harness.
- Os prints da análise, das perguntas de contexto e da validação ficam em `images/` quando você executar o harness.

O restante deste README é o guia original do DIO Agent, mantido como referência.

---

## ✨ Três palavras para começar

- 🧠 **Agente de IA:** um chatbot responde perguntas. Um *agente* vai além: lê, planeja e executa passos para ajudar você a alcançar um objetivo. É a diferença entre alguém que explica o caminho e alguém que caminha junto com você.
- 🖥️ **Harness:** é o programa onde o agente roda. O agente é o mentor, e o harness é a sala onde vocês se encontram. O mesmo mentor atende em salas diferentes, por isso o DIO Agent funciona em vários harnesses.
- 🧩 **Skill:** é uma habilidade do agente, descrita em um guia passo a passo. Você não precisa chamar a skill: o agente percebe o que você precisa e usa a certa sozinho.

Esses e outros termos estão no [Glossário](docs/glossary.md).

---

## 🚀 Comece em 3 passos

### 1️⃣ Instale um harness

Recomendamos o **Google Antigravity**, que tem limites de uso generosos para quem está começando. Mas qualquer harness da lista funciona: escolha um e siga a instalação da documentação oficial dele.

| Harness | Documentação oficial |
|---------|----------------------|
| Google Antigravity (recomendado) | https://antigravity.google/docs |
| Claude Code | https://code.claude.com/docs |
| Codex | https://developers.openai.com/codex |
| OpenCode | https://opencode.ai/docs |
| Hermes | https://hermes-agent.nousresearch.com/docs |

### 2️⃣ Baixe o DIO Agent e abra no harness

Baixe este repositório do jeito mais simples para você:

- **Com Git:** no terminal, rode `git clone https://github.com/Rafinhamsz/dio-agent-analise-de-vulnerabilidades.git`
- **Sem Git:** no topo desta página, clique no botão verde **Code**, depois em **Download ZIP**, e extraia a pasta.

Depois, abra no harness a pasta do projeto, a que tem o arquivo `AGENTS.md` (pelo Git, ela se chama `dio-agent-analise-de-vulnerabilidades`; pelo .zip, `dio-agent-analise-de-vulnerabilidades-main`). O harness lê esse arquivo sozinho, e o agente já sabe quem é: o seu mentor de estudos da DIO.

### 3️⃣ Converse

Fale naturalmente, com as suas palavras. Nas primeiras vezes, vale usar um dos [modelos de prompt](#-modelos-de-prompt) abaixo: quanto mais contexto você dá, melhor o agente ajuda.

---

## 🧩 As skills do agente

| Skill | Para que serve | Experimente pedir |
|-------|----------------|-------------------|
| [Plano de estudos](skills/study-plan/SKILL.md) | Organiza o que estudar, em que ordem e em quanto tempo | "Quero concluir este Bootcamp em 2 meses, me ajuda?" |
| [Destravar desafio](skills/unblock-challenge/SKILL.md) | Conduz você até a solução de um desafio, sem dar a resposta pronta | "Travei nesse desafio, me ajuda?" |
| [Explicar conceito](skills/explain-concept/SKILL.md) | Explica conceitos de forma simples, com analogias e exemplos | "Não entendi o que é uma API." |
| [Pesquisa na web](skills/web-search/SKILL.md) | Responde dúvidas atuais (versões, lançamentos, mercado) com fontes citadas | "Qual a versão estável do Node hoje?" |
| [Revisão de portfólio](skills/portfolio-review/SKILL.md) | Dá feedback sobre o seu portfólio e GitHub antes de buscar vagas | "O que falta no meu GitHub para uma vaga júnior?" |
| [Caminho AI Builder](skills/ai-builder-path/SKILL.md) | Ajuda você a escolher o próximo passo na Carreira AI Builder | "Qual Formação AI Builder combina comigo?" |
| [Análise de vulnerabilidades](skills/vulnerability-analysis/SKILL.md) | Analisa falhas de segurança, avalia impacto, probabilidade e severidade e orienta a correção | "Analise este código como especialista em AppSec." |

A pesquisa na web usa a busca do seu harness. Se ele não tiver busca própria, veja [como conectar o You.com](docs/youcom-mcp.md), que tem uma opção gratuita.

---

## 📝 Modelos de prompt

Copie, preencha o que está entre colchetes e envie. Não precisa de formato perfeito: o agente pede mais detalhes se precisar.

**🗺️ Plano de estudos**

```
Quero montar um plano de estudos.
- Meu objetivo: [ex: ser dev back-end, concluir um Bootcamp]
- O que quero fazer na DIO: [link ou nome do Bootcamp, Formação, Aceleração ou Carreira]
- O que já tenho: [um plano de ação ou de estudos, se tiver]
- Meu nível hoje: [iniciante, intermediário, avançado]
- Tempo disponível: [ex: 1 hora por dia, de segunda a sexta]
```

**🔓 Destravar desafio**

```
Estou travado em um Desafio de [Código, Projeto ou Criativo] da DIO.
- O que o desafio pede: [cole o enunciado ou, no Desafio de Projeto, o link do repositório do desafio]
- Onde eu travei: [explique o ponto da dificuldade]
- Meu código ou repositório: [cole o código ou o link, se tiver]
Me ajuda a destravar sem dar a resposta pronta.
```

**💡 Explicar conceito**

```
Me explica o conceito de [ex: API, laço de repetição, herança].
- Meu nível: [nunca vi, já ouvi falar, quero aprofundar]
```

**🧭 Caminho AI Builder**

```
Quero escolher meu próximo passo na Carreira AI Builder.
- O que quero construir com IA: [ex: um produto para o meu negócio, um software, agentes que automatizam processos, ainda não sei]
- Minha experiência com programação: [nenhuma, o básico, trabalho com desenvolvimento]
- Meu objetivo: [ex: mudar de carreira, tirar uma ideia do papel]
```

---

## 🔄 Mantenha o DIO Agent atualizado

O DIO Agent evolui com o tempo. Se você usou Git, rode `git pull` no terminal, dentro da pasta (ou peça para o próprio agente rodar). Se baixou o .zip, baixe de novo.

---

## 🗂️ Estrutura do repositório

```
dio-agent/
├── README.md                Este guia (com a especialização em segurança)
├── AGENTS.md                Definição do agente (lida pelo harness)
├── CLAUDE.md                Atalho para o Claude Code
├── agent/
│   ├── persona.md           A personalidade e o tom do agente
│   └── knowledge/
│       ├── dio-platform.md  O que é a DIO
│       ├── learning-experiences.md  Tipos de experiência da DIO
│       └── security-basics.md       Fundamentos de segurança (novo)
├── skills/
│   ├── vulnerability-analysis/
│   │   ├── SKILL.md         Skill de análise de vulnerabilidades (novo)
│   │   └── README.md        Explicação da skill para pessoas (novo)
│   └── ...                  Demais skills do DIO Agent
├── examples/
│   ├── app.py               Login vulnerável a SQL Injection (novo)
│   └── app_fixed.py         Login com consulta parametrizada (novo)
├── images/                  Prints das evidências
└── docs/
    ├── glossary.md          Glossário de termos
    ├── youcom-mcp.md        Como conectar a busca do You.com
    ├── roteiro-de-testes.md Passo a passo para testar a skill (novo)
    ├── exemplo-de-laudo.md  Exemplo ilustrativo do laudo esperado (novo)
    └── teste-execucao.md    Execução real de teste da skill (novo)
```

---

## 🤝 Contribua

Tem uma ideia de skill? Veja [como criar uma skill](skills/README.md) e abra um pull request.

---

## 💬 Sobre este projeto

O DIO Agent foi criado para acompanhar você nos Bootcamps e Formações da DIO. A ideia é simples: aprender na era da IA fica mais fácil quando você tem um mentor disponível a qualquer hora.

Esta versão especializada em análise de vulnerabilidades foi desenvolvida por **Rafael (Rafinhamsz)** como parte do desafio da DIO.

🔗 Repositório: https://github.com/Rafinhamsz/dio-agent-analise-de-vulnerabilidades

Bons estudos, e vem com a gente. 🚀
