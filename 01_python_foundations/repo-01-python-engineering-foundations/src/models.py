class StudentRecord:
    def __init__(self, name: str, score: int, passed: bool) -> None:
        if not name.strip():
            raise ValueError("Student name cannot be empty.")
        if score < 0 or score > 100:
            raise ValueError("Score must be between 0 and 100.")

        self.name = name
        self.score = score
        self.passed = passed

    def summary(self) -> str:
        return f"{self.name} scored {self.score} and passed: {self.passed}"

    def to_dict(self) -> dict[str, str | int | bool]:
        return {
            "name": self.name,
            "score": self.score,
            "passed": self.passed,
        }