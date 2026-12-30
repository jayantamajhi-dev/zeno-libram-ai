# Day 4: Functions and JSON Storage

## What We Built

Zeno is now a proper task manager. It cleans input, does not crash on wrong input, marks tasks done instead of deleting them, and saves tasks in a JSON file so they come back after restarting the program.

## What We Learned

- `.strip()` removes extra spaces from both ends of a string, not from the middle
- Empty string check stops blank tasks from being added
- `try-except` catches errors instead of crashing the program
- `ValueError` comes when a value is wrong, like `int("abc")`
- Dictionary stores multiple details of one task together
- `False` and `True` can track whether a task is done
- Function is a named packet of code, made with `def` and used by calling it
- Parameter is what we give to a function, `return` is what it gives back
- JSON file can save a list of dictionaries as text
- `.gitignore` tells Git to ignore personal data files

## Implementation

Clean input and stop empty task:

```python
T = input("Task likho: ").strip()
if T == "":
    print("Task cannot be empty.")
```

Stop crash on wrong input:

```python
try:
    completed_task = int(input("Kaun sa task complete ho gaya? Number likho: "))
except ValueError:
    print("Invalid input. Please enter a valid number.")
```

Store a task as dictionary:

```python
task.append({"title": T, "done": False})
```

Read task title and mark it done:

```python
print(task[i]['title'])
task[index]["done"] = True
```

Make a function and call it:

```python
def add_task(task):
    # task add karne wala code

add_task(task)
```

Save tasks in JSON file:

```python
import json

def save_tasks(task):
    with open("tasks.json", "w") as file:
        json.dump(task, file)
```

Load tasks from JSON file:

```python
def load_tasks():
    try:
        with open("tasks.json", "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []

task = load_tasks()
```

Ignore personal data file in Git:

```text
tasks.json
```

## Mistakes I Did

- I forgot the validation `else` twice, so wrong task numbers printed nothing
- I first made `view_tasks` without giving it the task list
- I placed save after viewing tasks instead of after completing a task
- I thought `.strip()` would remove the space between name and surname

## Next Step

Continue improving Zeno with the next Python concept, one brick at a time.