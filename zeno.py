# #day 1 code
# name= input("What is your name? ")
# city= input("What city do you live in? ")
# goal= input("What is your goal? ")
# print(f"My name is {name}. I live in {city}. My goal is to become an {goal}.")

# #Study Planner Feature
# daily_study_hours= int(input("How many hours do you plan to study daily? "))
# study_days = int(input("How many days do you plan to study? "))
# total_study_hours = daily_study_hours * study_days
# print(f"zeno study plan: {daily_study_hours} hours daily for {study_days} days = {total_study_hours} hours of study in total.")


# if daily_study_hours >= 6:
#     print("Zeno Suggestion: Excellent plan! Take breaks to avoid burnout.")

# elif daily_study_hours >= 4:
#     print("Zeno Suggestion: Strong plan. Keep consistency.")
# elif daily_study_hours >= 2:
#     print("Zeno Suggestion: Good start. Try to increase your study time gradually.")
# else:
#     print("Zeno Suggestion: Too slow. Start with at least 2 hours daily to see progress.")


# task_count = int(input("How many tasks do you want to add for today? "))
# task = []
# for i in range(task_count):
#     T= input(f"task {i+1} likho: ")
#     task.append(T)
# print("Your tasks for today are:")
# for i in range(len(task)):
#     print(f"{i+1}. {task[i]}")
# print(f"Total tasks: {len(task)}")

# completed_task = int(input("kaun sa task complete ho gaya?Number likho: "))
# if completed_task >= 1 and completed_task <= len(task):
#     index = completed_task - 1
#     removed_task = task.pop(index)
#     print(f"Task '{removed_task}' completed and removed from the list.")
#     print("Remaining tasks for today are:")
#     for i in range(len(task)):
#         print(f"{i+1}. {task[i]}")
#     print(f"Total remaining tasks: {len(task)}")
    
# else:
#     print("Invalid task number.")

import json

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
        for index, single_task in enumerate(task):
            if search_word in single_task["title"].lower():
                if single_task["done"]:
                    status = "[x]"
                else:
                    status = "[ ]"
                print(f"Task found: {index + 1}. {status} {single_task['title']}")
                found = True
        if not found:
            print("Task not found.")

def edit_task(task):
    if not task:
        print("No tasks to edit.")
        return

    try:
        edited_task = int(input("Kaun sa task edit karna hai? Number likho: "))
        if edited_task >= 1 and edited_task <= len(task):
            index = edited_task - 1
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

def delete_task(task):
    if not task:
        print("No tasks to delete.")
        return

    try:
        deleted_task = int(input("Kaun sa task delete karna hai? Number likho: "))
        if deleted_task >= 1 and deleted_task <= len(task):
            index = deleted_task - 1
            removed_task = task.pop(index)
            print(f"Task '{removed_task['title']}' deleted from the list.")
        else:
            print("Invalid task number, please enter a number between 1 and", len(task))
    except ValueError:
        print("Invalid input. Please enter a valid number.")

def save_tasks(task):
    with open("tasks.json", "w") as file:
        json.dump(task, file,)

def load_tasks():
    try:
        with open("tasks.json", "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []

task = load_tasks()

def add_task(task):
    T = input("Task likho: ").strip()
    if T == "":
        print("Task cannot be empty.")
    else:
        task.append({"title": T, "done": False})
        print(f"Task '{T}' added to the list.")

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
        completed_task = int(input("Kaun sa task complete ho gaya? Number likho: "))
        if completed_task >= 1 and completed_task <= len(task):
            index = completed_task - 1

            if task[index]["done"]:
                print(f"Task '{task[index]['title']}' already completed hai.")
            else:
                task[index]["done"] = True
                print(f"Task '{task[index]['title']}' completed.")
        else:
            print("Invalid task number, please enter a number between 1 and", len(task))
            
    except ValueError:
        print("Invalid input. Please enter a valid number.")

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


