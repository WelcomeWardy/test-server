from flask import Flask, request, jsonify
from crypto_utils import (
    aes_encrypt,
    rsa_encrypt,
    ecc_sign
)

app = Flask(__name__)

@app.route("/")

def home():
    return "OpenSSL Crypto Server"


@app.route("/api/store_note", methods=["POST"])

def store_note():

    data = request.json

    encrypted = aes_encrypt(data["message"])

    return jsonify({
        "encrypted_data": encrypted
    })


@app.route("/api/rsa_encrypt", methods=["POST"])

def rsa_api():

    data = request.json

    encrypted = rsa_encrypt(data["message"])

    return jsonify({
        "rsa_encrypted": encrypted
    })


@app.route("/api/ecc_sign", methods=["POST"])

def ecc_api():

    data = request.json

    signature = ecc_sign(data["message"])

    return jsonify({
        "signature": signature
    })

users = {}


@app.route("/api/register", methods=["POST"])

def register():

    data = request.json

    username = data.get("username")
    password = data.get("password")

    users[username] = password

    return jsonify({
        "message": "User registered"
    })


@app.route("/api/login", methods=["POST"])

def login():

    data = request.json

    username = data.get("username")
    password = data.get("password")

    stored = users.get(username)

    if stored != password:

        return jsonify({
            "message": "Invalid credentials"
        }), 401

    encrypted = aes_encrypt(username)

    rsa_data = rsa_encrypt(username)

    signature = ecc_sign(username)

    return jsonify({
        "message": "Login successful",
        "aes": encrypted,
        "rsa": rsa_data,
        "ecc_signature": signature
    })

if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000
    )
