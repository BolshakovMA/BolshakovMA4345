import sqlite3
import random
from datetime import datetime


class Database:
    def __init__(self):
        self.db = sqlite3.connect("database.db")
        self.create_tables()

    def create_tables(self):
        cursor = self.db.cursor()
        cursor.execute("CREATE TABLE IF NOT EXISTS measurements (id INTEGER PRIMARY KEY AUTOINCREMENT, voltage REAL, status TEXT, date_time TEXT)")
        cursor.execute("CREATE TABLE IF NOT EXISTS events (id INTEGER PRIMARY KEY AUTOINCREMENT, description TEXT, date_time TEXT)")
        cursor.execute("CREATE TABLE IF NOT EXISTS settings (id INTEGER PRIMARY KEY, min_voltage REAL, max_voltage REAL)")
        cursor.execute("INSERT OR IGNORE INTO settings VALUES (1, 198, 242)")
        self.db.commit()

    def get_settings(self):
        return self.db.execute("SELECT min_voltage, max_voltage FROM settings WHERE id = 1").fetchone()

    def save_settings(self, minimum, maximum):
        self.db.execute("UPDATE settings SET min_voltage = ?, max_voltage = ? WHERE id = 1", (minimum, maximum))
        self.db.commit()

    def add_random_data(self):
        return self.add_measurement(round(random.uniform(180, 260), 1))

    def add_measurement(self, voltage):
        minimum, maximum = self.get_settings()
        status = "Норма" if minimum <= voltage <= maximum else "Авария"
        date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        last = self.db.execute("SELECT status FROM measurements ORDER BY id DESC LIMIT 1").fetchone()
        self.db.execute("INSERT INTO measurements (voltage, status, date_time) VALUES (?, ?, ?)", (voltage, status, date))
        if last is None or last[0] != status:
            self.db.execute("INSERT INTO events (description, date_time) VALUES (?, ?)", (status, date))
        self.db.commit()
        return voltage, status

    def close(self):
        self.db.close()


if __name__ == "__main__":
    db = Database()
    print("Текущие пределы:", db.get_settings())
    for i in range(10):
        print(db.add_random_data())
    db.close()
