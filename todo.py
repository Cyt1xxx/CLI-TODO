tasks = []
cnt = 0

def _find_task(task_id: int) -> dict | None:
    found_task = None
    for t in tasks:
        if t["id"] == task_id:
            found_task = t
            break
    return found_task

def add_task() -> None:
    task_text = input("Put task's text: ")
    if not task_text:
        print("Text can't be empty!")
        return
    global cnt
    cnt += 1
    tasks.append({"id": cnt, "task_text": task_text, "done": False})
    print("Added!")

def del_task() -> None:
    try:
        task_id = int(input("Put task's ID: "))
        global cnt
        found_task = _find_task(task_id)
        if not found_task:
            print("Can't find a task :(")
            return
        cnt -= 1
        tasks.remove(found_task)
        print("Deleted!")
    except (TypeError, ValueError):
        print("Task ID must be a valid integer!")

def show_tasks() -> None:
    if not tasks:
        print("No available tasks!")
        return
    string_repr = []
    for t in tasks:
        done = t["done"]
        is_done_str = "+" if done else "-"
        string_repr.append(f"{t['id']}. [ {is_done_str} ] {t['task_text']}")
    print(" \n".join(string_repr))

def mark_task_done() -> None:
    try:
        task_id = int(input("Put task's ID: "))
        task = _find_task(task_id)
        if not task:
            print("Can't find a task :(")
            return
        task["done"] = True
        print("Done!")
    except IndexError:
        print("Unknown ID!")
    except (TypeError, ValueError):
        print("Task ID must be a valid integer!")


def main() -> None:
    print("Put option's number:\n1. Add\n2. Show\n3. Delete\n4. Mark done\n\nUse CTRL + C to exit")
    while True:
        option = input()
        match option:
            case "1":
                add_task()
            case "2":
                show_tasks()
            case "3":
                del_task()
            case "4":
                mark_task_done()
            case _:
                print("Unsupported option! Print from a list!")
                continue
if __name__ == "__main__":
    try:
        print("Welcome to CLI-TODO app!\n")
        main()
    except KeyboardInterrupt:
        print("\nGood luck , bro!")
