import sqlite3
from contextlib import closing

_DB = "banco_de_de_dados.db"


def fazer_login(usuario, senha):
    """Autentica um usuario.

    Seguranca aplicada:
      - consulta PARAMETRIZADA (?): o valor do usuario nunca e
        interpretado como SQL (protege contra SQL Injection / CWE-89);
      - dados invalidos ou vazios sao rejeitados antes do banco;
      - erro de banco gera a MESMA resposta de falha, sem vazar
        detalhes internos (evita enumeracao/informacao).
    """
    # Validacao de entrada simples (defesa em profundidade, nao substitui
    # a consulta parametrizada).
    if not isinstance(usuario, str) or not isinstance(senha, str):
        return "Acesso Negado."
    if not usuario or not senha:
        return "Acesso Negado."
    if len(usuario) > 150 or len(senha) > 256:
        return "Acesso Negado."

    # closing() garante o close() mesmo se algo der errado.
    with closing(sqlite3.connect(_DB)) as conexao:
        try:
            cursor = conexao.cursor()
            cursor.execute(
                "SELECT 1 FROM usuarios WHERE username = ? AND password = ? LIMIT 1",
                (usuario, senha),          # <- valores passados fora do SQL
            )
            resultado = cursor.fetchone()
        except sqlite3.Error:
            # Em producao: registre o erro com ID de correlacao aqui,
            # mas nunca devolva detalhes do banco ao cliente.
            return "Acesso Negado."

    return "Acesso permitido!" if resultado else "Acesso Negado."
