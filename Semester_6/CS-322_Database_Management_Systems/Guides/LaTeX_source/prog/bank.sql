CREATE TABLE branch(branch_name TEXT PRIMARY KEY, branch_city TEXT, assets INT);
CREATE TABLE account(account_number TEXT PRIMARY KEY, branch_name TEXT, balance INT);
CREATE TABLE loan(loan_number TEXT PRIMARY KEY, branch_name TEXT, amount INT);
CREATE TABLE depositor(customer_name TEXT, account_number TEXT);
CREATE TABLE borrower(customer_name TEXT, loan_number TEXT);
INSERT INTO branch VALUES('Downtown','Brooklyn',900),('Brighton','Brooklyn',710),
                         ('Perryridge','Horseneck',170);
INSERT INTO account VALUES('A-1','Downtown',500),('A-2','Brighton',900),
                          ('A-3','Downtown',700),('A-4','Perryridge',400);
INSERT INTO depositor VALUES('Hayes','A-1'),('Hayes','A-2'),('Jones','A-3'),('Lind','A-4');
INSERT INTO loan VALUES('L-1','Downtown',1000),('L-2','Perryridge',1500);
INSERT INTO borrower VALUES('Jones','L-1'),('Hayes','L-2');
