-- i. maximum and average of BTech (CSE), shown beside each name
SELECT SName, Grade,
       (SELECT MAX(Grade) FROM student WHERE Branch = 'BTech (CSE)') AS MaxGrade,
       (SELECT AVG(Grade) FROM student WHERE Branch = 'BTech (CSE)') AS AvgGrade
FROM student WHERE Branch = 'BTech (CSE)';
-- ii. minimum grade in each branch
SELECT Branch, MIN(Grade) AS MinGrade FROM student GROUP BY Branch;
-- iii. rename the attribute
ALTER TABLE student RENAME COLUMN Grade TO CGPI;
SELECT RegNo, CGPI FROM student WHERE RegNo = 300;
