import sqlite3
import os

DB_PATH = "campaigner.db"

def list_and_update_campaigns():
    if not os.path.exists(DB_PATH):
        print(f"Database not found at {DB_PATH}")
        return

    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    c = conn.cursor()

    print("--- Current Campaigns ---")
    c.execute("SELECT id, brand, channel, request_date, status FROM campaigns")
    rows = c.fetchall()
    
    target_id = None
    for row in rows:
        print(f"ID: {row['id']} | Brand: {row['brand']} | Status: {row['status']}")
        # Look for the Samsung campaign mentioned by user or any campaign to test
        if "Samsung" in row['brand']:
            target_id = row['id']
    
    if target_id:
        print(f"\nUpdating Campaign {target_id} to ENVIADO...")
        c.execute("UPDATE campaigns SET status = ? WHERE id = ?", ('ENVIADO', target_id))
        conn.commit()
        print("Update Successful.")
    elif rows:
         # Fallback to the first one if Samsung not found
         target_id = rows[0]['id']
         print(f"\nSamsung not found. Updating First Campaign {target_id} to ENVIADO...")
         c.execute("UPDATE campaigns SET status = ? WHERE id = ?", ('ENVIADO', target_id))
         conn.commit()
         print("Update Successful.")
    else:
        print("\nNo campaigns found in DB.")

    conn.close()

if __name__ == "__main__":
    list_and_update_campaigns()
