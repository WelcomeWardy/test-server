from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives import serialization
from cryptography.hazmat.primitives import hashes
from cryptography.hazmat.primitives.asymmetric import padding
from cryptography.hazmat.primitives.asymmetric import ec

import base64
import os

AES_KEY_FILE = "secrets/aes.key"

def load_aes_key():
    with open(AES_KEY_FILE, "rb") as f:
        return f.read()

def encrypt_note(note):

    key = load_aes_key()

    aes = AESGCM(key)

    nonce = os.urandom(12)

    ciphertext = aes.encrypt(
        nonce,
        note.encode(),
        None
    )

    return base64.b64encode(
        nonce + ciphertext
    ).decode()

def decrypt_note(data):

    key = load_aes_key()

    raw = base64.b64decode(data)

    nonce = raw[:12]
    ciphertext = raw[12:]

    aes = AESGCM(key)

    decrypted = aes.decrypt(
        nonce,
        ciphertext,
        None
    )

    return decrypted.decode()

def rsa_encrypt(message):

    with open(
        "certs/rsa_public.pem",
        "rb"
    ) as f:

        public_key = serialization.load_pem_public_key(
            f.read()
        )

    encrypted = public_key.encrypt(
        message.encode(),

        padding.OAEP(
            mgf=padding.MGF1(
                algorithm=hashes.SHA256()
            ),

            algorithm=hashes.SHA256(),
            label=None
        )
    )

    return base64.b64encode(
        encrypted
    ).decode()

def ecc_sign(message):

    with open(
        "certs/ecc_private.pem",
        "rb"
    ) as f:

        private_key = serialization.load_pem_private_key(
            f.read(),
            password=None
        )

    signature = private_key.sign(
        message.encode(),
        ec.ECDSA(hashes.SHA256())
    )

    return base64.b64encode(
        signature
    ).decode()
