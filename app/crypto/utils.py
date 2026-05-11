"""
Utility functions untuk operasi kriptografi klasik.
Semua cipher berbasis alfabet A-Z (A=0, B=1, ..., Z=25) dengan modulo 26.
"""


def char_to_num(c):
    """Konversi karakter ke angka (A=0, B=1, ..., Z=25)."""
    return ord(c.upper()) - ord('A')


def num_to_char(n):
    """Konversi angka ke karakter huruf besar (0=A, 1=B, ..., 25=Z)."""
    return chr((n % 26) + ord('A'))


def normalize_text(text, keep_non_alpha=False):
    """
    Normalisasi teks ke uppercase.
    Jika keep_non_alpha=False, hanya huruf alfabet yang dipertahankan.
    Jika keep_non_alpha=True, karakter non-alfabet dipertahankan apa adanya.
    """
    text = text.upper()
    if keep_non_alpha:
        return text
    return ''.join(c for c in text if c.isalpha())


def gcd(a, b):
    """Hitung Greatest Common Divisor menggunakan algoritma Euclid."""
    a, b = abs(a), abs(b)
    while b:
        a, b = b, a % b
    return a


def mod_inverse(a, m):
    """
    Hitung invers modular a^(-1) mod m menggunakan Extended Euclidean Algorithm.
    Mengembalikan None jika invers tidak ada (gcd(a, m) != 1).
    """
    if gcd(a, m) != 1:
        return None
    # Extended Euclidean Algorithm
    g, x, _ = extended_gcd(a, m)
    if g != 1:
        return None
    return x % m


def extended_gcd(a, b):
    """Extended Euclidean Algorithm. Returns (gcd, x, y) where ax + by = gcd."""
    if a == 0:
        return b, 0, 1
    g, x, y = extended_gcd(b % a, a)
    return g, y - (b // a) * x, x


def determinant_2x2(matrix):
    """Hitung determinan matriks 2x2."""
    return matrix[0][0] * matrix[1][1] - matrix[0][1] * matrix[1][0]


def determinant_3x3(matrix):
    """Hitung determinan matriks 3x3 menggunakan ekspansi kofaktor."""
    a = matrix[0][0]
    b = matrix[0][1]
    c = matrix[0][2]
    d = matrix[1][0]
    e = matrix[1][1]
    f = matrix[1][2]
    g = matrix[2][0]
    h = matrix[2][1]
    i = matrix[2][2]
    return a * (e * i - f * h) - b * (d * i - f * g) + c * (d * h - e * g)


def matrix_mod_inverse_2x2(matrix, mod=26):
    """
    Hitung invers matriks 2x2 modulo mod.
    Mengembalikan (inverse_matrix, steps) atau (None, error_msg).
    """
    det = determinant_2x2(matrix)
    det_mod = det % mod

    if gcd(det_mod, mod) != 1:
        return None, f"Determinan = {det} ≡ {det_mod} (mod {mod}), gcd({det_mod}, {mod}) ≠ 1. Matriks tidak invertible."

    det_inv = mod_inverse(det_mod, mod)

    # Adjugate matrix for 2x2: [[d, -b], [-c, a]]
    adj = [
        [matrix[1][1], -matrix[0][1]],
        [-matrix[1][0], matrix[0][0]]
    ]

    # Multiply by det_inv mod 26
    inverse = []
    for row in adj:
        inverse.append([(det_inv * val) % mod for val in row])

    return inverse, None


def matrix_mod_inverse_3x3(matrix, mod=26):
    """
    Hitung invers matriks 3x3 modulo mod.
    Mengembalikan (inverse_matrix, error_msg).
    """
    det = determinant_3x3(matrix)
    det_mod = det % mod

    if gcd(det_mod, mod) != 1:
        return None, f"Determinan = {det} ≡ {det_mod} (mod {mod}), gcd({det_mod}, {mod}) ≠ 1. Matriks tidak invertible."

    det_inv = mod_inverse(det_mod, mod)

    # Cofactor matrix
    cofactors = []
    for i in range(3):
        row = []
        for j in range(3):
            minor = []
            for mi in range(3):
                if mi == i:
                    continue
                minor_row = []
                for mj in range(3):
                    if mj == j:
                        continue
                    minor_row.append(matrix[mi][mj])
                minor.append(minor_row)
            cofactor = ((-1) ** (i + j)) * determinant_2x2(minor)
            row.append(cofactor)
        cofactors.append(row)

    # Transpose to get adjugate
    adjugate = [[cofactors[j][i] for j in range(3)] for i in range(3)]

    # Multiply by det_inv mod 26
    inverse = []
    for row in adjugate:
        inverse.append([(det_inv * val) % mod for val in row])

    return inverse, None


def matrix_multiply_vector(matrix, vector, mod=26):
    """Kalikan matriks dengan vektor, modulo mod."""
    result = []
    for row in matrix:
        val = sum(row[j] * vector[j] for j in range(len(vector)))
        result.append(val % mod)
    return result


def format_matrix(matrix):
    """Format matriks untuk ditampilkan."""
    rows = []
    for row in matrix:
        rows.append('[' + ', '.join(str(v) for v in row) + ']')
    return '[' + ', '.join(rows) + ']'
