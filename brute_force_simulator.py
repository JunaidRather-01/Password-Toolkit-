import hashlib
import itertools
import string
import time


def sha256_hash(password):
    return hashlib.sha256(password.encode()).hexdigest()


def brute_force_attack(target_hash, max_length=4):
    chars = string.ascii_lowercase
    start_time = time.time()

    for length in range(1, max_length + 1):
        for guess in itertools.product(chars, repeat=length):
            guess = ''.join(guess)
            if sha256_hash(guess) == target_hash:
                end_time = time.time()
                return guess, end_time - start_time

    return None, None