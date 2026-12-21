import sqlite3


def login(username: str, password: str) -> bool:
    conn = sqlite3.connect(":memory:")
    cur = conn.cursor()
    cur.execute("CREATE TABLE users (username TEXT, password TEXT)")
    cur.execute("INSERT INTO users VALUES ('admin', 'secret')")

    # Correção: consulta parametrizada separa instrução SQL de dados do usuário
    query = "SELECT 1 FROM users WHERE username = ? AND password = ?"
    row = cur.execute(query, (username, password)).fetchone()
    return row is not None
