-- 1. Show all students
SELECT * FROM students;

-- 2. Show only students who passed
SELECT * FROM students
WHERE passed = TRUE;

-- 3. Show students ordered by highest score
SELECT * FROM students
ORDER BY score DESC;

-- 4. Count total students
SELECT COUNT(*) AS total_students
FROM students;

-- 5. Average student score
SELECT AVG(score) AS average_score
FROM students;

-- 6. Join students with their courses
SELECT s.name, c.course_name
FROM enrollments e
JOIN students s ON e.student_id = s.student_id
JOIN courses c ON e.course_id = c.course_id;