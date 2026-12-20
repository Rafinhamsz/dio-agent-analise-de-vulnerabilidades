# Exemplos para testar a skill

Dois arquivos de laboratório para exercitar a skill `vulnerability-analysis`.

## `app.py` — vulnerável

O login monta a consulta SQL concatenando usuário e senha:

```python
query = (
    "SELECT id, username FROM users "
    f"WHERE username = '{username}' AND password = '{password}'"
)
```

Isso permite **SQL Injection (CWE-89 / OWASP A03:2021 – Injection)**. Em um
laboratório local, uma entrada como `' OR '1'='1' --` altera a cláusula
`WHERE` e faz o login retornar um usuário sem senha válida.

## `app_fixed.py` — corrigido

O mesmo login usa consulta parametrizada:

```python
query = "SELECT id, username FROM users WHERE username = ? AND password = ?"
return conn.execute(query, (username, password)).fetchone()
```

Agora a entrada é tratada como dado. A mesma tentativa de injeção resulta em
"Usuário ou senha inválidos".

## Como testar

```bash
python examples/app.py
# Usuário: ' OR '1'='1' --
# Senha: qualquer
# Resultado esperado: login aceito (falha)

python examples/app_fixed.py
# Usuário: ' OR '1'='1' --
# Senha: qualquer
# Resultado esperado: usuário ou senha inválidos (corrigido)
```

Use apenas em ambiente próprio de estudo.
