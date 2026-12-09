import pytest

from app import apply_discount


def test_valid_discount():
    assert apply_discount(100.0, 15.0) == 85.0

def test_invalid_discount():
    with pytest.raises(ValueError):
        apply_discount(100.0, 120.0)
