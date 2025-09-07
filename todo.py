#!/usr/bin/env python3
"""
To-Do List App (CLI) with JSON persistence
Features: add, list, complete, delete, clear, and stats.
"""

import json, os, datetime as dt
DATA = "tasks.json"

def load_tasks():
    if os.path.exists(DATA):
        with open(DATA, "r", encoding="utf-8") as f:
            return json.load(f)
    return {"tasks": [], "completed": 0}

def save_tasks(db):
    with open(DATA, "w", encoding="utf-8") as f:
        json.dump(db, f, indent=2)

def add_task(db):
    title = input("Task title: ").strip()
    if not title:
        print("Title cannot be empty."); return
    prio = input("Priority (low/med/high) [med]: ").strip().lower() or "med"
    due = input("Due date (YYYY-MM-DD) [optional]: ").strip()
    if due:
        try: dt.datetime.strptime(due, "%Y-%m-%d")
        except ValueError: print("Invalid date; ignoring."); due = ""
    db["tasks"].append({
        "id": max([t["id"] for t in db["tasks"]] or [0]) + 1,
        "title": title, "priority": prio, "due": due, "done": False,
        "created": dt.datetime.now().strftime("%Y-%m-%d %H:%M")
    })
    save_tasks(db); print("✅ Added.")

def list_tasks(db, show_all=False):
    tasks = db["tasks"] if show_all else [t for t in db["tasks"] if not t["done"]]
    if not tasks: print("No tasks to show."); return
    print("\nID  Title                          Pri  Due        Status")
    print("--  ------------------------------ ---- ---------- --------")
    for t in tasks:
        status = "DONE" if t["done"] else "TODO"
        print(f"{t['id']:>2}  {t['title'][:30]:<30} {t['priority'][:4]:<4} {t['due'] or '-':<10} {status}")
    print()

def complete_task(db):
    try:
        tid = int(input("Complete task id: "))
    except ValueError:
        print("Enter a number."); return
    for t in db["tasks"]:
        if t["id"] == tid and not t["done"]:
            t["done"] = True; db["completed"] += 1; save_tasks(db)
            print("✅ Marked as done."); return
    print("Task not found or already done.")

def delete_task(db):
    try:
        tid = int(input("Delete task id: "))
    except ValueError:
        print("Enter a number."); return
    before = len(db["tasks"])
    db["tasks"] = [t for t in db["tasks"] if t["id"] != tid]
    save_tasks(db)
    print("🗑️ Deleted." if len(db["tasks"]) < before else "Task not found.")

def clear_done(db):
    before = len(db["tasks"])
    db["tasks"] = [t for t in db["tasks"] if not t["done"]]
    save_tasks(db)
    print(f"🧹 Cleared {before - len(db['tasks'])} completed tasks.")

def stats(db):
    total = len(db["tasks"])
    open_ = len([t for t in db["tasks"] if not t["done"]])
    print(f"📊 Stats — Total: {total}, Open: {open_}, Completed (all time): {db['completed']}")

def menu():
    print("\n=== To-Do CLI ===")
    print("1) Add task")
    print("2) List open tasks")
    print("3) List all tasks")
    print("4) Complete task")
    print("5) Delete task")
    print("6) Clear completed")
    print("7) Stats")
    print("0) Exit")
    return input("Choose: ").strip()

def main():
    db = load_tasks()
    while True:
        choice = menu()
        if choice == "1": add_task(db)
        elif choice == "2": list_tasks(db, False)
        elif choice == "3": list_tasks(db, True)
        elif choice == "4": complete_task(db)
        elif choice == "5": delete_task(db)
        elif choice == "6": clear_done(db)
        elif choice == "7": stats(db)
        elif choice == "0": print("Bye!"); break
        else: print("Invalid option.")

if __name__ == "__main__":
    main()
