import string
import random

sub_key = list(string.ascii_lowercase)
random.shuffle(sub_key)
mapping = dict(zip(string.ascii_lowercase, sub_key))

def mono_encrypt(text):
    steps = []
    result = ""

    for ch in text:
        if ch.lower() in mapping:
            enc = mapping[ch.lower()]
            steps.append(f"{ch} → {enc}")
            result += enc
        else:
            result += ch

    return steps, result
