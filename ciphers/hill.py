import numpy as np

key_matrix = np.array([[3, 3],
                       [2, 5]])

def hill_encrypt(text):
    steps = []
    text = text.lower().replace(" ", "")

    if len(text) % 2 != 0:
        text += 'x'

    cipher = ""

    for i in range(0, len(text), 2):
        pair = text[i:i+2]
        vec = np.array([[ord(pair[0]) - 97], [ord(pair[1]) - 97]])
        result = np.dot(key_matrix, vec) % 26

        encrypted_pair = chr(result[0][0] + 97) + chr(result[1][0] + 97)
        cipher += encrypted_pair

        steps.append(f"{pair} → {encrypted_pair} using matrix {key_matrix}")

    return steps, cipher
