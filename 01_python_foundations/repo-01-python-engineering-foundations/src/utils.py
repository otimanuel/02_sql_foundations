from typing import Any

def add_numbers(a: float, b: float) -> float:
    return a + b

def reverse_text(text: str) -> str:
    return text[::-1]

def safe_int(value: Any) -> int | None:
    try:
        return int(value)
    except (TypeError, ValueError):
        return None