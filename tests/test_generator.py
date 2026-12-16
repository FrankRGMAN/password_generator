from generator.password_generator import (
    generate_password,
    has_uppercase,
    has_number,
    has_symbol
)

import pytest


def test_password_length():
    password = generate_password(12)
    assert len(password) == 12


def test_password_is_string():
    password = generate_password(10)
    assert isinstance(password, str)


def test_has_uppercase():
    assert has_uppercase("Abc")


def test_has_number():
    assert has_number("abc1")


def test_has_symbol():
    assert has_symbol("abc!")


def test_generated_password_length_range():
    for length in range(4, 20):
        password = generate_password(length)
        assert len(password) == length


def test_generated_password_has_uppercase():
    password = generate_password(12)
    assert has_uppercase(password)


def test_generated_password_has_number():
    password = generate_password(12)
    assert has_number(password)


def test_generated_password_has_symbol():
    password = generate_password(12)
    assert has_symbol(password)


def test_invalid_length():
    with pytest.raises(ValueError):
        generate_password(3)
        
