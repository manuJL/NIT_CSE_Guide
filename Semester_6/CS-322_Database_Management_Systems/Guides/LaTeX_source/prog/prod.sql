CREATE TABLE Vendor(V_code INT PRIMARY KEY, Name TEXT, Address TEXT, Phone TEXT);
CREATE TABLE Product(P_code INT PRIMARY KEY, Description TEXT, Price INT, V_code INT REFERENCES Vendor);
INSERT INTO Vendor VALUES(1,'Tata','Pune','111'),(2,'Bosch','Delhi','222'),(3,'Usha','Agra','333');
INSERT INTO Product VALUES(10,'saw',500,1),(11,'drill',2500,1),(12,'nail',20,1),(13,'motor',4000,2);
