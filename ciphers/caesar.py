def caesar_encrypt(text, shift):
    steps = []
    result = ""

    for ch in text:
        if ch.isalpha():
            base = ord('A') if ch.isupper() else ord('a')
            shifted = chr((ord(ch) - base + shift) % 26 + base)
            steps.append(f"{ch} → {shifted} (shift={shift})")
            result += shifted
        else:
            steps.append(f"{ch} (unchanged)")
            result += ch

    return steps, result
