import pytest
from src.models import StudentRecord


def test_student_record_summary() -> None:
    student = StudentRecord("Emmanuel", 85, True)
    assert student.summary() == "Emmanuel scored 85 and passed: True"


def test_student_record_to_dict() -> None:
    student = StudentRecord("Emmanuel", 85, True)
    assert student.to_dict() == {
        "name": "Emmanuel",
        "score": 85,
        "passed": True,
    }


def test_student_record_empty_name() -> None:
    with pytest.raises(ValueError, match="Student name cannot be empty."):
        StudentRecord("", 85, True)


def test_student_record_invalid_score_low() -> None:
    with pytest.raises(ValueError, match="Score must be between 0 and 100."):
        StudentRecord("Emmanuel", -1, True)


def test_student_record_invalid_score_high() -> None:
    with pytest.raises(ValueError, match="Score must be between 0 and 100."):
        StudentRecord("Emmanuel", 101, True)