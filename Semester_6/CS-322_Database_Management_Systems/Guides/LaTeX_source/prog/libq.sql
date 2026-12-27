-- (a) borrowed any book published by McGraw-Hill
SELECT DISTINCT m.name
FROM member m JOIN borrowed b ON m.memb_no = b.memb_no
              JOIN books k    ON b.isbn = k.isbn
WHERE k.publisher = 'McGraw-Hill';
-- (b) borrowed ALL books published by McGraw-Hill
SELECT m.name FROM member m
WHERE NOT EXISTS (SELECT isbn FROM books WHERE publisher = 'McGraw-Hill'
                  EXCEPT
                  SELECT isbn FROM borrowed b WHERE b.memb_no = m.memb_no);
-- (c) more than five different books of McGraw-Hill
SELECT m.memb_no, m.name
FROM member m JOIN borrowed b ON m.memb_no = b.memb_no
              JOIN books k    ON b.isbn = k.isbn
WHERE k.publisher = 'McGraw-Hill'
GROUP BY m.memb_no, m.name
HAVING COUNT(DISTINCT b.isbn) > 5;
-- (d) the same for each publisher
SELECT k.publisher, m.memb_no, m.name
FROM member m JOIN borrowed b ON m.memb_no = b.memb_no
              JOIN books k    ON b.isbn = k.isbn
GROUP BY k.publisher, m.memb_no, m.name
HAVING COUNT(DISTINCT b.isbn) > 5;
