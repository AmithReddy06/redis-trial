import sqlite3
import random
import string
import time

DB_NAME = "leaderboard.db"
TOTAL_RECORDS = 100000   # change to 1_000_000 if you want big data
BATCH_SIZE = 1000

def random_username(length=8):
    return ''.join(random.choices(string.ascii_lowercase, k=length))

def generate_batch(size):
    batch = []
    for _ in range(size):
        username = random_username()
        score = random.randint(0, 100000)
        batch.append((username, score))
    return batch

def main():
    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    start = time.time()

    for i in range(0, TOTAL_RECORDS, BATCH_SIZE):
        batch = generate_batch(BATCH_SIZE)

        cursor.executemany("""
            INSERT OR IGNORE INTO leaderboard (username, score)
            VALUES (?, ?)
        """, batch)

        conn.commit()

        print(f"Inserted {i + BATCH_SIZE} records...")

    end = time.time()
    print(f"Done! Time taken: {end - start:.2f} seconds")

    conn.close()

if __name__ == "__main__":
    main()