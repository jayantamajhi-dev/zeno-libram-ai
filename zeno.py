import json

def save_tasks(task):
    with open("tasks.json", "w") as file:
        json.dump(task, file)

def load_tasks():
    try:
        with open("tasks.json", "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []

task = load_tasks()

def add_task(task):
    title = input("Task likho: ").strip()
    if title == "":
        print("Task cannot be empty.")
    else:
        task.append({"title": title, "done": False})
        print(f"Task '{title}' added to the list.")

def view_tasks(task):
    if task:
        for number, single_task in enumerate(task, start=1):
            if single_task["done"]:
                status = "[x]"
            else:
                status = "[ ]"
            print(f"{number}. {status} {single_task['title']}")
    else:
        print("No tasks to display.")

def complete_task(task):
    if not task:
        print("No tasks to complete.")
        return

    try:
        complete_task_number = int(input("Kaun sa task complete ho gaya? Number likho: "))
        if complete_task_number >= 1 and complete_task_number <= len(task):
            index = complete_task_number - 1

            if task[index]["done"]:
                print(f"Task '{task[index]['title']}' already completed hai.")
            else:
                task[index]["done"] = True
                print(f"Task '{task[index]['title']}' completed.")
        else:
            print("Invalid task number, please enter a number between 1 and", len(task))
            
    except ValueError:
        print("Invalid input. Please enter a valid number.")

def delete_task(task):
    if not task:
        print("No tasks to delete.")
        return

    try:
        delete_task_number = int(input("Kaun sa task delete karna hai? Number likho: "))
        if delete_task_number >= 1 and delete_task_number <= len(task):
            index = delete_task_number - 1
            removed_task = task.pop(index)
            print(f"Task '{removed_task['title']}' deleted from the list.")
        else:
            print("Invalid task number, please enter a number between 1 and", len(task))
    except ValueError:
        print("Invalid input. Please enter a valid number.")

def edit_task(task):
    if not task:
        print("No tasks to edit.")
        return

    try:
        edit_task_number = int(input("Kaun sa task edit karna hai? Number likho: "))
        if edit_task_number >= 1 and edit_task_number <= len(task):
            index = edit_task_number - 1
            new_title = input(f"Task '{task[index]['title']}' ka naya title likho: ").strip()
            if new_title == "":
                print("Task title cannot be empty.")
            else:
                task[index]['title'] = new_title
                print(f"Task updated to '{new_title}'.")
        else:
            print("Invalid task number, please enter a number between 1 and", len(task))
    except ValueError:
        print("Invalid input. Please enter a valid number.")

def search_task(task):
    found = False
    if not task:
        print("No tasks to search.")
        return
    else:
        search_word = input("Kaun sa task search karna hai? Likho: ").strip().lower()
        if search_word == "":
            print("Search term cannot be empty.")
            return
        for number, single_task in enumerate(task, start=1):
            if search_word in single_task["title"].lower():
                if single_task["done"]:
                    status = "[x]"
                else:
                    status = "[ ]"
                print(f"Task found: {number}. {status} {single_task['title']}")
                found = True
        if not found:
            print("Task not found.")


while True:
    print("1. Task add karo")
    print("2. Tasks dekho")
    print("3. Task complete karo")
    print("4. Delete task")
    print("5. Edit task")
    print("6. Search task")
    print("7. Exit")

    choice = input("Choice likho: ").strip()

    if choice == "1":
        add_task(task)
        save_tasks(task)

    elif choice == "2":
        view_tasks(task)
        
    elif choice == "3":
        complete_task(task)
        save_tasks(task)

    elif choice == "4":
        delete_task(task)
        save_tasks(task)

    elif choice == "5":
        edit_task(task)
        save_tasks(task)

    elif choice == "6":
        search_task(task)

    elif choice == "7":
        print("Bye")
        break

    else:
        print("Invalid choice")


