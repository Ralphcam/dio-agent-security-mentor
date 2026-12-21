import sqlite3


def login(username: str, password: str) -> bool:
    conn = sqlite3.connect(":memory:")
    cur = conn.cursor()
    cur.execute("CREATE TABLE users (username TEXT, password TEXT)")
    cur.execute("INSERT INTO users VALUES ('admin', 'secret')")

    # Falha intencional para estudo: concatenação direta em SQL (CWE-89 / SQL Injection)
    query = f"SELECT 1 FROM users WHERE username = '{username}' AND password = '{password}'"
    row = cur.execute(query).fetchone()
    return row is not None
