CREATE VIEW graded AS
SELECT student_id,
       CASE WHEN score < 40 THEN 'F'
            WHEN score < 60 THEN 'C'
            WHEN score < 80 THEN 'B'
            ELSE 'A' END AS grade
FROM marks;
SELECT * FROM graded;                                 -- i. grade of each student
SELECT grade, COUNT(*) AS n FROM graded GROUP BY grade; -- ii. how many of each
