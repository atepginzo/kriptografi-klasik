"""Unit tests untuk Hill Cipher."""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from app.crypto.hill import process, validate


def test_encrypt_2x2():
    matrix = [[3, 3], [2, 5]]
    result = process("HELP", matrix, "encrypt")
    assert "error" not in result
    assert len(result["output"]) == 4


def test_decrypt_2x2_roundtrip():
    matrix = [[3, 3], [2, 5]]
    original = "HELP"
    encrypted = process(original, matrix, "encrypt")
    decrypted = process(encrypted["output"], matrix, "decrypt")
    assert decrypted["output"] == original


def test_padding():
    matrix = [[3, 3], [2, 5]]
    result = process("HEL", matrix, "encrypt")
    assert "error" not in result
    assert len(result["output"]) == 4  # Padded to 4
    assert "padding" in ' '.join(result["warnings"]).lower()


def test_3x3_roundtrip():
    matrix = [[6, 24, 1], [13, 16, 10], [20, 17, 15]]
    original = "ACT"
    encrypted = process(original, matrix, "encrypt")
    decrypted = process(encrypted["output"], matrix, "decrypt")
    assert decrypted["output"] == original


def test_invalid_matrix_not_invertible():
    matrix = [[2, 4], [6, 8]]
    errors = validate("HELLO", matrix)
    assert len(errors) > 0


def test_empty_text():
    matrix = [[3, 3], [2, 5]]
    errors = validate("", matrix)
    assert len(errors) > 0


def test_steps_present():
    matrix = [[3, 3], [2, 5]]
    result = process("HELP", matrix, "encrypt")
    assert len(result["steps"]) == 2  # 2 blocks of 2


if __name__ == '__main__':
    import pytest
    pytest.main([__file__, '-v'])
