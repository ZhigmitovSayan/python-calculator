import sqlite3

with sqlite3.connect(":memory:") as connection:
    cursor = connection.cursor()

    cursor.execute("CREATE TABLE users (name TEXT)")
    cursor.executemany(
        "INSERT INTO users (name) VALUES (?)",
        [("Alice",), ("Bob",)]
    )

    for username in ["Alice", "Charlie", "O'Connor"]:
        cursor.execute(
            "SELECT name FROM users WHERE name = ?",
            (username,)
        )
        print(f"Search: {username}")
        print(f"Result: {cursor.fetchall()}")
        print()

    cursor.execute("SELECT COUNT(*) FROM users")
    print(f"Total users: {cursor.fetchone()[0]}")
