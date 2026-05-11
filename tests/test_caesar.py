"""Unit tests untuk Caesar Cipher."""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from app.crypto.caesar import process, validate


def test_encrypt_hello():
    result = process("HELLO", 3, "encrypt")
    assert "error" not in result
    assert result["output"] == "KHOOR"


def test_decrypt_khoor():
    result = process("KHOOR", 3, "decrypt")
    assert "error" not in result
    assert result["output"] == "HELLO"


def test_roundtrip():
    original = "KRIPTOGRAFI"
    encrypted = process(original, 7, "encrypt")
    decrypted = process(encrypted["output"], 7, "decrypt")
    assert decrypted["output"] == original


def test_shift_25():
    result = process("A", 25, "encrypt")
    assert result["output"] == "Z"


def test_shift_1():
    result = process("Z", 1, "encrypt")
    assert result["output"] == "A"


def test_with_spaces():
    result = process("HELLO WORLD", 3, "encrypt")
    assert result["output"] == "KHOOR ZRUOG"


def test_empty_text_error():
    errors = validate("", 3)
    assert len(errors) > 0


def test_invalid_shift_zero():
    errors = validate("HELLO", 0)
    assert len(errors) > 0


def test_invalid_shift_26():
    errors = validate("HELLO", 26)
    assert len(errors) > 0


def test_invalid_shift_string():
    errors = validate("HELLO", "abc")
    assert len(errors) > 0


def test_steps_present():
    result = process("HI", 3, "encrypt")
    assert len(result["steps"]) == 2
    assert result["steps"][0]["input_char"] == "H"
    assert result["steps"][0]["output_char"] == "K"


if __name__ == '__main__':
    import pytest
    pytest.main([__file__, '-v'])
