CREATE TABLE book(book_id INT, title TEXT, price INT);
CREATE TABLE book_backup(book_id INT, title TEXT, price INT);
INSERT INTO book VALUES (1,'Networks',900),(2,'Compilers',1200);

CREATE TRIGGER save_old AFTER DELETE ON book
FOR EACH ROW
BEGIN
  INSERT INTO book_backup VALUES (OLD.book_id, OLD.title, OLD.price);
END;

DELETE FROM book WHERE book_id = 1;
SELECT * FROM book_backup;
