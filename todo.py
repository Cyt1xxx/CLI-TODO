import sqlite3
from typing import Optional

DB_PATH = "todo.db"


def get_connection() -> sqlite3.Connection:
    con = sqlite3.connect(DB_PATH)
    con.row_factory = sqlite3.Row
    con.execute(
        """
        CREATE TABLE IF NOT EXISTS tasks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        task TEXT,
        done BOOLEAN NOT NULL DEFAULT 0
        )
    """
    )
    return con


def find_task(task_id: int, con: sqlite3.Connection) -> Optional[sqlite3.Row]:
    cur = con.execute("SELECT id FROM tasks WHERE id = ?", (task_id,))
    row = cur.fetchone()
    return row


def add_task(con: sqlite3.Connection) -> None:
    task_text = input("Put task's text: ")
    if not task_text:
        print("Text can't be empty!")
        return
    data = (task_text, False)
    con.execute("INSERT INTO tasks (task, done) VALUES (?, ?)", data)
    con.commit()
    print("Added!")


def del_task(con: sqlite3.Connection) -> None:
    try:
        task_id = int(input("Put task's ID: "))
        found_task = find_task(task_id, con)
        if not found_task:
            print("Can't find a task :(")
            return
        con.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
        con.commit()
        print("Deleted!")
    except ValueError:
        print("Task ID must be a valid integer!")


def show_tasks(con: sqlite3.Connection) -> None:
    tasks = con.execute("SELECT * FROM tasks").fetchall()
    if not tasks:
        print("No available tasks!")
        return
    string_repr = []
    for t in tasks:
        done = t["done"]
        is_done_str = "+" if done else "-"
        string_repr.append(f"{t['id']}. [ {is_done_str} ] {t['task']}")
    print("\n".join(string_repr))


def mark_task_done(con: sqlite3.Connection) -> None:
    try:
        task_id = int(input("Put task's ID: "))
        task = find_task(task_id, con)
        if not task:
            print("Can't find a task :(")
            return
        con.execute("UPDATE tasks SET done = ? WHERE id = ?", (True, task_id))
        con.commit()
        print("Done!")
    except ValueError:
        print("Task ID must be a valid integer!")


def main() -> None:
    try:
        print(
            "Put option's number:\n1. Add\n2. Show\n3. Delete\n4. Mark done\n\nUse CTRL + C to exit"
        )
        con = get_connection()
        while True:
            option = input()
            match option:
                case "1":
                    add_task(con)
                case "2":
                    show_tasks(con)
                case "3":
                    del_task(con)
                case "4":
                    mark_task_done(con)
                case _:
                    print("Unsupported option! Print from a list!")
                    continue
    except sqlite3.DatabaseError:
        con.rollback()
    finally:
        con.close()


if __name__ == "__main__":
    try:
        print("Welcome to CLI-TODO app!\n")
        main()
    except KeyboardInterrupt:
        print("\nGood luck , bro!")
