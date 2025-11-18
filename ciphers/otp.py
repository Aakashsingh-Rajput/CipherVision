import random

def otp_encrypt(text):
    steps = []
    key = ''.join(chr(random.randint(65, 90)) for _ in text)
    cipher = ""

    for t, k in zip(text.upper(), key):
        c = chr(((ord(t) - 65) ^ (ord(k) - 65)) + 65)
        cipher += c
        steps.append(f"{t} XOR {k} = {c}")

    return steps, cipher
