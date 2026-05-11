"""
Vigenère Cipher
Enkripsi: C_i = (P_i + K_i) mod 26
Dekripsi: P_i = (C_i - K_i) mod 26
"""
from app.crypto.utils import char_to_num, num_to_char, normalize_text


def validate(text, keyword):
    """Validasi input Vigenère Cipher."""
    errors = []
    if not text or not text.strip():
        errors.append("Teks tidak boleh kosong.")
    if not keyword or not keyword.strip():
        errors.append("Keyword wajib diisi.")
    elif not keyword.strip().isalpha():
        errors.append("Keyword hanya boleh berisi huruf alfabet (tanpa angka atau simbol).")
    return errors


def process(text, keyword, mode='encrypt'):
    """
    Proses Vigenère Cipher.

    Args:
        text: Teks input
        keyword: Kata kunci alfabet
        mode: 'encrypt' atau 'decrypt'

    Returns:
        dict dengan keys: output, normalized_input, key_display, steps, warnings, formula, extra
    """
    errors = validate(text, keyword)
    if errors:
        return {"error": errors}

    keyword = keyword.strip().upper()
    normalized = normalize_text(text, keep_non_alpha=True)
    warnings = []

    non_alpha = [c for c in text if not c.isalpha() and c != ' ']
    if non_alpha:
        warnings.append(f"Karakter non-alfabet ({', '.join(set(non_alpha))}) dipertahankan tanpa perubahan.")

    if mode == 'encrypt':
        formula = "C_i = (P_i + K_i) mod 26"
    else:
        formula = "P_i = (C_i - K_i) mod 26"

    # Build key stream (only for alpha characters)
    alpha_only = ''.join(c for c in normalized if c.isalpha())
    key_stream = ''
    for i in range(len(alpha_only)):
        key_stream += keyword[i % len(keyword)]

    steps = []
    output_chars = []
    key_index = 0

    for i, char in enumerate(normalized):
        if char.isalpha():
            p = char_to_num(char)
            k = char_to_num(key_stream[key_index])
            key_char = key_stream[key_index]

            if mode == 'encrypt':
                result = (p + k) % 26
                formula_detail = f"({p} + {k}) mod 26 = {result}"
            else:
                result = (p - k) % 26
                formula_detail = f"({p} - {k}) mod 26 = {result}"

            out_char = num_to_char(result)
            output_chars.append(out_char)

            steps.append({
                "position": key_index + 1,
                "input_char": char,
                "key_char": key_char,
                "input_value": p,
                "key_value": k,
                "formula": formula_detail,
                "result_value": result,
                "output_char": out_char,
            })
            key_index += 1
        else:
            output_chars.append(char)

    output = ''.join(output_chars)

    # Key stream display
    key_stream_display = {
        "input": alpha_only,
        "key": key_stream,
        "output": ''.join(c for c in output if c.isalpha()),
    }

    return {
        "output": output,
        "normalized_input": normalized,
        "key_display": f"Keyword = {keyword}",
        "steps": steps,
        "warnings": warnings,
        "formula": formula,
        "extra": {"key_stream": key_stream_display},
    }
