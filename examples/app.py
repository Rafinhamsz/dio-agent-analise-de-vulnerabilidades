#!/usr/bin/env python3
"""
Aplicação de laboratório VULNERÁVEL a SQL Injection (CWE-89).

Uso:
    python examples/app.py

Nunca use este padrão em produção. O objetivo é servir de entrada para
a skill `vulnerability-analysis` demonstrar análise, exploração em
laboratório, avaliação de risco e correção.
"""

import sqlite3


def criar_banco() -> sqlite3.Connection:
    conn = sqlite3.connect(":memory:")
    conn.execute(
        "CREATE TABLE users (id INTEGER PRIMARY KEY, username TEXT, password TEXT)"
    )
    conn.executemany(
        "INSERT INTO users (username, password) VALUES (?, ?)",
        [("admin", "SenhaForte123"), ("estudante", "estudar123")],
    )
    return conn


def login(conn: sqlite3.Connection, username: str, password: str):
    # VULNERABILIDADE: a entrada da pessoa é concatenada diretamente no SQL.
    query = (
        "SELECT id, username FROM users "
        f"WHERE username = '{username}' AND password = '{password}'"
    )
    print(f"[debug] Consulta executada: {query}")
    return conn.execute(query).fetchone()


def main() -> None:
    conn = criar_banco()
    print("=== Login de laboratório (versão vulnerável) ===")
    username = input("Usuário: ")
    password = input("Senha: ")
    usuario = login(conn, username, password)
    if usuario:
        print(f"[+] Login OK: id={usuario[0]}, usuário={usuario[1]}")
    else:
        print("[-] Usuário ou senha inválidos.")


if __name__ == "__main__":
    main()
