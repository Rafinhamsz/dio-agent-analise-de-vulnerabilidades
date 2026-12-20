#!/usr/bin/env python3
"""
Aplicação de laboratório CORRIGIDA contra SQL Injection (CWE-89).

Uso:
    python examples/app_fixed.py

A diferença em relação a examples/app.py é o uso de consulta parametrizada:
o banco recebe os valores separados do texto da consulta, então a entrada
é tratada como dado e não altera a estrutura do SQL.

Observação: para produção, também armazene senhas com hash adequado
(Argon2, bcrypt ou scrypt) e nunca em texto puro.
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
    # CORREÇÃO: consulta parametrizada com placeholders (?) e tupla de parâmetros.
    query = "SELECT id, username FROM users WHERE username = ? AND password = ?"
    return conn.execute(query, (username, password)).fetchone()


def main() -> None:
    conn = criar_banco()
    print("=== Login de laboratório (versão corrigida) ===")
    username = input("Usuário: ")
    password = input("Senha: ")
    usuario = login(conn, username, password)
    if usuario:
        print(f"[+] Login OK: id={usuario[0]}, usuário={usuario[1]}")
    else:
        print("[-] Usuário ou senha inválidos.")


if __name__ == "__main__":
    main()
