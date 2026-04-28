CREATE TABLE students (
    student_id INTEGER PRIMARY KEY,
    name TEXT NOT NULL,
    score INTEGER NOT NULL,
    passed BOOLEAN NOT NULL
);

CREATE TABLE courses (
    course_id INTEGER PRIMARY KEY,
    course_name TEXT NOT NULL
);

CREATE TABLE enrollments (
    enrollment_id INTEGER PRIMARY KEY,
    student_id INTEGER NOT NULL,
    course_id INTEGER NOT NULL,
    FOREIGN KEY (student_id) REFERENCES students(student_id),
    FOREIGN KEY (course_id) REFERENCES courses(course_id)
);

INSERT INTO students (student_id, name, score, passed) VALUES
(1, 'Emmanuel', 85, TRUE),
(2, 'Ama', 72, TRUE),
(3, 'Kojo', 48, FALSE),
(4, 'Akosua', 91, TRUE),
(5, 'Yaw', 65, TRUE);

INSERT INTO courses (course_id, course_name) VALUES
(1, 'Python Engineering'),
(2, 'SQL Foundations'),
(3, 'Cloud Basics');

INSERT INTO enrollments (enrollment_id, student_id, course_id) VALUES
(1, 1, 1),
(2, 1, 2),
(3, 2, 2),
(4, 3, 1),
(5, 4, 3),
(6, 5, 1);