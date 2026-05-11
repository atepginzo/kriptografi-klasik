"""
Caesar Cipher
Enkripsi: C = (P + k) mod 26
Dekripsi: P = (C - k) mod 26
"""
from app.crypto.utils import char_to_num, num_to_char, normalize_text


def validate(text, shift):
    """Validasi input Caesar Cipher."""
    errors = []
    if not text or not text.strip():
        errors.append("Teks tidak boleh kosong.")
    if shift is None:
        errors.append("Shift (key) wajib diisi.")
    else:
        try:
            shift = int(shift)
            if shift < 1 or shift > 25:
                errors.append("Shift harus berupa angka antara 1 sampai 25.")
        except (ValueError, TypeError):
            errors.append("Shift harus berupa angka integer.")
    return errors


def process(text, shift, mode='encrypt'):
    """
    Proses Caesar Cipher.

    Args:
        text: Teks input
        shift: Nilai pergeseran (1-25)
        mode: 'encrypt' atau 'decrypt'

    Returns:
        dict dengan keys: output, normalized_input, key_display, steps, warnings, formula, extra
    """
    # Validasi
    errors = validate(text, shift)
    if errors:
        return {"error": errors}

    shift = int(shift)
    normalized = normalize_text(text, keep_non_alpha=True)
    warnings = []

    # Non-alpha characters warning
    non_alpha = [c for c in text if c.isalpha() is False and c != ' ']
    if non_alpha:
        warnings.append(f"Karakter non-alfabet ({', '.join(set(non_alpha))}) dipertahankan tanpa perubahan.")

    # Formula
    if mode == 'encrypt':
        formula = "C = (P + k) mod 26"
    else:
        formula = "P = (C - k) mod 26"

    # Process
    steps = []
    output_chars = []

    for i, char in enumerate(normalized):
        if char.isalpha():
            p = char_to_num(char)
            if mode == 'encrypt':
                result = (p + shift) % 26
                formula_detail = f"({p} + {shift}) mod 26 = {result}"
            else:
                result = (p - shift) % 26
                formula_detail = f"({p} - {shift}) mod 26 = {result}"

            out_char = num_to_char(result)
            # Preserve case
            if text[i] if i < len(text) else char:
                pass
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

    return {
        "output": output,
        "normalized_input": normalized,
        "key_display": f"Shift = {shift}",
        "steps": steps,
        "warnings": warnings,
        "formula": formula,
        "extra": {},
    }
