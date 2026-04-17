import csv
import json
from typing import Any


def add_numbers(a: float, b: float) -> float:
    return a + b


def subtract_numbers(a: float, b: float) -> float:
    return a - b


def multiply_numbers(a: float, b: float) -> float:
    return a * b


def divide_numbers(a: float, b: float) -> float:
    if b == 0:
        raise ValueError("Cannot divide by zero.")
    return a / b


def reverse_text(text: str) -> str:
    return text[::-1]


def safe_int(value: Any) -> int | None:
    if value is None:
        return None
    try:
        return int(value)
    except (TypeError, ValueError):
        return None


def is_even(number: int) -> bool:
    return number % 2 == 0


def get_largest(numbers: list[float]) -> float:
    if not numbers:
        raise ValueError("List cannot be empty.")
    return max(numbers)


def count_vowels(text: str) -> int:
    if not isinstance(text, str):
        raise TypeError("Input must be a string.")
    vowels = "aeiou"
    return sum(1 for char in text.lower() if char in vowels)


def remove_duplicates(items: list[Any]) -> list[Any]:
    return list(dict.fromkeys(items))


def word_count(text: str) -> int:
    return len(text.split())


def sum_list(numbers: list[float]) -> float:
    return sum(numbers)


def average_list(numbers: list[float]) -> float:
    if not numbers:
        raise ValueError("List cannot be empty.")
    return sum(numbers) / len(numbers)


def read_file(filepath: str) -> str:
    if not filepath:
        raise ValueError("File path cannot be empty.")
    with open(filepath, "r", encoding="utf-8") as file:
        return file.read()


def write_file(filepath: str, content: str) -> None:
    if not filepath:
        raise ValueError("File path cannot be empty.")
    with open(filepath, "w", encoding="utf-8") as file:
        file.write(content)


def append_file(filepath: str, content: str) -> None:
    if not filepath:
        raise ValueError("File path cannot be empty.")
    with open(filepath, "a", encoding="utf-8") as file:
        file.write(content)


def student_summary(student_dict: dict[str, Any]) -> str:
    required_keys = {"name", "score", "passed"}
    if not required_keys.issubset(student_dict.keys()):
        raise ValueError("Student dictionary must contain name, score, and passed.")
    return (
        f"{student_dict['name']} scored {student_dict['score']} "
        f"and passed: {student_dict['passed']}"
    )


def get_dictionary_keys(data: dict[Any, Any]) -> list[Any]:
    return list(data.keys())


def get_dictionary_values(data: dict[Any, Any]) -> list[Any]:
    return list(data.values())


def merge_dictionaries(dict1: dict[Any, Any], dict2: dict[Any, Any]) -> dict[Any, Any]:
    return dict1 | dict2


def load_json(filepath: str) -> dict[str, Any]:
    if not filepath:
        raise ValueError("File path cannot be empty.")
    with open(filepath, "r", encoding="utf-8") as file:
        return json.load(file)


def save_json(filepath: str, data: dict[str, Any]) -> None:
    if not filepath:
        raise ValueError("File path cannot be empty.")
    with open(filepath, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=2)


def format_student_output(student_data: dict[str, Any]) -> str:
    required_keys = {"name", "score", "passed"}
    if not required_keys.issubset(student_data.keys()):
        raise ValueError("Student dictionary must contain name, score, and passed.")
    return (
        f"Student Report\n"
        f"Name: {student_data['name']}\n"
        f"Score: {student_data['score']}\n"
        f"Passed: {student_data['passed']}"
    )


def load_csv(filepath: str) -> list[dict[str, str]]:
    if not filepath:
        raise ValueError("File path cannot be empty.")
    with open(filepath, "r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        return list(reader)


def validate_student_record(record: dict[str, Any]) -> bool:
    required_keys = {"name", "score", "passed"}
    if not required_keys.issubset(record.keys()):
        return False

    if not str(record["name"]).strip():
        return False

    try:
        score = int(record["score"])
    except (TypeError, ValueError):
        return False

    if score < 0 or score > 100:
        return False

    passed_value = str(record["passed"]).strip().lower()
    if passed_value not in {"true", "false"}:
        return False

    return True


def parse_student_record(record: dict[str, Any]) -> dict[str, Any]:
    if not validate_student_record(record):
        raise ValueError("Invalid student record.")

    return {
        "name": str(record["name"]).strip(),
        "score": int(record["score"]),
        "passed": str(record["passed"]).strip().lower() == "true",
    }


def process_student_records(records: list[dict[str, Any]]) -> list[dict[str, Any]]:
    processed_records = []
    for record in records:
        if validate_student_record(record):
            processed_records.append(parse_student_record(record))
    return processed_records


def save_processed_records(filepath: str, records: list[dict[str, Any]]) -> None:
    if not filepath:
        raise ValueError("File path cannot be empty.")
    with open(filepath, "w", encoding="utf-8") as file:
        json.dump(records, file, indent=2)