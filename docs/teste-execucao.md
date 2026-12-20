# Teste de execução da skill

> **Nota de transparência:** este teste foi executado em um subagente do OpenCode (harness compatível com `AGENTS.md`), lendo os mesmos arquivos deste repositório — `AGENTS.md`, `agent/persona.md`, `agent/knowledge/security-basics.md` e `skills/vulnerability-analysis/SKILL.md`. Não foi executado no Hermes nem é um print de terminal. O objetivo é registrar uma execução real da skill para validação do processo.

## Pedido enviado

```text
Atue como especialista em AppSec. Analise o arquivo examples/app.py como se fosse uma aplicação de laboratório exposta apenas na rede local. Encontre a falha, explique como a exploração funcionaria no meu laboratório, cite a técnica do MITRE ATT&CK, avalie impacto, probabilidade e severidade e reescreva o código de forma segura.
```

## Resposta produzida

## Análise de vulnerabilidade

**Escopo:** `examples/app.py` do seu projeto, tratado como aplicação de laboratório acessível apenas pela rede local. A análise cobre o arquivo lido e o padrão de código nele usado; não inclui infraestrutura, rede ou outros arquivos do projeto.
**Confiança:** alta para a falha no código (ela está visível e é inequívoca). Média para a nota de risco — falta confirmar se esse script roda só como CLI na sua máquina ou se está embrulhado em um serviço web/API que outros hosts da rede alcançam, e se os dados são fictícios ou reais.

### 1. Resumo

O `login()` monta a consulta SQL juntando o texto digitado pela pessoa diretamente na string. Isso é **SQL Injection**: a entrada deixa de ser "dado" e passa a ser interpretada como parte do comando. Na prática, dá para entrar sem saber a senha e, com uma variação do mesmo payload, ler outros registros da tabela `users`. É o clássico "a falha não é a senha fraca, é a consulta mal montada".

### 2. Evidência

`examples/app.py`, linhas 28–35:

```python
def login(conn: sqlite3.Connection, username: str, password: str):
    # VULNERABILIDADE: a entrada da pessoa é concatenada diretamente no SQL.
    query = (
        "SELECT id, username FROM users "
        f"WHERE username = '{username}' AND password = '{password}'"
    )
    print(f"[debug] Consulta executada: {query}")
    return conn.execute(query).fetchone()
```

Causa raiz: as linhas 30–33 usam f-string para colar `username` e `password` dentro do SQL. A linha 34 ainda imprime a consulta final no console — útil no laboratório, mas é vazamento de informação (mostra a estrutura interna para quem vê a saída).

Dois pontos secundários que observei no mesmo arquivo, e que trato à parte:

- Linhas 21–24: as senhas de exemplo (`SenhaForte123`, `estudar123`) ficam em **texto puro**. Serve para o laboratório, não para produção.
- Linhas 13–17: o banco é `:memory:`, então nada persiste entre execuções. Isso **reduz** o impacto real aqui — não há dados históricos para vazar.

### 3. Classificação

- **CWE:** CWE-89 — Improper Neutralization of Special Elements used in an SQL Command ("SQL Injection"). O secundário do print de debug se aproxima de CWE-209 (mensagem expondo informação interna).
- **OWASP:** A03:2021 – Injection.
- **MITRE ATT&CK:** aqui vale uma ressalva honesta. O ATT&CK descreve **como o adversário age**, não a fraqueza — a falha é CWE-89; a técnica é outra camada. No formato atual, `app.py` é um script de linha de comando: quem digita é a própria pessoa no terminal, então não há "atacante remoto" e o ATT&CK não encaixa bem. Se você expuser esse código atrás de um serviço web/API na rede local (o cenário "exposto na rede local" que você descreveu), a técnica que se aplica é **T1190 – Exploit Public-Facing Application**. Essa parte é hipótese, dependente de como o serviço está publicado.

### 4. Como a exploração funciona (ambiente controlado)

Mecanismo, em passos:

1. O programa pergunta usuário e senha e joga os dois dentro da string SQL.
2. O banco recebe a string **já montada** e obedece a ela por inteiro — inclusive qualquer trecho de SQL que tenha entrado junto.
3. Se a entrada contém `'` (fecha a aspa) e `--` (comenta o resto da linha), o pedaço `AND password = '...'` vira comentário e deixa de ser avaliado.

No seu laboratório, com o próprio `app.py`, o payload mínimo para provar o ponto é:

```text
Usuário: admin' --
Senha:   qualquer coisa
```

A consulta que o debug vai mostrar é:

```sql
SELECT id, username FROM users WHERE username = 'admin' --' AND password = 'qualquer coisa'
```

Tudo depois de `--` é comentário. A condição de senha desaparece e o `SELECT` devolve o `admin`. Login sem credencial.

Para provar que também dá para **ler outros registros** (confidencialidade), a variação conceitual é usar `UNION SELECT` para anexar uma segunda consulta à primeira. Não vou colar o payload completo: no seu caso ele não é necessário, porque o `admin' --` já demonstra a falha, e o princípio do "mínimo necessário para provar" vale também no laboratório. O que importa entender é que, uma vez que a entrada altera a estrutura da consulta, o atacante escolhe o que o banco devolve.

Se o script estiver atrás de um endpoint HTTP na sua rede local, o mesmo raciocínio se aplica via parâmetro da requisição — aí sim como T1190. Nesse formato, o impacto cresce, porque qualquer máquina da rede alcança o serviço.

