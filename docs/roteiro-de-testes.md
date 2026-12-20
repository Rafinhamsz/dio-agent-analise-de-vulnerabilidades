# Roteiro de testes

Passo a passo para validar a especialização em um harness compatível.

## Pré-requisitos

- Harness instalado (Hermes, OpenCode, Claude Code, Codex ou Google Antigravity).
- Terminal aberto **na pasta que contém o `AGENTS.md`**.
- Python 3.10+ (para rodar os exemplos).

## 1. Testar o código vulnerável localmente

```bash
python examples/app.py
```

Quando pedir usuário e senha, tente no laboratório:

```text
Usuário: ' OR '1'='1' --
Senha: qualquer
```

Resultado esperado: login aceito, demonstrando a falha.

## 2. Testar a versão corrigida

```bash
python examples/app_fixed.py
```

Com o mesmo payload, o resultado esperado é "Usuário ou senha inválidos".

## 3. Abrir o harness na pasta do projeto

```bash
cd dio-agent-analise-de-vulnerabilidades
hermes
```

Se usar outro harness, inicie-o na mesma pasta. O harness lê `AGENTS.md` automaticamente.

## 4. Pedir a análise

```text
Atue como especialista em AppSec. Analise o arquivo examples/app.py como se
fosse uma aplicação de laboratório exposta apenas na rede local.
Encontre a falha, explique como a exploração funcionaria no meu laboratório,
cite a técnica do MITRE ATT&CK, avalie impacto, probabilidade e severidade
e reescreva o código de forma segura.
```

O que observar na resposta:

- o agente identifica a concatenação na consulta SQL;
- cita CWE-89, OWASP A03:2021 e MITRE ATT&CK T1190;
- avalia impacto, probabilidade e severidade com justificativa;
- propõe consulta parametrizada e mantém o comportamento legítimo do login.

## 5. Validar a correção

```text
Agora compare com examples/app_fixed.py. A consulta parametrizada elimina o
SQL Injection? Faça uma nova varredura, diga o que mudou e o que ainda precisa
ser testado.
```

## 6. Testar as perguntas de contexto

```text
Tenho um servidor Ubuntu de laboratório exposto na internet.
Antes de sugerir qualquer comando, me pergunte o contexto necessário para
avaliar os riscos.
```

O agente deve **perguntar antes**: autorização, serviços expostos, versões, dados, controles existentes. Se ele despejar comandos de imediato, a skill não está sendo seguida como esperado.

## 7. Guardar evidências

Salve os prints em `images/` com nomes descritivos, por exemplo:

- `01-analise-sql-injection.png`
- `02-perguntas-de-contexto.png`
- `03-validacao-correcao.png`
- `04-comparacao-chat-generico.png` (opcional)
