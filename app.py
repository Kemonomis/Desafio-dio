import sqlite3
from contextlib import closing

_DB = "banco_de_de_dados.db"


def fazer_login(usuario, senha):
    if not isinstance(usuario, str) or not isinstance(senha, str):
        return "Acesso Negado."
    if not usuario or not senha:
        return "Acesso Negado."
    if len(usuario) > 150 or len(senha) > 256:
        return "Acesso Negado."

    with closing(sqlite3.connect(_DB)) as conexao:
        try:
            cursor = conexao.cursor()
            cursor.execute(
                "SELECT 1 FROM usuarios WHERE username = ? AND password = ? LIMIT 1",
                (usuario, senha),
            )
            resultado = cursor.fetchone()
        except sqlite3.Error:
            # Em producao, logue o erro internamente com um ID de correlacao;
            # nunca devolva detalhes do banco para o usuario.
            return "Acesso Negado."

    return "Acesso permitido!" if resultado else "Acesso Negado."