**Antes de rodar:** confirme que esse laboratório é seu (ou que você tem autorização por escrito), que ele está isolado de dados reais e que não há outros hosts além dos seus na mesma rede. Se alguma dessas respostas for "não", pare aqui e me diga — a análise continua, mas sem executar nada.

### 5. Avaliação de risco

| Dimensão | Avaliação | Justificativa |
|---|---|---|
| **Impacto** | Médio | A falha quebra confidencialidade (leitura de todos os usuários) e integridade/autenticação (login sem senha), mas o banco é `:memory:` com dois registros fictícios, sem dados pessoais, financeiros ou reais em jogo. Subiria para Alto/Crítico se os mesmos dados fossem reais ou se o login protegesse algo de valor. |
| **Probabilidade** | Média | Explorar é trivial: não exige ferramenta, autenticação prévia nem conhecimento avançado — dois caracteres bastam. O que segura a nota é o contexto: acesso restrito à rede local e, no formato CLI, o "atacante" é quem já está no terminal. |
| **Severidade** | Média | Impacto Médio com probabilidade Média. Pela regra prática da skill, é Média. Registro importante: **o padrão de código é grave** — em produção, exposto na internet com dados reais, a mesma falha vira Crítica. A nota aqui reflete o seu laboratório, não o código em abstrato. |

O que mudaria a avaliação: dados reais ou credenciais reaproveitadas → Impacto Alto/Crítico; serviço HTTP acessível por toda a rede → Probabilidade Alta; WAF ou rede isolada → Probabilidade Baixa.

### 6. Correção recomendada

A correção na origem é **consulta parametrizada**: você entrega o texto do SQL e os valores em separado, e o driver do banco trata os valores como dado — nunca como comando. É exatamente o que já existe em `examples/app_fixed.py`, linhas 31–34:

```python
def login(conn: sqlite3.Connection, username: str, password: str):
    # CORREÇÃO: consulta parametrizada com placeholders (?) e tupla de parâmetros.
    query = "SELECT id, username FROM users WHERE username = ? AND password = ?"
    return conn.execute(query, (username, password)).fetchone()
```

Patch mínimo, se você quiser aplicar só a diferença no `app.py`: troque as linhas 30–35 por esse bloco e **remova o `print` de debug** (linha 34) — ele não é necessário depois da correção e expõe a consulta.

Trade-off e limites da correção:

- Resolve a injeção. Não resolve senha em texto puro (linhas 21–24): isso pede hash com Argon2, bcrypt ou scrypt. O próprio `app_fixed.py` já anota isso no cabeçalho.
- Não resolve autorização nem sessão — o script não tem nenhuma das duas.
- Se um dia isso virar serviço, a consulta parametrizada continua sendo a base, mas entra também validação de entrada, rate limiting e logs.
- O que **não** serve como solução: escapar aspas com `replace("'", "''")` ou bloquear a palavra `--`. Isso é paliativo, quebra com outras variações e dá falsa sensação de segurança.

### 7. Como validar

1. Aplique a correção e rode de novo o **mesmo** payload: usuário `admin' --`, senha qualquer. Agora deve cair em `[-] Usuário ou senha inválidos.` — a entrada virou um nome de usuário esquisito, não um comando.
2. **Teste funcional:** `admin` com `SenhaForte123` deve continuar entrando normalmente. Correção que quebra o login legítimo não é correção.
3. **Teste negativo extra:** use um usuário com apóstrofo de verdade, tipo `d'Ávila`, e confirme que ele é aceito como texto comum — sinal de que o dado está sendo tratado como dado.
4. Rode um teste de injeção mais amplo (por exemplo, uma lista de payloads conhecidos) e confirme que nenhum altera o resultado.
5. Revise o resto do projeto procurando o mesmo padrão: qualquer `f"SELECT ... {variavel}"`, `.format()` ou `%` dentro de SQL. Se houver `execute("... " + entrada)`, é a mesma falha em outro lugar.

Só considere mitigado quando tiver **evidência** de que a entrada não altera mais a estrutura da consulta — não basta o código "parecer certo".

### 8. Prevenção

- **Padrão do time:** consulta parametrizada (ou ORM) como regra, nunca concatenação. Vale colocar isso no guia de code review do projeto.
- **Menor privilégio no banco:** o usuário da aplicação não precisa de `DROP`, `ALTER` nem acesso a todas as tabelas.
- **Senhas com hash** adequado e nunca em texto puro ou log.
- **Nada de debug em produção:** o `print` da consulta é ótimo para aprender e péssimo para rodar.
- **SAST/DAST no fluxo:** um analisador estático pega esse padrão de f-string em SQL antes do commit.
- **Testes de segurança automatizados** com casos de injeção no CI.
- **Logs e monitoramento** de tentativas de login repetidas e entradas com caracteres de controle.

Se quiser se aprofundar, procure na plataforma da DIO por **Cursos, Formações ou Bootcamps na área de cibersegurança** — especialmente os que cobrem desenvolvimento seguro e OWASP Top 10. Não vou citar nome específico sem ter confirmado, então vale buscar por esses termos em https://dio.me.

---

Uma pergunta para fechar, e é a que muda a nota de risco: **esse `app.py` roda hoje só como script no seu terminal, ou você colocou ele atrás de algum serviço (Flask, FastAPI, etc.) que outras máquinas da rede acessam?** Com essa resposta eu ajusto a probabilidade e a severidade com precisão.

E me conta: a ideia do `admin' --` ficou clara? Se quiser, no próximo passo a gente desmonta linha por linha por que o banco obedece ao comentário.
