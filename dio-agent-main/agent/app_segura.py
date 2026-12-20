"""Login com consulta parametrizada e verificação de senha com hash.

Requisitos:
- a coluna `password` da tabela `usuarios` deve conter hashes gerados por
  hash_senha() (formato pbkdf2_sha256$iteracoes$salt$hash);
- senhas antigas guardadas em texto puro precisam ser re-hashadas uma única
  vez (ver nota de migração no fim do arquivo).
"""

import hashlib
import hmac
import os
import sqlite3
from contextlib import closing

CAMINHO_BANCO = os.path.join(os.path.dirname(os.path.abspath(__file__)), "banco_de_dados.db")

ITERACOES_PBKDF2 = 600_000
TAMANHO_MAX_USUARIO = 64
TAMANHO_MAX_SENHA = 1024


def hash_senha(senha, salt=None):
    """Gera um hash PBKDF2-HMAC-SHA256 com salt aleatório de 16 bytes."""
    salt = salt or os.urandom(16)
    digest = hashlib.pbkdf2_hmac(
        "sha256", senha.encode("utf-8"), salt, ITERACOES_PBKDF2
    )
    return f"pbkdf2_sha256${ITERACOES_PBKDF2}${salt.hex()}${digest.hex()}"


def verificar_senha(senha, hash_armazenado):
    """Compara a senha em texto claro com o hash, em tempo constante."""
    try:
        algoritmo, iteracoes, salt_hex, digest_hex = hash_armazenado.split("$")
        if algoritmo != "pbkdf2_sha256":
            return False

        digest = hashlib.pbkdf2_hmac(
            "sha256",
            senha.encode("utf-8"),
            bytes.fromhex(salt_hex),
            int(iteracoes),
        )
        return hmac.compare_digest(digest.hex(), digest_hex)
    except (AttributeError, TypeError, ValueError):
        return False


def fazer_login(usuario, senha):
    if not isinstance(usuario, str) or not isinstance(senha, str):
        return "Acesso Negado."
    if not usuario or not senha:
        return "Acesso Negado."
    if len(usuario) > TAMANHO_MAX_USUARIO or len(senha) > TAMANHO_MAX_SENHA:
        return "Acesso Negado."

    try:
        # O valor do usuário vai como parâmetro (?); o SQLite o trata como
        # dado, nunca como parte do comando SQL.
        with closing(sqlite3.connect(CAMINHO_BANCO)) as conexao:
            cursor = conexao.cursor()
            cursor.execute(
                "SELECT password FROM usuarios WHERE username = ?",
                (usuario,),
            )
            linha = cursor.fetchone()
    except sqlite3.Error:
        # Em produção, registre o erro em log sem guardar a senha.
        return "Acesso Negado."

    if linha is None:
        return "Acesso Negado."

    if verificar_senha(senha, linha[0]):
        return "Acesso Permitido!"
    return "Acesso Negado."


# --- Nota de migração ---------------------------------------------------------
# 1. Cadastre novos usuários com hash_senha(senha) em vez de gravar a senha.
# 2. Para usuários antigos, rode uma migração única:
#      UPDATE usuarios
#      SET password = ?
#      WHERE username = ?
#    passando hash_senha(senha_em_claro) para cada registro. Depois disso,
#    nenhuma senha em texto puro pode permanecer no banco.
# 3. Se o banco for replicado/backup, trate o arquivo como dado sensível.