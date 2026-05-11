"""
Affine Cipher
Enkripsi: C = (aP + b) mod 26
Dekripsi: P = a^(-1)(C - b) mod 26
"""
from app.crypto.utils import char_to_num, num_to_char, normalize_text, gcd, mod_inverse


VALID_A_VALUES = [1, 3, 5, 7, 9, 11, 15, 17, 19, 21, 23, 25]


def validate(text, a, b):
    """Validasi input Affine Cipher."""
    errors = []
    if not text or not text.strip():
        errors.append("Teks tidak boleh kosong.")

    try:
        a = int(a)
    except (ValueError, TypeError):
        errors.append("Nilai a harus berupa angka integer.")
        return errors

    try:
        b = int(b)
    except (ValueError, TypeError):
        errors.append("Nilai b harus berupa angka integer.")
        return errors

    g = gcd(a, 26)
    if g != 1:
        errors.append(
            f"Tidak valid: nilai a={a} tidak relatif prima dengan 26. "
            f"gcd({a}, 26) = {g}. Nilai a yang valid: {', '.join(map(str, VALID_A_VALUES))}."
        )

    return errors


def process(text, a, b, mode='encrypt'):
    """
    Proses Affine Cipher.

    Args:
        text: Teks input
        a: Koefisien pengali
        b: Koefisien penjumlah
        mode: 'encrypt' atau 'decrypt'

    Returns:
        dict
    """
    errors = validate(text, a, b)
    if errors:
        return {"error": errors}

    a = int(a)
    b = int(b)
    normalized = normalize_text(text, keep_non_alpha=True)
    warnings = []

    non_alpha = [c for c in text if not c.isalpha() and c != ' ']
    if non_alpha:
        warnings.append(f"Karakter non-alfabet ({', '.join(set(non_alpha))}) dipertahankan tanpa perubahan.")

    a_inv = mod_inverse(a, 26)

    if mode == 'encrypt':
        formula = f"C = ({a} × P + {b}) mod 26"
    else:
        formula = f"P = {a_inv} × (C - {b}) mod 26  [a⁻¹ = {a_inv}]"

    steps = []
    output_chars = []

    for i, char in enumerate(normalized):
        if char.isalpha():
            p = char_to_num(char)

            if mode == 'encrypt':
                raw = a * p + b
                result = raw % 26
                formula_detail = f"({a} × {p} + {b}) mod 26 = {raw} mod 26 = {result}"
            else:
                raw = a_inv * (p - b)
                result = raw % 26
                formula_detail = f"{a_inv} × ({p} - {b}) mod 26 = {a_inv} × {p - b} mod 26 = {raw} mod 26 = {result}"

            out_char = num_to_char(result)
            output_chars.append(out_char)

            steps.append({
                "position": i + 1,
                "input_char": char,
                "input_value": p,
                "formula": formula_detail,
                "result_value": result,
                "output_char": out_char,
            })
        else:
            output_chars.append(char)
            steps.append({
                "position": i + 1,
                "input_char": char,
                "input_value": "-",
                "formula": "Bukan huruf, dipertahankan",
                "result_value": "-",
                "output_char": char,
            })

    output = ''.join(output_chars)

    extra = {
        "a": a,
        "b": b,
        "a_inverse": a_inv,
        "valid_a_values": VALID_A_VALUES,
    }

    return {
        "output": output,
        "normalized_input": normalized,
        "key_display": f"a = {a}, b = {b}" + (f", a⁻¹ = {a_inv}" if mode == 'decrypt' else ""),
        "steps": steps,
        "warnings": warnings,
        "formula": formula,
        "extra": extra,
    }
