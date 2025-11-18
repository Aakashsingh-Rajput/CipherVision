import string

def generate_matrix(key):
    key = key.lower().replace("j", "i")
    matrix = []
    used = set()

    for ch in key:
        if ch not in used and ch in string.ascii_lowercase:
            matrix.append(ch)
            used.add(ch)

    for ch in string.ascii_lowercase:
        if ch != 'j' and ch not in used:
            matrix.append(ch)

    return [matrix[i:i+5] for i in range(0, 25, 5)]

def find_position(matrix, ch):
    for i in range(5):
        for j in range(5):
            if matrix[i][j] == ch:
                return i, j

def playfair_encrypt(text, key):
    steps = []
    text = text.lower().replace("j", "i")
    text = text.replace(" ", "")

    matrix = generate_matrix(key)
    steps.append(f"Matrix: {matrix}")

    pairs = []
    i = 0
    while i < len(text):
        a = text[i]
        b = text[i+1] if i+1 < len(text) else 'x'
        if a == b:
            b = 'x'
            i += 1
        else:
            i += 2
        pairs.append((a, b))

    cipher = ""

    for a, b in pairs:
        r1, c1 = find_position(matrix, a)
        r2, c2 = find_position(matrix, b)

        if r1 == r2:
            cipher += matrix[r1][(c1 + 1) % 5]
            cipher += matrix[r2][(c2 + 1) % 5]
            steps.append(f"{a}{b} → same row → shift right")
        
        elif c1 == c2:
            cipher += matrix[(r1 + 1) % 5][c1]
            cipher += matrix[(r2 + 1) % 5][c2]
            steps.append(f"{a}{b} → same column → shift down")

        else:
            cipher += matrix[r1][c2]
            cipher += matrix[r2][c1]
            steps.append(f"{a}{b} → rectangle swap")

    return steps, cipher
