import sqlite3
from pathlib import pathlib

DB_FILE = Path(__file__).with_name("database.db")

def create_table_movies():
    conn = sqlite3.connect(DB_FILE)

    conn.execute("""
    CREATE TABLE IF N OT EXISTS database(
                 id      INTEGER PRIMARY KEY AUTOINCREMENT,
                 title   TEXT    NOT NULL,
                 year    INTEGER
                 ); """)
    conn.commit()
    conn.close()

    input("Vytvořit tabulku.")

def print_table():
    conn = sqlite3.connect(str(DB_FILE))
    rows = conn.execute("SELECT name FROM sqlite_master WHERE type='table';").fetchall
    conn.close()

    print("Tabulky v databázi:", rows)
    input("Vypíše tabulky v SQlite systému")

def write_data():
    title = input("Název filmu: ")
    year = input("Rok: ")

    conn = sqlitw3.connect(str(DB_FILE))
    conn.execute("INSERT INTO database (title, year) VALUES (?,?);", (title, year))
    conn.commit()
    conn.close()
    input("Zapsal jsem data do tabulky.")

def read_data():
    conn = sqlite3.connect(str(DB_FILE))
    rows = conn.execute("SELECT id,title, year FROM database ORDER BY id DESC;").fetchall()
    conn.close()

    print("Počet záznamů: ", rows)
    input("4tení databáze..........")

print("Cesta:", DB_FILE)
print("Existuje databáze ve složce?", DB_FILE.exists())
create_table_movies()
print_table()
write_data()
read_data()