import pytest
from src.utils import (
    add_numbers,
    subtract_numbers,
    multiply_numbers,
    divide_numbers,
    reverse_text,
    safe_int,
    is_even,
    count_vowels,
    remove_duplicates,
    average_list,
    student_summary,
    get_dictionary_keys,
    get_dictionary_values,
    merge_dictionaries,
    parse_student_record,
    process_student_records,
    validate_student_record,
)


def test_add_numbers() -> None:
    assert add_numbers(2, 3) == 5


def test_subtract_numbers() -> None:
    assert subtract_numbers(10, 4) == 6


def test_multiply_numbers() -> None:
    assert multiply_numbers(3, 5) == 15


def test_divide_numbers() -> None:
    assert divide_numbers(10, 2) == 5


def test_reverse_text() -> None:
    assert reverse_text("abc") == "cba"


def test_safe_int() -> None:
    assert safe_int("12") == 12
    assert safe_int("hello") is None
    assert safe_int(None) is None


def test_is_even() -> None:
    assert is_even(4) is True
    assert is_even(5) is False


def test_count_vowels() -> None:
    assert count_vowels("hello") == 2


def test_count_vowels_invalid_type() -> None:
    with pytest.raises(TypeError, match="Input must be a string."):
        count_vowels(123)


def test_remove_duplicates() -> None:
    assert remove_duplicates([1, 2, 2, 3]) == [1, 2, 3]


def test_average_list() -> None:
    assert average_list([10, 20, 30]) == 20


def test_student_summary() -> None:
    student = {"name": "Emmanuel", "score": 85, "passed": True}
    assert student_summary(student) == "Emmanuel scored 85 and passed: True"


def test_student_summary_missing_keys() -> None:
    with pytest.raises(ValueError, match="Student dictionary must contain name, score, and passed."):
        student_summary({"name": "Emmanuel"})


def test_get_dictionary_keys() -> None:
    data = {"a": 1, "b": 2}
    assert get_dictionary_keys(data) == ["a", "b"]


def test_get_dictionary_values() -> None:
    data = {"a": 1, "b": 2}
    assert get_dictionary_values(data) == [1, 2]


def test_merge_dictionaries() -> None:
    dict1 = {"a": 1}
    dict2 = {"b": 2}
    assert merge_dictionaries(dict1, dict2) == {"a": 1, "b": 2}

def test_validate_student_record_valid() -> None:
    record = {"name": "Emmanuel", "score": "85", "passed": "True"}
    assert validate_student_record(record) is True


def test_validate_student_record_invalid_score() -> None:
    record = {"name": "Emmanuel", "score": "abc", "passed": "True"}
    assert validate_student_record(record) is False


def test_parse_student_record() -> None:
    record = {"name": "Emmanuel", "score": "85", "passed": "True"}
    parsed = parse_student_record(record)
    assert parsed == {"name": "Emmanuel", "score": 85, "passed": True}


def test_parse_student_record_invalid() -> None:
    with pytest.raises(ValueError, match="Invalid student record."):
        parse_student_record({"name": "", "score": "85", "passed": "True"})


def test_process_student_records() -> None:
    records = [
        {"name": "Emmanuel", "score": "85", "passed": "True"},
        {"name": "", "score": "90", "passed": "True"},
        {"name": "Ama", "score": "72", "passed": "True"},
    ]
    processed = process_student_records(records)
    assert len(processed) == 2
    assert processed[0]["name"] == "Emmanuel"
    assert processed[1]["name"] == "Ama"