import sqlite3
from pathlib import Patch

DB_FILE = Path(__file__).resolve().with_name("reservations.db")

# =========================================================
# FUNKCE (sem vkládáš bloky)
# =========================================================
def connect():
    return sqlite3.connect(str(DB_FILE))
def init_db():
    conn = connect()
    conn.execute("""
    CREATE TABLE IF NOT EXIST reservations (
        id        INTERGER PRIMARY KEY AUTOINCREMENT,
        name      TEXT     NOT NULL
        date      TEXT     NOT NULL
        arrival   TEXT     NOT NULL
        departure TEXT     NOT NULL
    );
    """)
    conn.commit()
    conn.close()

def add_reservation():
    name = input("Jméno: ").strip()
    date = input("Datum (YYY_MM_DD): ").strip()
    arrival = input("Příchod (HH:MM): ").strip()
    departure = input("odchod (HH:MM): ").strip()

    conn = connect()
    conn.execute(
        "INSERT INTO reservations (name, date, arrival, departure) VALUES (?, ?, ?, ?);",
        (name, date, arrival, departure)
    )
    conn.commit()
    conn.commit()
    print("Uloženo.")

def fetch_reservations():
    conn = connect()
    rows = conn.execute("""
    SELECT id, name, date, arrival, departure
    FROM reservations
    ORDER BY date ASC, arrival ASC;
    """).fetchall()
    conn.close()
    return rows

def print_reservations(rows)
    if not rows:
        print("Rezervace.:")
        return

    print("Rezervace:")
    for (rid, name, date, arrival, departure) in rows:
        print(f"#