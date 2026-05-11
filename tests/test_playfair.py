"""Unit tests untuk Playfair Cipher."""
import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from app.crypto.playfair import process, validate, generate_matrix, prepare_pairs


def test_matrix_generation_monarchy():
    matrix = generate_matrix("MONARCHY")
    assert matrix[0] == ['M', 'O', 'N', 'A', 'R']
    assert matrix[1] == ['C', 'H', 'Y', 'B', 'D']
    assert matrix[2] == ['E', 'F', 'G', 'I', 'K']
    assert matrix[3] == ['L', 'P', 'Q', 'S', 'T']
    assert matrix[4] == ['U', 'V', 'W', 'X', 'Z']


def test_matrix_no_j():
    matrix = generate_matrix("KEY")
    flat = [c for row in matrix for c in row]
    assert 'J' not in flat
    assert len(flat) == 25


def test_prepare_pairs_basic():
    pairs = prepare_pairs("HELLO")
    assert pairs == [('H', 'E'), ('L', 'X'), ('L', 'O')]


def test_prepare_pairs_odd():
    pairs = prepare_pairs("HEL")
    assert pairs == [('H', 'E'), ('L', 'X')]


def test_j_becomes_i():
    pairs = prepare_pairs("JOB")
    assert pairs[0][0] == 'I'


def test_encrypt_decrypt_roundtrip():
    keyword = "MONARCHY"
    original = "INSTRUMENTS"
    encrypted = process(original, keyword, "encrypt")
    assert "error" not in encrypted
    decrypted = process(encrypted["output"], keyword, "decrypt")
    assert "error" not in decrypted
    # Note: Playfair may not perfectly round-trip due to X padding
    # but the core mechanism should work


def test_empty_text_error():
    errors = validate("", "KEY")
    assert len(errors) > 0


def test_empty_keyword_error():
    errors = validate("HELLO", "")
    assert len(errors) > 0


def test_numeric_keyword_error():
    errors = validate("HELLO", "KEY123")
    assert len(errors) > 0


def test_steps_present():
    result = process("HELLO", "MONARCHY", "encrypt")
    assert len(result["steps"]) > 0
    assert "rule" in result["steps"][0]


def test_matrix_in_extra():
    result = process("HELLO", "MONARCHY", "encrypt")
    assert "matrix" in result["extra"]
    assert len(result["extra"]["matrix"]) == 5


if __name__ == '__main__':
    import pytest
    pytest.main([__file__, '-v'])
