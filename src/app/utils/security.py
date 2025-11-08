import bcrypt

def hash_password(password:str) -> str:
    """Hashes a given string using bcrypt and returns the hash"""
    return bcrypt.hashpw(password.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")

def verify_password(plain:str, hashed:str) -> bool:
    """Hashes the plain then return a verification"""
    return bcrypt.checkpw(plain.encode("utf-8"), hashed.encode("utf-8"))

