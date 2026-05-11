"""Unit tests untuk Affine Cipher."""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from app.crypto.affine import process, validate


def test_encrypt_affinecipher():
    result = process("AFFINECIPHER", 5, 8, "encrypt")
    assert "error" not in result
    assert result["output"] == "IHHWVCSWFRCP"


def test_decrypt_ihhwvcswfrcp():
    result = process("IHHWVCSWFRCP", 5, 8, "decrypt")
    assert "error" not in result
    assert result["output"] == "AFFINECIPHER"


def test_roundtrip():
    original = "KRIPTOGRAFI"
    encrypted = process(original, 7, 3, "encrypt")
    decrypted = process(encrypted["output"], 7, 3, "decrypt")
    assert decrypted["output"] == original


def test_invalid_a_not_coprime():
    errors = validate("HELLO", 2, 5)
    assert len(errors) > 0
    assert "relatif prima" in errors[0].lower() or "gcd" in errors[0].lower()


def test_invalid_a_13():
    errors = validate("HELLO", 13, 5)
    assert len(errors) > 0


def test_empty_text_error():
    errors = validate("", 5, 8)
    assert len(errors) > 0


def test_valid_a_values():
    valid = [1, 3, 5, 7, 9, 11, 15, 17, 19, 21, 23, 25]
    for a in valid:
        errors = validate("TEST", a, 0)
        assert len(errors) == 0, f"a={a} should be valid"


def test_steps_present():
    result = process("HI", 5, 8, "encrypt")
    assert len(result["steps"]) == 2


if __name__ == '__main__':
    import pytest
    pytest.main([__file__, '-v'])
