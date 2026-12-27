CREATE TABLE member(memb_no INT PRIMARY KEY, name TEXT, dob TEXT);
CREATE TABLE books(isbn INT PRIMARY KEY, title TEXT, authors TEXT, publisher TEXT);
CREATE TABLE borrowed(memb_no INT, isbn INT, date TEXT);
INSERT INTO member VALUES(1,'Asha',''),(2,'Ravi',''),(3,'Meena','');
INSERT INTO books VALUES(11,'B1','','McGraw-Hill'),(12,'B2','','McGraw-Hill'),(13,'B3','','McGraw-Hill'),(14,'B4','','McGraw-Hill'),(15,'B5','','McGraw-Hill'),(16,'B6','','McGraw-Hill'),(21,'C1','','Pearson');
INSERT INTO borrowed VALUES(1,11,''),(1,12,''),(1,13,''),(1,14,''),(1,15,''),(1,16,''),(2,11,''),(2,21,''),(3,21,'');
