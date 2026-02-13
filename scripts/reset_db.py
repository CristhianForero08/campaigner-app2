import sqlite3
import os

DB_PATH = "campaigner.db"

if os.path.exists(DB_PATH):
    try:
        conn = sqlite3.connect(DB_PATH)
        c = conn.cursor()
        c.execute("DROP TABLE IF EXISTS campaigns")
        conn.commit()
        conn.close()
        print("Database reset successfully: 'campaigns' table dropped.")
    except Exception as e:
        print(f"Error resetting database: {e}")
else:
    print("Database file not found, nothing to reset.")
