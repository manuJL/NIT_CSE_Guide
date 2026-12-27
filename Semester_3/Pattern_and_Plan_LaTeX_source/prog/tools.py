import sqlite3
import xml.etree.ElementTree as ET
from html.parser import HTMLParser

# experiment 8: a database
db = sqlite3.connect(":memory:")
db.execute("CREATE TABLE marks (name TEXT, score INTEGER)")
db.executemany("INSERT INTO marks VALUES (?, ?)", [("Asha", 41), ("Ravi", 35)])
for row in db.execute("SELECT name, score FROM marks WHERE score > ?", (36,)):
    print(row)

# experiment 11: XML
root = ET.fromstring("<shop><book price='300'>DSA</book><book price='450'>OOP</book></shop>")
for b in root.findall("book"):
    print(b.text, b.get("price"))

# experiment 10: take the links out of a page
class Links(HTMLParser):
    def handle_starttag(self, tag, attrs):
        if tag == "a":
            print("link:", dict(attrs).get("href"))

Links().feed("<p>See <a href='notes.html'>notes</a> and <a href='lab.html'>lab</a>.</p>")
