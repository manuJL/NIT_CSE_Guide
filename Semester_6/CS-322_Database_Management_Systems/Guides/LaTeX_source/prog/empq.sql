-- (i) names and city of persons who work for manager John
SELECT l.person_name, l.city
FROM lives l JOIN manages m ON l.person_name = m.person_name
WHERE m.manager_name = 'John';
-- (ii) persons who live in the city of their company
SELECT l.person_name
FROM lives l JOIN works w   ON l.person_name = w.person_name
             JOIN located c ON w.company_name = c.company_name
WHERE l.city = c.city;
-- (iii) John's manager is now Anna
UPDATE manages SET manager_name = 'Anna' WHERE person_name = 'John';
-- (iv) Susan does not work any more
DELETE FROM works   WHERE person_name = 'Susan';
DELETE FROM manages WHERE person_name = 'Susan';
-- (v) the view (ask for the order when you read it)
CREATE VIEW BangWork(person_name, company_name, manager_name) AS
SELECT w.person_name, w.company_name, m.manager_name
FROM works w JOIN located c ON w.company_name = c.company_name
             LEFT JOIN manages m ON w.person_name = m.person_name
WHERE c.city = 'Bangalore';
SELECT * FROM BangWork ORDER BY person_name;
