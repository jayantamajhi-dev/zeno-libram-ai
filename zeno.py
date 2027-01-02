import json
from datetime import date

def save_tasks(tasks):
    with open("tasks.json", "w") as file:
        json.dump(tasks, file)

def load_tasks():
    try:
        with open("tasks.json", "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("Error: tasks.json is corrupted. Starting with an empty task list.")
        return []

tasks = load_tasks()

def get_task_index(tasks, prompt="Which task you want to select? Write the number: "):
    if not tasks:
        print("No tasks available.")
        return None

    try:
        task_number = int(input(prompt))
        if task_number >= 1 and task_number <= len(tasks):
            return task_number - 1
        else:
            print(f"Invalid task number, please enter a number between 1 and {len(tasks)}")
            return None
    except ValueError:
        print("Invalid input. Please enter a valid number.")
        return None

def add_task(tasks):
    title = input("Task likho: ").strip()
    if title == "":
        print("Task cannot be empty.")
    else:
        priority= input("What is the priority of this task? (high/medium/low): ").strip().lower()
        if priority not in ["high", "medium", "low"]:
            print("Invalid priority. Please choose from high, medium, or low.")
            priority = "medium"  # Default priority if invalid input
        due_date_input = input("Enter due date (YYYY-MM-DD) or leave blank for no due date: ").strip()
        if due_date_input:
            try:
                date.fromisoformat(due_date_input)
                due_date = due_date_input
            except ValueError:
                print("Invalid date format. Please use YYYY-MM-DD.")
                return
        else:
            due_date = None
        tasks.append({"title": title, "done": False, "priority": priority, "due_date": due_date})
        print(f"Task '{title}' added to the list.")
   
def view_tasks(tasks):
    if tasks:
        for number, single_task in enumerate(tasks, start=1):
            if single_task["done"]:
                status = "[x]"
            else:
                status = "[ ]"
            priority = single_task.get("priority", "medium")  # Default to medium if not specified
            due_date = single_task.get("due_date")
            due_text = due_date if due_date else "No due date"       
            print(f"{number}. {status} {single_task['title']} ({priority}) - Due: {due_text}")
    else:
        print("No tasks to display.")

def complete_task(tasks, prompt="Which task you want to mark as complete? Write the number: "):
    index = get_task_index(tasks, prompt)
    if index is not None:
       if tasks[index]["done"]:
            print(f"Task '{tasks[index]['title']}' is already marked as complete.")
       else:
            tasks[index]["done"] = True
            print(f"Task '{tasks[index]['title']}' marked as complete.")

def delete_task(tasks, prompt="Which task you want to delete? Write the number: "):
    index = get_task_index(tasks, prompt)
    if index is not None:
        removed_task = tasks.pop(index)
        print(f"Task '{removed_task['title']}' deleted from the list.")

def edit_task(tasks, prompt="Which task you want to edit? Write the number: "):
    index = get_task_index(tasks, prompt)
    if index is not None:
        new_title = input(f"Task '{tasks[index]['title']}' ka naya title likho: ").strip()
        if new_title == "":
            print("Task title cannot be empty.")
        else:
            tasks[index]['title'] = new_title
            print(f"Task updated to '{new_title}'.")

def search_task(tasks):
    found = False
    if not tasks:
        print("No tasks to search.")
        return
    else:
        search_word = input("Kaun sa task search karna hai? Likho: ").strip().lower()
        if search_word == "":
            print("Search term cannot be empty.")
            return
        for number, single_task in enumerate(tasks, start=1):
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

def filter_tasks(tasks):
    if not tasks:
        print("No tasks to filter.")
        return
    filter_by = input("Filter by (done/undone/overdue/today): ").strip().lower()
    if filter_by not in ["done", "undone", "overdue", "today"]:
        print("Invalid filter option. Please choose 'done', 'undone', 'overdue', or 'today'.")
        return
    done = [(number, single_task) for number, single_task in enumerate(tasks, start=1) if single_task["done"]]
    undone = [(number, single_task) for number, single_task in enumerate(tasks, start=1) if not single_task["done"]]
    overdue = []
    for number, single_task in enumerate(tasks, start=1):
        due_date = single_task.get("due_date")
        if due_date:
            try:
                due_date_obj = date.fromisoformat(due_date)
                if due_date_obj < date.today() and not single_task["done"]:
                    overdue.append((number, single_task))
            except ValueError:
                print(f"Invalid date format for task '{single_task['title']}'. Skipping overdue check.")
    today = []
    for number, single_task in enumerate(tasks, start=1):
        due_date = single_task.get("due_date")
        if due_date:
            try:
                due_date_obj = date.fromisoformat(due_date)
                if due_date_obj == date.today() and not single_task["done"]:
                    today.append((number, single_task))
            except ValueError:
                print(f"Invalid date format for task '{single_task['title']}'. Skipping today check.")
    filtered = undone if filter_by == "undone" else done
    if filter_by == "overdue":
        filtered = overdue
    if filter_by == "today":
        filtered = today
    if not filtered:
        print(f"No {filter_by} tasks found.")
        return
    for number, single_task in filtered:
        status = "[x]" if single_task["done"] else "[ ]"
        priority = single_task.get("priority", "medium")
        due_date = single_task.get("due_date")
        due_text = due_date if due_date else "No due date"
        print(f"{number}. {status} {single_task['title']} ({priority}) - Due: {due_text}")

def due_date_key(tasks):
    def get_due_date(task):
        due_date = task.get("due_date")
        if due_date:
            try:
                return date.fromisoformat(due_date)
            except ValueError:
                print(f"Invalid date format for task '{task['title']}'. Treating as no due date.")
                return date.max  # Treat invalid dates as far future
        else:
            return date.max  # Tasks without a due date are treated as far future

    tasks.sort(key=get_due_date)
    print("Tasks sorted by due date.")
    view_tasks(tasks)

def sort_task(tasks):
    if not tasks:
        print("No tasks to sort.")
        return
    sort_choice = input("Sort by (priority/due date): ").strip().lower()
    if sort_choice == "priority":
        sort_by = {"high": 1, "medium": 2, "low": 3}
        tasks.sort(key=lambda task: sort_by.get(task.get("priority", "medium"), 2))
        print("Tasks sorted by priority:")
        view_tasks(tasks)
    elif sort_choice == "due date":
        due_date_key(tasks)
    else:
        print("Invalid sort option. Please choose 'priority' or 'due date'.")

def main():
    print("Welcome to Zeno Task Manager!")
    while True:
        print("1. Task add karo")
        print("2. Tasks dekho")
        print("3. Task complete karo")
        print("4. Delete task")
        print("5. Edit task")
        print("6. Search task")
        print("7. Filter tasks")
        print("8. Sort tasks")
        print("9. Exit")

        choice = input("Enter your choice: ").strip()

        if choice == "1":
            add_task(tasks)
            save_tasks(tasks)

        elif choice == "2":
            view_tasks(tasks)
        
        elif choice == "3":
            complete_task(tasks)
            save_tasks(tasks)
        elif choice == "4":
            delete_task(tasks)
            save_tasks(tasks)

        elif choice == "5":
            edit_task(tasks)
            save_tasks(tasks)

        elif choice == "6":
            search_task(tasks)

        elif choice == "7":
            filter_tasks(tasks)

        elif choice == "8":
            sort_task(tasks)
            save_tasks(tasks)

        elif choice == "9":
            print("Bye")
            break

        else:
            print("Invalid choice")


if __name__ == "__main__":
    main()
