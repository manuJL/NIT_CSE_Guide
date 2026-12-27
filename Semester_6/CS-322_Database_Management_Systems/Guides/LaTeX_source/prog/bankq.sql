-- A. customers with an account at ALL branches in Brooklyn
SELECT DISTINCT d.customer_name
FROM depositor d
WHERE NOT EXISTS (
    SELECT * FROM branch b                      -- a Brooklyn branch ...
    WHERE b.branch_city = 'Brooklyn'
      AND NOT EXISTS (                          -- ... where he has no account
        SELECT * FROM depositor d2 JOIN account a
               ON d2.account_number = a.account_number
        WHERE d2.customer_name = d.customer_name
          AND a.branch_name = b.branch_name));
-- B. two inserts: first the account, then its owner
INSERT INTO account   VALUES ('A-973', 'Perryridge', 1200);
INSERT INTO depositor VALUES ('Smith', 'A-973');
-- C. customers who have a loan, with the amount
SELECT customer_name, amount
FROM borrower JOIN loan ON borrower.loan_number = loan.loan_number;
