def vigenere_encrypt(text, key):
    steps = []
    text = text.lower()
    key = key.lower()

    cipher = ""
    key_index = 0

    for ch in text:
        if ch.isalpha():
            shift = ord(key[key_index % len(key)]) - 97
            enc = chr(((ord(ch) - 97 + shift) % 26) + 97)
            steps.append(f"{ch} + {key[key_index % len(key)]} → {enc}")
            cipher += enc
            key_index += 1
        else:
            cipher += ch

    return steps, cipher
