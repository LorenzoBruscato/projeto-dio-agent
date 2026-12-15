"""Login com consulta parametrizada e senha armazenada com hash.

Correção da falha de SQL Injection em agent/app.py:
- a entrada do usuário nunca é concatenada na SQL (usa parâmetros);
- a senha não é comparada em texto puro nem armazenada em texto puro;
- a resposta é sempre genérica, para não revelar se o usuário existe.
"""

import hashlib
import hmac
import os
import sqlite3

DB_PATH = "banco_de_dados.db"

PBKDF2_ITERATIONS = 600_000
SALT_BYTES = 16
ALGORITMO = "pbkdf2_sha256"

LIMITE_USUARIO = 150
LIMITE_SENHA = 1024


def _hash_senha(senha: str, salt: bytes | None = None) -> str:
    """Gera o hash de uma senha: algoritmo$iteracoes$salt$hash."""
    salt = salt or os.urandom(SALT_BYTES)
    digest = hashlib.pbkdf2_hmac(
        "sha256", senha.encode("utf-8"), salt, PBKDF2_ITERATIONS
    )
    return f"{ALGORITMO}${PBKDF2_ITERATIONS}${salt.hex()}${digest.hex()}"


def _verificar_senha(senha: str, armazenada: str) -> bool:
    """Compara a senha informada com o hash armazenado, em tempo constante."""
    try:
        algoritmo, iteracoes, salt_hex, digest_hex = armazenada.split("$")
        if algoritmo != ALGORITMO:
            return False
        digest = hashlib.pbkdf2_hmac(
            "sha256",
            senha.encode("utf-8"),
            bytes.fromhex(salt_hex),
            int(iteracoes),
        )
        return hmac.compare_digest(digest, bytes.fromhex(digest_hex))
    except (ValueError, TypeError):
        return False


def fazer_login(usuario: str, senha: str) -> str:
    """Verifica credenciais sem interpolar entrada em SQL."""
    if not isinstance(usuario, str) or not isinstance(senha, str):
        return "Acesso Negado!"
    if not usuario or not senha:
        return "Acesso Negado!"
    if len(usuario) > LIMITE_USUARIO or len(senha) > LIMITE_SENHA:
        return "Acesso Negado!"

    conexao = sqlite3.connect(DB_PATH)
    try:
        cursor = conexao.cursor()
        # O valor vai como parâmetro (?), jamais concatenado na query.
        cursor.execute(
            "SELECT senha FROM usuarios WHERE username = ?",
            (usuario,),
        )
        linha = cursor.fetchone()
    except sqlite3.Error:
        # Mensagem genérica: não vaza detalhes do banco para o cliente.
        return "Acesso Negado!"
    finally:
        conexao.close()

    if linha is None:
        # Custo de tempo equivalente ao de um usuário válido (evita enumerar contas).
        _hash_senha(senha)
        return "Acesso Negado!"

    if not _verificar_senha(senha, linha[0]):
        return "Acesso Negado!"

    return "Acesso Permitido!"


# --- Exemplo de uso / migração -------------------------------------------------
# Para criar um usuário com senha criptografada:
#   hash = _hash_senha("S3nh@Forte")
#   cursor.execute(
#       "INSERT INTO usuarios (username, senha) VALUES (?, ?)",
#       ("admin", hash),
#   )
#
# ATENÇÃO: a tabela atual guarda senhas em texto puro. Elas precisam ser
# migradas (redefinição forçada de senha ou rehash no primeiro login válido).
# Até a migração, o código acima recusaria esses registros, por design.