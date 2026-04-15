from src.utils import add_numbers, reverse_text, safe_int

def test_add_numbers() -> None:
    assert add_numbers(2, 3) == 5

def test_reverse_text() -> None:
    assert reverse_text("abc") == "cba"

def test_safe_int() -> None:
    assert safe_int("12") == 12
    assert safe_int("hello") is None