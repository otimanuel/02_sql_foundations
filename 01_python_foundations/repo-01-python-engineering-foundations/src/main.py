import logging
from models import StudentRecord
from utils import (
    add_numbers,
    average_list,
    count_vowels,
    divide_numbers,
    format_student_output,
    get_dictionary_keys,
    get_dictionary_values,
    is_even,
    load_csv,
    load_json,
    merge_dictionaries,
    multiply_numbers,
    process_student_records,
    read_file,
    remove_duplicates,
    reverse_text,
    safe_int,
    save_json,
    subtract_numbers,
    save_processed_records,
)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)


def run_core_examples() -> None:
    print("Add:", add_numbers(5, 3))
    print("Subtract:", subtract_numbers(10, 4))
    print("Multiply:", multiply_numbers(6, 7))
    print("Divide:", divide_numbers(20, 5))
    print("Reverse:", reverse_text("Emmanuel"))
    print("Safe int:", safe_int("42"))
    print("Safe int fail:", safe_int("hello"))
    print("Is even:", is_even(10))
    print("Count vowels:", count_vowels("Accelerated engineering"))
    print("Remove duplicates:", remove_duplicates([1, 2, 2, 3, 3, 4]))
    print("Average list:", average_list([10, 20, 30, 40]))


def run_student_examples() -> None:
    student = StudentRecord("Emmanuel", 85, True)
    student_data = student.to_dict()

    print("\nStudent summary:", student.summary())
    print("Student dictionary:", student_data)
    print("Dictionary keys:", get_dictionary_keys(student_data))
    print("Dictionary values:", get_dictionary_values(student_data))

    extra_data = {"track": "engineering", "level": "foundation"}
    print("Merged dictionaries:", merge_dictionaries(student_data, extra_data))


def run_file_examples() -> None:
    file_content = read_file("data/sample.txt")
    print("\nText file content:")
    print(file_content)

    student_json = load_json("data/sample_student.json")
    print("\nJSON file content:")
    print(student_json)

    print("\nFormatted student output:")
    print(format_student_output(student_json))

    save_json("data/output_student.json", student_json)


def run_csv_examples() -> None:
    student_records = load_csv("data/students.csv")
    processed_records = process_student_records(student_records)

    print("\nCSV student records:")
    for record in processed_records:
        print(record)

    save_processed_records("data/processed_students.json", processed_records)
    print("\nProcessed student records saved to data/processed_students.json")


def main() -> None:
    logging.info("Starting Day 6 main script")

    print("=== Core Examples ===")
    run_core_examples()

    print("\n=== Student Examples ===")
    run_student_examples()

    print("\n=== File Examples ===")
    run_file_examples()

    print("\n=== CSV Examples ===")
    run_csv_examples()

    logging.info("Finished Day 6 main script successfully")


if __name__ == "__main__":
    main()