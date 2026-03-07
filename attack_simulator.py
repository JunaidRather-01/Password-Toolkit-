# attack_simulator.py
import itertools
import string
import time
from hash_module import generate_sha256

def dictionary_attack_sha256(hash_value, wordlist):
    start = time.time()
    for word in wordlist:
        if generate_sha256(word) == hash_value:
            end = time.time()
            return word, round(end - start, 2)
    return None, None

def brute_force_sha256(hash_value, max_length=4):
    chars = string.ascii_lowercase + string.digits
    start = time.time()
    for length in range(1, max_length + 1):
        for guess in itertools.product(chars, repeat=length):
            guess = ''.join(guess)
            if generate_sha256(guess) == hash_value:
                end = time.time()
                return guess, round(end - start, 2)
    return None, None