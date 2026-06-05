from flask import Flask
from flask import request
from flask import jsonify
from flask import send_from_directory

from db import *
from auth import *
from crypto_utils import *

app = Flask(__name__)

init_db()

@app.route("/api/register", methods=["POST"])
def register():

    data = request.json

    username = data["username"]
    password = data["password"]

    hashed = hash_password(password)

    conn = get_db()
    cur = conn.cursor()

    try:

        cur.execute(
            "INSERT INTO users(username,password) VALUES (?,?)",
            (username, hashed)
        )

        conn.commit()

    except:
        return jsonify({
            "error": "user exists"
        }), 400

    return jsonify({
        "message": "registered"
    })

@app.route("/api/login", methods=["POST"])
def login():

    data = request.json

    conn = get_db()
    cur = conn.cursor()

    cur.execute(
        "SELECT * FROM users WHERE username=?",
        (data["username"],)
    )

    user = cur.fetchone()

    if not user:
        return jsonify({
            "error": "invalid credentials"
        }), 401

    if not verify_password(
        data["password"],
        user["password"]
    ):

        return jsonify({
            "error": "invalid credentials"
        }), 401

    token = generate_token(
        data["username"]
    )

    return jsonify({
        "token": token
    })

@app.route("/api/store_note", methods=["POST"])
def store_note():

    token = request.headers.get(
        "Authorization"
    )

    if not token:
        return jsonify({
            "error": "missing token"
        }), 401

    token = token.replace(
        "Bearer ",
        ""
    )

    user = verify_token(token)

    if not user:
        return jsonify({
            "error": "invalid token"
        }), 401

    data = request.json

    encrypted = encrypt_note(
        data["note"]
    )

    conn = get_db()
    cur = conn.cursor()

    cur.execute(
        """
        INSERT INTO notes(
            username,
            encrypted_note
        )
        VALUES (?,?)
        """,
        (
            user["username"],
            encrypted
        )
    )

    conn.commit()

    return jsonify({
        "encrypted_note": encrypted
    })

@app.route("/api/rsa_encrypt", methods=["POST"])
def rsa_api():

    data = request.json

    encrypted = rsa_encrypt(
        data["message"]
    )

    return jsonify({
        "ciphertext": encrypted
    })

@app.route("/api/ecc_sign", methods=["POST"])
def ecc_api():

    data = request.json

    signature = ecc_sign(
        data["message"]
    )

    return jsonify({
        "signature": signature
    })

@app.route("/")
def root():
    return jsonify({
        "status": "running"
    })

if __name__ == "__main__":

    app.run(
        host="0.0.0.0",
        port=5000
    )
