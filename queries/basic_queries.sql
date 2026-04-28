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

-- 1. Show all students
SELECT * FROM students;

-- 2. Show students who passed
SELECT name, score
FROM students
WHERE passed = TRUE;

-- 3. Show students ordered by highest score
SELECT name, score
FROM students
ORDER BY score DESC;

-- 4. Count total students
SELECT COUNT(*) AS total_students
FROM students;

-- 5. Average student score
SELECT AVG(score) AS average_score
FROM students;

-- 6. Count how many students passed
SELECT COUNT(*) AS passed_students
FROM students
WHERE passed = TRUE;

-- 7. Show students with score above 70
SELECT name, score
FROM students
WHERE score > 70;

-- 8. Join students with their courses
SELECT s.name, c.course_name
FROM enrollments e
JOIN students s ON e.student_id = s.student_id
JOIN courses c ON e.course_id = c.course_id;

-- 9. Count students per course
SELECT c.course_name, COUNT(*) AS student_count
FROM enrollments e
JOIN courses c ON e.course_id = c.course_id
GROUP BY c.course_name;

-- 10. Show average score of students enrolled in each course
SELECT c.course_name, AVG(s.score) AS avg_score
FROM enrollments e
JOIN students s ON e.student_id = s.student_id
JOIN courses c ON e.course_id = c.course_id
GROUP BY c.course_name;

-- 11. Label students by performance band
SELECT
    name,
    score,
    CASE
        WHEN score >= 85 THEN 'Excellent'
        WHEN score >= 70 THEN 'Good'
        WHEN score >= 50 THEN 'Average'
        ELSE 'Needs Improvement'
    END AS performance_band
FROM students;

-- 12. Count students by pass status
SELECT
    passed,
    COUNT(*) AS student_count
FROM students
GROUP BY passed;

-- 13. Show only courses with more than 1 student
SELECT
    c.course_name,
    COUNT(*) AS student_count
FROM enrollments e
JOIN courses c ON e.course_id = c.course_id
GROUP BY c.course_name
HAVING COUNT(*) > 1;

-- 14. Highest scoring student
SELECT
    name,
    score
FROM students
ORDER BY score DESC
LIMIT 1;

-- 15. Lowest scoring student
SELECT
    name,
    score
FROM students
ORDER BY score ASC
LIMIT 1;

-- 16. Students above average score
SELECT name, score
FROM students
WHERE score > (
    SELECT AVG(score)
    FROM students
);

-- 17. Course enrollment counts using a CTE
WITH course_counts AS (
    SELECT
        c.course_name,
        COUNT(*) AS student_count
    FROM enrollments e
    JOIN courses c ON e.course_id = c.course_id
    GROUP BY c.course_name
)
SELECT *
FROM course_counts
ORDER BY student_count DESC;

-- 18. Students with number of enrolled courses
SELECT
    s.name,
    COUNT(e.course_id) AS enrolled_courses
FROM students s
LEFT JOIN enrollments e ON s.student_id = e.student_id
GROUP BY s.name
ORDER BY enrolled_courses DESC;

-- 19. Course names with average student score above 70
SELECT
    c.course_name,
    AVG(s.score) AS avg_score
FROM enrollments e
JOIN students s ON e.student_id = s.student_id
JOIN courses c ON e.course_id = c.course_id
GROUP BY c.course_name
HAVING AVG(s.score) > 70;

-- 20. Passed students by course
SELECT
    c.course_name,
    COUNT(*) AS passed_students
FROM enrollments e
JOIN students s ON e.student_id = s.student_id
JOIN courses c ON e.course_id = c.course_id
WHERE s.passed = TRUE
GROUP BY c.course_name;

-- 21. Rank students by score using ROW_NUMBER
SELECT
    ROW_NUMBER() OVER (ORDER BY score DESC) AS rank_position,
    name,
    score
FROM students;

-- 22. Show pass rate as a percentage
SELECT
    ROUND(
        (SUM(CASE WHEN passed = TRUE THEN 1 ELSE 0 END) * 100.0) / COUNT(*),
        2
    ) AS pass_rate_percentage
FROM students;

-- 23. Show course enrollment with average score and passed count
SELECT
    c.course_name,
    COUNT(*) AS total_enrollments,
    AVG(s.score) AS avg_score,
    SUM(CASE WHEN s.passed = TRUE THEN 1 ELSE 0 END) AS passed_count
FROM enrollments e
JOIN students s ON e.student_id = s.student_id
JOIN courses c ON e.course_id = c.course_id
GROUP BY c.course_name;

-- 24. Students enrolled in more than one course
SELECT
    s.name,
    COUNT(e.course_id) AS enrolled_courses
FROM students s
JOIN enrollments e ON s.student_id = e.student_id
GROUP BY s.name
HAVING COUNT(e.course_id) > 1;

-- 25. Performance band counts
SELECT
    CASE
        WHEN score >= 85 THEN 'Excellent'
        WHEN score >= 70 THEN 'Good'
        WHEN score >= 50 THEN 'Average'
        ELSE 'Needs Improvement'
    END AS performance_band,
    COUNT(*) AS student_count
FROM students
GROUP BY
    CASE
        WHEN score >= 85 THEN 'Excellent'
        WHEN score >= 70 THEN 'Good'
        WHEN score >= 50 THEN 'Average'
        ELSE 'Needs Improvement'
    END;