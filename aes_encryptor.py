import base64
import os
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.ciphers.aead import AESGCM

DEFAULT_ITERATIONS = 100_000
SALT_SIZE = 16
NONCE_SIZE = 12
KEY_LENGTH = 32  # 256 bits

def derive_key(password: str, salt: bytes, iterations=DEFAULT_ITERATIONS) -> bytes:
    kdf = PBKDF2HMAC(
        algorithm=hashes.SHA256(),
        length=KEY_LENGTH,
        salt=salt,
        iterations=iterations,
    )
    return kdf.derive(password.encode())

def encrypt(data: bytes, password: str) -> bytes:
    salt = os.urandom(SALT_SIZE)
    nonce = os.urandom(NONCE_SIZE)
    key = derive_key(password, salt)

    aesgcm = AESGCM(key)
    ciphertext = aesgcm.encrypt(nonce, data, None)

    return base64.b64encode(salt + nonce + ciphertext)

def decrypt(token: bytes, password: str) -> bytes:
    decoded = base64.b64decode(token)
    salt = decoded[:SALT_SIZE]
    nonce = decoded[SALT_SIZE:SALT_SIZE + NONCE_SIZE]
    ciphertext = decoded[SALT_SIZE + NONCE_SIZE:]

    key = derive_key(password, salt)
    aesgcm = AESGCM(key)
    return aesgcm.decrypt(nonce, ciphertext, None)
