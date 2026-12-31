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

def get_task_index(task, prompt="Which task you want to select? Write the number: "):
    if not task:
        print("No tasks available.")
        return None

    try:
        task_number = int(input(prompt))
        if task_number >= 1 and task_number <= len(task):
            return task_number - 1
        else:
            print(f"Invalid task number, please enter a number between 1 and {len(task)}")
            return None
    except ValueError:
        print("Invalid input. Please enter a valid number.")
        return None

def add_task(task):
    title = input("Task likho: ").strip()
    if title == "":
        print("Task cannot be empty.")
    else:
        priority= input("What is the priority of this task? (high/medium/low): ").strip().lower()
        if priority not in ["high", "medium", "low"]:
            print("Invalid priority. Please choose from high, medium, or low.")
            priority = "medium"  # Default priority if invalid input
        task.append({"title": title, "done": False, "priority": priority})
        print(f"Task '{title}' added to the list.")
   
def view_tasks(task):
    if task:
        for number, single_task in enumerate(task, start=1):
            if single_task["done"]:
                status = "[x]"
            else:
                status = "[ ]"
            priority = single_task.get("priority", "medium")  # Default to medium if not specified
            print(f"{number}. {status} {single_task['title']} ({priority})")
    else:
        print("No tasks to display.")

def complete_task(task, prompt="Which task you want to mark as complete? Write the number: "):
    index = get_task_index(task, prompt)
    if index is not None:
       if task[index]["done"]:
            print(f"Task '{task[index]['title']}' is already marked as complete.")
       else:
            task[index]["done"] = True
            print(f"Task '{task[index]['title']}' marked as complete.")

def delete_task(task, prompt="Which task you want to delete? Write the number: "):
    index = get_task_index(task, prompt)
    if index is not None:
        removed_task = task.pop(index)
        print(f"Task '{removed_task['title']}' deleted from the list.")

def edit_task(task, prompt="Which task you want to edit? Write the number: "):
    index = get_task_index(task, prompt)
    if index is not None:
        new_title = input(f"Task '{task[index]['title']}' ka naya title likho: ").strip()
        if new_title == "":
            print("Task title cannot be empty.")
        else:
            task[index]['title'] = new_title
            print(f"Task updated to '{new_title}'.")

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
            priority = single_task.get("priority", "medium")
            if search_word in single_task["title"].lower():
                if single_task["done"]:
                    status = "[x]"
                else:
                    status = "[ ]"
                print(f"Task found: {number}. {status} {single_task['title']} ({priority})")
                found = True
        if not found:
            print("Task not found.")

def filter_tasks(task):
    if not task:
        print("No tasks to filter.")
        return
    filter_by = input("Filter by (done/undone): ").strip().lower()
    if filter_by not in ["done", "undone"]:
        print("Invalid filter option. Please choose 'done' or 'undone'.")
        return
    done = [(number, single_task) for number, single_task in enumerate(task, start=1) if single_task["done"]]
    undone = [(number, single_task) for number, single_task in enumerate(task, start=1) if not single_task["done"]]
    filtered = undone if filter_by == "undone" else done
    if not filtered:
        print(f"No {filter_by} tasks found.")
        return
    for number, single_task in filtered:
        status = "[x]" if single_task["done"] else "[ ]"
        priority = single_task.get("priority", "medium")
        print(f"{number}. {status} {single_task['title']} ({priority})")
while True:
    print("1. Task add karo")
    print("2. Tasks dekho")
    print("3. Task complete karo")
    print("4. Delete task")
    print("5. Edit task")
    print("6. Search task")
    print("7. Filter tasks")
    print("8. Exit")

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
        filter_tasks(task)

    elif choice == "8":
        print("Bye")
        break

    else:
        print("Invalid choice")


