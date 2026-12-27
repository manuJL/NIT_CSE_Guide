-- (1) vendors who supply more than two products
SELECT v.Name FROM Vendor v JOIN Product p ON v.V_code = p.V_code
GROUP BY v.V_code, v.Name HAVING COUNT(*) > 2;
-- (2) products that cost more than the average product
SELECT P_code, Description, Price FROM Product
WHERE Price > (SELECT AVG(Price) FROM Product);
-- (3) vendors who supply nothing at present
SELECT Name, Address, Phone FROM Vendor v
WHERE NOT EXISTS (SELECT * FROM Product p WHERE p.V_code = v.V_code);
-- (4) vendors who supply all the products
SELECT v.Name, v.Phone FROM Vendor v JOIN Product p ON v.V_code = p.V_code
GROUP BY v.V_code, v.Name, v.Phone
HAVING COUNT(*) = (SELECT COUNT(*) FROM Product);
