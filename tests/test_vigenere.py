"""Unit tests untuk Vigenère Cipher."""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from app.crypto.vigenere import process, validate


def test_encrypt_attackatdawn():
    result = process("ATTACKATDAWN", "LEMON", "encrypt")
    assert "error" not in result
    assert result["output"] == "LXFOPVEFRNHR"


def test_decrypt_lxfopvefrnhr():
    result = process("LXFOPVEFRNHR", "LEMON", "decrypt")
    assert "error" not in result
    assert result["output"] == "ATTACKATDAWN"


def test_roundtrip():
    original = "KRIPTOGRAFI"
    keyword = "SECRET"
    encrypted = process(original, keyword, "encrypt")
    decrypted = process(encrypted["output"], keyword, "decrypt")
    assert decrypted["output"] == original


def test_lowercase_input():
    result = process("attackatdawn", "lemon", "encrypt")
    assert result["output"] == "LXFOPVEFRNHR"


def test_empty_text_error():
    errors = validate("", "KEY")
    assert len(errors) > 0


def test_empty_keyword_error():
    errors = validate("HELLO", "")
    assert len(errors) > 0


def test_numeric_keyword_error():
    errors = validate("HELLO", "KEY123")
    assert len(errors) > 0


def test_key_stream():
    result = process("ATTACKATDAWN", "LEMON", "encrypt")
    ks = result["extra"]["key_stream"]
    assert ks["key"] == "LEMONLEMONLE"


def test_steps_present():
    result = process("HI", "KEY", "encrypt")
    assert len(result["steps"]) == 2


if __name__ == '__main__':
    import pytest
    pytest.main([__file__, '-v'])
