import pytest
from src.utils import (
    append_file,
    load_csv,
    load_json,
    read_file,
    save_json,
    write_file,
    save_processed_records,
)


def test_write_and_read_file(tmp_path) -> None:
    file_path = tmp_path / "test_file.txt"
    write_file(str(file_path), "Hello")
    assert read_file(str(file_path)) == "Hello"


def test_append_file(tmp_path) -> None:
    file_path = tmp_path / "test_file.txt"
    write_file(str(file_path), "Hello")
    append_file(str(file_path), " World")
    assert read_file(str(file_path)) == "Hello World"


def test_read_file_empty_path() -> None:
    with pytest.raises(ValueError, match="File path cannot be empty."):
        read_file("")


def test_write_file_empty_path() -> None:
    with pytest.raises(ValueError, match="File path cannot be empty."):
        write_file("", "Hello")


def test_append_file_empty_path() -> None:
    with pytest.raises(ValueError, match="File path cannot be empty."):
        append_file("", "Hello")


def test_save_and_load_json(tmp_path) -> None:
    file_path = tmp_path / "student.json"
    data = {"name": "Emmanuel", "score": 85, "passed": True}
    save_json(str(file_path), data)
    assert load_json(str(file_path)) == data


def test_load_json_empty_path() -> None:
    with pytest.raises(ValueError, match="File path cannot be empty."):
        load_json("")


def test_save_json_empty_path() -> None:
    with pytest.raises(ValueError, match="File path cannot be empty."):
        save_json("", {"name": "Test"})


def test_load_csv(tmp_path) -> None:
    file_path = tmp_path / "students.csv"
    write_file(
        str(file_path),
        "name,score,passed\nEmmanuel,85,True\nAma,72,True\n"
    )
    result = load_csv(str(file_path))
    assert len(result) == 2
    assert result[0]["name"] == "Emmanuel"


def test_load_csv_empty_path() -> None:
    with pytest.raises(ValueError, match="File path cannot be empty."):
        load_csv("")
        
        
def test_save_processed_records(tmp_path) -> None:
    file_path = tmp_path / "processed.json"
    records = [
        {"name": "Emmanuel", "score": 85, "passed": True},
        {"name": "Ama", "score": 72, "passed": True},
    ]
    save_processed_records(str(file_path), records)
    loaded = load_json(str(file_path))
    assert loaded == records