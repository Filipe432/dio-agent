import sqlite3


def login(usuario, senha):
    conn = sqlite3.connect("usuarios.db")
    cursor = conn.cursor()
    # FALHA: Concatenação direta permite SQL Injection
    query = (
        f"SELECT * FROM users WHERE username = '{usuario}' AND password ="
        f" '{senha}'"
    )
    cursor.execute(query)
    return cursor.fetchone()
