"""
Hill Cipher
Enkripsi: C = K × P mod 26
Dekripsi: P = K⁻¹ × C mod 26
"""
from app.crypto.utils import (
    char_to_num, num_to_char, normalize_text, gcd,
    determinant_2x2, determinant_3x3,
    matrix_mod_inverse_2x2, matrix_mod_inverse_3x3,
    matrix_multiply_vector, format_matrix
)


def validate(text, matrix):
    """Validasi input Hill Cipher."""
    errors = []
    if not text or not text.strip():
        errors.append("Teks tidak boleh kosong.")
    if matrix is None:
        errors.append("Matriks kunci wajib diisi.")
        return errors

    n = len(matrix)
    if n not in (2, 3):
        errors.append("Matriks Hill harus berukuran 2×2 atau 3×3.")
        return errors

    for i, row in enumerate(matrix):
        if len(row) != n:
            errors.append(f"Baris {i+1} matriks harus memiliki {n} elemen.")
            return errors
        for j, val in enumerate(row):
            try:
                int(val)
            except (ValueError, TypeError):
                errors.append(f"Elemen matriks [{i+1}][{j+1}] harus berupa angka integer.")
                return errors

    int_matrix = [[int(val) for val in row] for row in matrix]
    if n == 2:
        det = determinant_2x2(int_matrix)
    else:
        det = determinant_3x3(int_matrix)

    det_mod = det % 26
    if gcd(det_mod, 26) != 1:
        errors.append(
            f"Matriks tidak memiliki invers modulo 26. "
            f"Determinan = {det} ≡ {det_mod} (mod 26), gcd({det_mod}, 26) = {gcd(det_mod, 26)} ≠ 1."
        )
    return errors


def process(text, matrix, mode='encrypt'):
    """Proses Hill Cipher."""
    if isinstance(matrix, list) and len(matrix) > 0:
        matrix = [[int(val) for val in row] for row in matrix]

    errors = validate(text, matrix)
    if errors:
        return {"error": errors}

    n = len(matrix)
    normalized = normalize_text(text, keep_non_alpha=False)
    warnings = []

    if sum(1 for c in text if not c.isalpha()) > 0:
        warnings.append("Karakter non-alfabet dihilangkan untuk proses Hill Cipher.")

    padding_added = 0
    if len(normalized) % n != 0:
        padding_added = n - (len(normalized) % n)
        normalized += 'X' * padding_added
        warnings.append(f"Ditambahkan {padding_added} padding 'X' agar panjang teks kelipatan {n}.")

    if mode == 'encrypt':
        formula = "C = K × P mod 26"
        work_matrix = matrix
    else:
        formula = "P = K⁻¹ × C mod 26"
        if n == 2:
            inv_matrix, err = matrix_mod_inverse_2x2(matrix)
        else:
            inv_matrix, err = matrix_mod_inverse_3x3(matrix)
        if err:
            return {"error": [err]}
        work_matrix = inv_matrix

    steps = []
    output_chars = []
    blocks = [normalized[i:i+n] for i in range(0, len(normalized), n)]

    for block_idx, block in enumerate(blocks):
        block_nums = [char_to_num(c) for c in block]
        result_nums = matrix_multiply_vector(work_matrix, block_nums)
        result_chars = [num_to_char(v) for v in result_nums]
        output_chars.extend(result_chars)

        calc_details = []
        for i in range(n):
            terms = [f"{work_matrix[i][j]}×{block_nums[j]}" for j in range(n)]
            raw_sum = sum(work_matrix[i][j] * block_nums[j] for j in range(n))
            calc_details.append({
                "row": i + 1,
                "expression": " + ".join(terms),
                "raw_sum": raw_sum,
                "mod_result": raw_sum % 26,
                "result_char": result_chars[i],
            })

        steps.append({
            "block_index": block_idx + 1,
            "block_chars": list(block),
            "block_nums": block_nums,
            "result_nums": result_nums,
            "result_chars": result_chars,
            "calculations": calc_details,
        })

    output = ''.join(output_chars)
    det = determinant_2x2(matrix) if n == 2 else determinant_3x3(matrix)

    extra = {
        "matrix": matrix,
        "matrix_size": f"{n}×{n}",
        "determinant": det,
        "determinant_mod26": det % 26,
        "padding_added": padding_added,
        "blocks": blocks,
    }
    if mode == 'decrypt':
        extra["inverse_matrix"] = work_matrix

    return {
        "output": output,
        "normalized_input": normalized,
        "key_display": f"Matriks {n}×{n}: {format_matrix(matrix)}",
        "steps": steps,
        "warnings": warnings,
        "formula": formula,
        "extra": extra,
    }
