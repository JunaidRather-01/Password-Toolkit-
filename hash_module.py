# hash_module.py

import hashlib
from passlib.hash import sha512_crypt

# SHA256 hashing
def generate_sha256(password):
    return hashlib.sha256(password.encode()).hexdigest()

# Linux-style SHA512 Shadow hashing
def generate_sha512_shadow(password):
    return sha512_crypt.hash(password)

# Verify password against Linux SHA512 Shadow hash
def verify_sha512_shadow(password, hash_value):
    return sha512_crypt.verify(password, hash_value)