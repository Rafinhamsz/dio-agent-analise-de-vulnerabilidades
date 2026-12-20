# Exemplo ilustrativo de laudo

> Este arquivo mostra o **formato esperado** de saída da skill `vulnerability-analysis` para o `examples/app.py`. Não é um print de execução do Hermes; serve como referência de estrutura e de raciocínio.

## Análise de vulnerabilidade

**Escopo:** `examples/app.py`, aplicação de login em SQLite, executada localmente em laboratório, sem dados reais.
**Confiança:** alta para a falha de SQL Injection; o impacto final depende de onde a aplicação for publicada.

### 1. Resumo

A função `login()` monta a consulta SQL concatenando `username` e `password` recebidos da pessoa usuária. Isso permite SQL Injection e pode levar a bypass de autenticação e leitura indevida de dados.

### 2. Evidência

Em `examples/app.py`, a consulta é construída assim:

```python
query = (
    "SELECT id, username FROM users "
    f"WHERE username = '{username}' AND password = '{password}'"
)
```

A entrada externa entra diretamente no texto do SQL, sem separação entre comando e dado.

### 3. Classificação

- **CWE-89** – Improper Neutralization of Special Elements used in an SQL Command (SQL Injection)
- **OWASP Top 10: A03:2021** – Injection
- **MITRE ATT&CK:** T1190 – Exploit Public-Facing Application (a técnica descreve o comportamento do adversário; a fraqueza em si é CWE-89)

### 4. Como a exploração funciona (ambiente controlado)

No laboratório local, uma entrada como `' OR '1'='1' --` no campo de usuário faz a cláusula `WHERE` ser sempre verdadeira para o primeiro registro, retornando o usuário `admin` sem a senha correta. O teste foi confirmado em `examples/app.py` e bloqueado em `examples/app_fixed.py`.

### 5. Avaliação de risco

| Dimensão | Avaliação | Justificativa |
|---|---|---|
| Impacto | Médio (no laboratório local) / Alto (se exposto com dados reais) | No laboratório não há dados reais; em produção poderia expor credenciais e dados de usuários. |
| Probabilidade | Média (laboratório local) / Alta (se exposto na internet) | A falha é simples de explorar e não exige autenticação; no laboratório o acesso é restrito. |
| Severidade | Média (laboratório local) / Alta (se exposto) | Combinação de impacto e probabilidade conforme o contexto de exposição. |

### 6. Correção recomendada

Usar consulta parametrizada, separando o SQL dos valores:

```python
query = "SELECT id, username FROM users WHERE username = ? AND password = ?"
return conn.execute(query, (username, password)).fetchone()
```

Além disso: validar entrada, aplicar menor privilégio no banco e, em produção, armazenar senhas com hash adequado (Argon2, bcrypt ou scrypt), nunca em texto puro.

### 7. Como validar

1. Executar `examples/app_fixed.py` com o mesmo payload `' OR '1'='1' --`: o resultado deve ser "Usuário ou senha inválidos".
2. Executar com as credenciais corretas: o login deve continuar funcionando.
3. Revisar outros pontos do código que montem SQL por concatenação.

### 8. Prevenção

- Consultas parametrizadas em todo acesso ao banco.
- Code review e testes de segurança (SAST/DAST) no fluxo de desenvolvimento.
- Validação de entrada e mensagens de erro que não revelem detalhes internos.
- Monitoramento de tentativas de login e alertas para padrões anômalos.
