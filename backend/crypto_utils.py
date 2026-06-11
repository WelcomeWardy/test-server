import subprocess
import base64
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

CERT_DIR = os.path.join(BASE_DIR, "certs")
DATA_DIR = os.path.join(BASE_DIR, "data")
SECRET_DIR = os.path.join(BASE_DIR, "secrets")

def aes_encrypt(message):

    plaintext_file = os.path.join(DATA_DIR, "plaintext.txt")
    encrypted_file = os.path.join(DATA_DIR, "encrypted.bin")
    aes_key = os.path.join(SECRET_DIR, "aes.key")

    with open(plaintext_file, "w") as f:
        f.write(message)

    cmd = [
        "openssl",
        "enc",
        "-aes-256-cbc",
        "-pbkdf2",
        "-salt",
        "-in",
        plaintext_file,
        "-out",
        encrypted_file,
        "-pass",
        f"file:{aes_key}"
    ]

    subprocess.run(cmd, check=True)

    with open(encrypted_file, "rb") as f:
        return base64.b64encode(f.read()).decode()


def rsa_encrypt(message):

    plaintext_file = os.path.join(DATA_DIR, "plaintext.txt")
    encrypted_file = os.path.join(DATA_DIR, "rsa_encrypted.bin")

    public_key = os.path.join(CERT_DIR, "rsa_public.pem")

    with open(plaintext_file, "w") as f:
        f.write(message)

    cmd = [
        "openssl",
        "pkeyutl",
        "-encrypt",
        "-pubin",
        "-inkey",
        public_key,
        "-in",
        plaintext_file,
        "-out",
        encrypted_file
    ]

    subprocess.run(cmd, check=True)

    with open(encrypted_file, "rb") as f:
        return base64.b64encode(f.read()).decode()


def ecc_sign(message):

    plaintext_file = os.path.join(DATA_DIR, "plaintext.txt")
    signature_file = os.path.join(DATA_DIR, "signature.bin")

    private_key = os.path.join(CERT_DIR, "ecc_private.pem")

    with open(plaintext_file, "w") as f:
        f.write(message)

    cmd = [
        "openssl",
        "dgst",
        "-sha256",
        "-sign",
        private_key,
        "-out",
        signature_file,
        plaintext_file
    ]

    subprocess.run(cmd, check=True)

    with open(signature_file, "rb") as f:
        return base64.b64encode(f.read()).decode()
