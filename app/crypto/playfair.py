"""
Playfair Cipher
Menggunakan matriks 5×5 yang dibangun dari keyword.
I dan J digabung. Teks diproses dalam pasangan huruf (digraph).
"""
from app.crypto.utils import normalize_text


def validate(text, keyword):
    """Validasi input Playfair Cipher."""
    errors = []
    if not text or not text.strip():
        errors.append("Teks tidak boleh kosong.")
    if not keyword or not keyword.strip():
        errors.append("Keyword Playfair tidak boleh kosong.")
    elif not keyword.strip().isalpha():
        errors.append("Keyword hanya boleh berisi huruf alfabet.")
    return errors


def generate_matrix(keyword):
    """
    Generate matriks 5×5 dari keyword.
    I dan J digabung (J -> I).
    """
    keyword = keyword.upper().replace('J', 'I')
    seen = set()
    matrix_chars = []

    for c in keyword:
        if c not in seen and c.isalpha():
            seen.add(c)
            matrix_chars.append(c)

    alphabet = 'ABCDEFGHIKLMNOPQRSTUVWXYZ'  # No J
    for c in alphabet:
        if c not in seen:
            seen.add(c)
            matrix_chars.append(c)

    matrix = [matrix_chars[i:i+5] for i in range(0, 25, 5)]
    return matrix


def find_position(matrix, char):
    """Cari posisi (row, col) karakter di matriks."""
    for i in range(5):
        for j in range(5):
            if matrix[i][j] == char:
                return i, j
    return None, None


def prepare_pairs(text):
    """
    Siapkan pasangan huruf (digraph).
    - J diubah ke I
    - Jika pasangan sama, sisipkan X
    - Jika ganjil, tambahkan X
    """
    text = text.upper().replace('J', 'I')
    text = ''.join(c for c in text if c.isalpha())

    pairs = []
    i = 0
    while i < len(text):
        a = text[i]
        if i + 1 < len(text):
            b = text[i + 1]
            if a == b:
                pairs.append((a, 'X'))
                i += 1
            else:
                pairs.append((a, b))
                i += 2
        else:
            pairs.append((a, 'X'))
            i += 1

    return pairs


def encrypt_pair(matrix, a, b):
    """Enkripsi sepasang huruf."""
    r1, c1 = find_position(matrix, a)
    r2, c2 = find_position(matrix, b)

    if r1 == r2:  # Same row
        rule = "Baris sama → geser kanan"
        return matrix[r1][(c1 + 1) % 5], matrix[r2][(c2 + 1) % 5], rule
    elif c1 == c2:  # Same column
        rule = "Kolom sama → geser bawah"
        return matrix[(r1 + 1) % 5][c1], matrix[(r2 + 1) % 5][c2], rule
    else:  # Rectangle
        rule = "Persegi → tukar kolom"
        return matrix[r1][c2], matrix[r2][c1], rule


def decrypt_pair(matrix, a, b):
    """Dekripsi sepasang huruf."""
    r1, c1 = find_position(matrix, a)
    r2, c2 = find_position(matrix, b)

    if r1 == r2:  # Same row
        rule = "Baris sama → geser kiri"
        return matrix[r1][(c1 - 1) % 5], matrix[r2][(c2 - 1) % 5], rule
    elif c1 == c2:  # Same column
        rule = "Kolom sama → geser atas"
        return matrix[(r1 - 1) % 5][c1], matrix[(r2 - 1) % 5][c2], rule
    else:  # Rectangle
        rule = "Persegi → tukar kolom"
        return matrix[r1][c2], matrix[r2][c1], rule


def process(text, keyword, mode='encrypt'):
    """Proses Playfair Cipher."""
    errors = validate(text, keyword)
    if errors:
        return {"error": errors}

    keyword_clean = keyword.strip().upper()
    matrix = generate_matrix(keyword_clean)
    normalized = normalize_text(text, keep_non_alpha=False).replace('J', 'I')
    warnings = []

    if sum(1 for c in text if not c.isalpha()) > 0:
        warnings.append("Karakter non-alfabet dihilangkan untuk proses Playfair.")
    if 'J' in text.upper() or 'j' in text:
        warnings.append("Huruf J diubah menjadi I (standar Playfair).")

    pairs = prepare_pairs(normalized)

    if mode == 'encrypt':
        formula = "Playfair: baris sama → kanan, kolom sama → bawah, persegi → tukar kolom"
    else:
        formula = "Playfair: baris sama → kiri, kolom sama → atas, persegi → tukar kolom"

    steps = []
    output_chars = []

    for idx, (a, b) in enumerate(pairs):
        if mode == 'encrypt':
            out_a, out_b, rule = encrypt_pair(matrix, a, b)
        else:
            out_a, out_b, rule = decrypt_pair(matrix, a, b)

        output_chars.extend([out_a, out_b])

        r1, c1 = find_position(matrix, a)
        r2, c2 = find_position(matrix, b)

        steps.append({
            "pair_index": idx + 1,
            "input_pair": f"{a}{b}",
            "pos_a": f"({r1},{c1})",
            "pos_b": f"({r2},{c2})",
            "rule": rule,
            "output_pair": f"{out_a}{out_b}",
        })

    output = ''.join(output_chars)

    # Keyword normalization display
    kw_norm = keyword_clean.replace('J', 'I')
    seen = set()
    kw_unique = ''
    for c in kw_norm:
        if c not in seen and c.isalpha():
            seen.add(c)
            kw_unique += c

    extra = {
        "matrix": matrix,
        "keyword_normalized": kw_unique,
        "pairs": [(a, b) for a, b in pairs],
    }

    return {
        "output": output,
        "normalized_input": normalized,
        "key_display": f"Keyword = {keyword_clean}",
        "steps": steps,
        "warnings": warnings,
        "formula": formula,
        "extra": extra,
    }
