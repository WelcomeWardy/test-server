import bcrypt
import jwt
import datetime

SECRET_FILE = "secrets/jwt.secret"

def load_secret():
    with open(SECRET_FILE, "r") as f:
        return f.read().strip()

def hash_password(password):
    return bcrypt.hashpw(
        password.encode(),
        bcrypt.gensalt()
    )

def verify_password(password, hashed):
    return bcrypt.checkpw(
        password.encode(),
        hashed
    )

def generate_token(username):

    payload = {
        "username": username,
        "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=2)
    }

    token = jwt.encode(
        payload,
        load_secret(),
        algorithm="HS256"
    )

    return token

def verify_token(token):

    try:
        data = jwt.decode(
            token,
            load_secret(),
            algorithms=["HS256"]
        )

        return data

    except:
        return None
