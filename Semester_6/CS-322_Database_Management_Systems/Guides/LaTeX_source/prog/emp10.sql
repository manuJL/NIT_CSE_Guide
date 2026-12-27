-- live on the same street and in the same city as their manager
SELECT e.person_name
FROM lives e JOIN manages m ON e.person_name  = m.person_name
             JOIN lives b   ON m.manager_name = b.person_name
WHERE e.street = b.street AND e.city = b.city;
-- work for First Bank and earn more than 10000
SELECT l.person_name, l.street, l.city
FROM lives l JOIN works w ON l.person_name = w.person_name
WHERE w.company_name = 'First Bank' AND w.salary > 10000;
