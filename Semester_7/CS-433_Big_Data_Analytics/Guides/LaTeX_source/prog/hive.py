import sqlite3
db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE temp(city TEXT, t INT)")
db.executemany("INSERT INTO temp VALUES(?,?)",
    [("New Delhi", 22), ("Bombay", 15), ("Patna", 30), ("Raipur", 25),
     ("Bombay", 16), ("Bhopal", 28), ("Raipur", 12)])
for row in db.execute("""SELECT city, MAX(t) FROM temp
                         GROUP BY city ORDER BY city"""):
    print(*row)
