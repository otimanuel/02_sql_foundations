import pytest
from src.utils import divide_numbers, average_list


def test_divide_by_zero() -> None:
    with pytest.raises(ValueError, match="Cannot divide by zero."):
        divide_numbers(10, 0)


def test_average_empty_list() -> None:
    with pytest.raises(ValueError, match="List cannot be empty."):
        average_list([])