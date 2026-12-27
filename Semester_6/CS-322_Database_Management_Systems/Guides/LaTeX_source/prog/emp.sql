CREATE TABLE lives(person_name TEXT PRIMARY KEY, street TEXT, city TEXT);
CREATE TABLE works(person_name TEXT PRIMARY KEY, company_name TEXT, salary INT);
CREATE TABLE located(company_name TEXT PRIMARY KEY, city TEXT);
CREATE TABLE manages(person_name TEXT PRIMARY KEY, manager_name TEXT);
INSERT INTO lives VALUES('John','S1','Delhi'),('Anna','S2','Bangalore'),('Ravi','S1','Delhi'),('Meena','S5','Bangalore'),('Susan','S7','Mumbai');
INSERT INTO works VALUES('John','First Bank',30000),('Anna','Infosys',40000),('Ravi','First Bank',12000),('Meena','Infosys',9000),('Susan','First Bank',8000);
INSERT INTO located VALUES('First Bank','Delhi'),('Infosys','Bangalore');
INSERT INTO manages VALUES('Ravi','John'),('Susan','John'),('Meena','Anna'),('John','Meena');
