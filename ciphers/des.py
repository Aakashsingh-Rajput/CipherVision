def xor(a, b):
    return ''.join('0' if i == j else '1' for i, j in zip(a, b))

def feistel(right, subkey):
    return xor(right, subkey)

def des_encrypt(text, key):
    steps = []
    
    left = text[:len(text)//2]
    right = text[len(text)//2:]

    subkey = key[:len(right)]
    steps.append(f"Initial L={left}, R={right}")

    for round_no in range(1, 5):  
        new_right = xor(left, subkey)
        steps.append(f"Round {round_no}:")
        steps.append(f"  Feistel(L XOR key) = {new_right}")
        left, right = right, new_right

    result = left + right
    return steps, result
