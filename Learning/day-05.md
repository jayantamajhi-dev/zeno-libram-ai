# Day 5 - Delete, Edit, Search, Filter, Priority, Sort

## What We Built

- Delete task feature
- Edit task feature
- Search task feature
- Filter tasks by done or undone status
- Priority for every task: high, medium, or low
- Sort tasks by priority
- A helper function for taking a valid task number from the user
- Code cleanup: removed old commented code, fixed function order, fixed names
- Renamed the list from `task` to `tasks`, because it holds many tasks

Zeno can now add, view, complete, delete, edit, search, filter, and sort tasks. Tasks are saved in `tasks.json`, so they come back when the program starts again.

## What Did We Learn

### 1. enumerate

`enumerate` gives the number and the item together in a loop.

```python
for number, single_task in enumerate(tasks, start=1):
    print(number, single_task["title"])
```

- `number` gets 1, 2, 3
- `single_task` gets one task at a time
- `start=1` is needed because users count from 1, not from 0
- This replaces the longer `range(len(tasks))` pattern

### 2. Deleting with pop

`pop(index)` removes an item from a list and also returns it.

```python
removed_task = tasks.pop(index)
print(removed_task["title"])
```

Because it returns the removed item, we can show its name in the message.

Important: after deleting one item, the items below it shift up. Their numbers change.

### 3. Changing a value inside a dictionary

```python
single_task["title"] = new_title
```

Only the title changes. Other values in the same dictionary, like `done`, stay as they were.

This is the same idea used in mark done. There we changed `done`. Here we changed `title`.

### 4. Searching with `in` and `lower`

`in` asks whether a small word exists inside a bigger word.

```python
print("chai" in "chai practice")    # True
print("coffee" in "chai practice")  # False
```

`lower()` makes all letters small.

```python
print("DSA Practice".lower())  # dsa practice
```

When both sides are made small, `dsa`, `DSA`, and `Dsa` all match the same task.

### 5. The found flag

When searching, we need to know whether anything matched.

```python
found = False

for single_task in tasks:
    if search_word in single_task["title"].lower():
        print(single_task["title"])
        found = True

if not found:
    print("Task not found.")
```

The not found message must come after the loop, only once. If it is inside the loop, it will print for every task that does not match.

### 6. Returning a value from a function

`print` only shows something on the screen. `return` sends a value back to the caller and stops the function there.

```python
def get_number():
    return 5

number = get_number()
```

Here `number` becomes 5.

We also learned `None`, which means nothing was found or nothing valid was given.

### 7. Checking for None

```python
if index is not None:
    print(tasks[index])
```

We cannot write `if index:` here, because the first task has index 0, and Python treats 0 as false. The first task would never work.

### 8. Default value in a function

```python
def get_task_index(tasks, prompt="Which task? Write the number: "):
    ...
```

If the caller gives a prompt, that prompt is used. If the caller gives nothing, the default prompt is used.

### 9. List comprehension

A list comprehension is a loop and a condition written in one line.

```python
pending = [single_task for single_task in tasks if not single_task["done"]]
```

Read it like this:

1. Take every task one by one
2. Keep only the tasks where the condition is true
3. Put the kept tasks into a new list

### 10. Keeping the original number with a pair

In filter, keeping only the task loses its original number. So we keep a pair of number and task.

```python
filtered = [
    (number, single_task)
    for number, single_task in enumerate(tasks, start=1)
    if not single_task["done"]
]
```

Later we open the pair in the loop:

```python
for number, single_task in filtered:
    print(number, single_task["title"])
```

This way, if Python revision is task number 2 in the full list, it still shows as number 2 in the filtered list.

### 11. One-line if else

```python
status = "[x]" if single_task["done"] else "[ ]"
```

This does the same work as a four-line if else, but in one line.

### 12. Reading a dictionary safely with get

```python
priority = single_task.get("priority", "medium")
```

This means:

- Look for `priority` in the dictionary
- If it exists, give its value
- If it does not exist, give `medium`
- Do not crash

This was needed because old tasks were created before priority existed. They have no `priority` key.

### 13. Sorting with a number map and lambda

Python sorts words by letters. For priority, that gives the wrong order: high, low, medium.

So we give each priority a number:

```python
priority_order = {"high": 1, "medium": 2, "low": 3}
```

Smaller number comes first.

```python
tasks.sort(key=lambda single_task: priority_order.get(single_task.get("priority", "medium"), 2))
```

- `.sort()` changes the list in place
- `key=` tells Python what to sort by
- `lambda single_task: ...` is a small function without a name
- It takes one task and returns the number for its priority
- Sort uses that number to arrange the list

### 14. Naming rule

- A function name says what work it does: `complete_task`, `delete_task`, `edit_task`
- A variable name says what is inside the box: `complete_task_number`, because the box holds a number, not a task
- A list holding many tasks should be named `tasks`, not `task`
- One task taken out of the list can be named `single_task`

## How to Implement

This is the reusable recipe. The same pattern can be used for other features and other projects.

### General recipe for any new feature

1. Make one function for the feature
2. Give it the data it needs in brackets
3. Check the empty case first and return early
4. Take input from the user
5. Clean the input with `.strip()`, and `.lower()` if letter case should not matter
6. Validate the input before changing any data
7. Change the data only after validation passes
8. Print a clear message saying what happened
9. Connect the function to the menu
10. Save only if the data changed. Do not save after view, search, or filter
11. Test four cases: correct input, wrong input, empty input, and restart the program to check saved data

### How to implement delete

1. Check whether the list is empty. If yes, print a message and return
2. Ask the user for the task number
3. Convert the input to `int` inside `try`
4. If the user typed letters, catch `ValueError` and print an invalid input message
5. Check the number is between 1 and `len(tasks)`
6. Convert the user number to an index: `index = number - 1`
7. Remove the item with `removed_task = tasks.pop(index)`
8. Print the removed task name
9. Save the list

Remember: after deletion, numbers below shift up.

### How to implement edit

1. Check whether the list is empty
2. Ask for the task number and validate it
3. Convert the number to an index
4. Ask for the new value
5. Clean it with `.strip()`
6. If the new value is empty, print a warning and do not change the old value
7. If it is valid, change only that key in the dictionary
8. Print a success message
9. Save the list

The same recipe works for editing a title, a name, a price, or any other field.

### How to implement search

1. Check whether the list is empty
2. Ask for the search word
3. Clean it with `.strip().lower()`
4. If the search word is empty, print a warning and return. An empty word exists inside every word in Python, so `"" in "DSA"` is True
5. Set `found = False`
6. Loop with `enumerate(tasks, start=1)` so the original number is available
7. Check `if search_word in single_task["title"].lower()`
8. If it matches, print number, status, title, and priority, and set `found = True`
9. After the loop, if `found` is still False, print not found once
10. Do not save, because search does not change data

### How to implement a helper function

Use a helper when the same code is written in three or more places.

Our helper contract:

- Input: the task list and a prompt message
- Output: a valid index, or `None` if the input was wrong or the list was empty

Steps inside the helper:

1. If the list is empty, print a message and return `None`
2. Ask for the number using the prompt
3. Convert it to `int` inside `try`
4. If conversion fails, print invalid input and return `None`
5. If the number is outside the range, print invalid number and return `None`
6. If the number is valid, return `number - 1`

Steps in the caller:

1. Call the helper and store the answer in `index`
2. Check `if index is not None`
3. Only then do the real work: complete, delete, or edit

Each caller passes a different prompt, so the user knows what the number is for.

### How to implement filter

1. Check whether the list is empty
2. Ask the user what to filter by
3. Clean the answer with `.strip().lower()`
4. If the answer is not one of the allowed options, print invalid and return
5. Build the filtered list with a list comprehension
6. Keep `(number, single_task)` pairs so the original number is not lost
7. Store the chosen list in one variable, like `filtered`
8. Do not wrap the chosen list inside another list. `filtered = undone` is correct. `filtered = [undone]` makes a list inside a list
9. If `filtered` is empty, print a message saying no such tasks were found
10. Loop over `filtered`, open each pair, and print number, status, title, and priority
11. Do not save, because filter does not change data

### How to add a new field to old data

This is important for real projects. Old saved data will not have the new field.

1. Ask for the new field value when creating a new item
2. Clean the input with `.strip().lower()`
3. Validate it against allowed values
4. If it is invalid, print a message and use a safe default value
5. Only after validation, add the item with the new field inside the dictionary
6. When reading the field anywhere, use `.get("priority", "medium")` instead of `["priority"]`
7. This way old items do not crash the program

Order matters: ask, validate, then store. If we store first and validate later, the wrong value is already saved inside the dictionary.

### How to implement sort by a category

1. Check whether the list is empty
2. Make a dictionary that gives each category a number, smallest first
3. Use `.sort(key=lambda item: ...)` to sort the list in place
4. Inside the lambda, read the category safely with `.get()`
5. Convert the category to its number using the number dictionary
6. After sorting, print a message and show the list
7. Save, because the order of the list changed

The same recipe works for sorting by priority, size, level, or status.

### How to wire a feature into the menu

1. Print the new menu option
2. Increase the exit number if needed
3. Add an `elif` branch for the new choice
4. Call the feature function inside that branch
5. Save after the call only if the feature changes data
6. Keep the final `else` for invalid choice

## Mistakes I Made

- I forgot that tasks are now loaded from the file. When old tasks appeared, I added the same tasks again and created duplicates
- I reused the name `task` inside the loop, which hid the list name
- I placed the not found message inside the search loop, so it printed again and again
- I changed code but forgot to press Ctrl + S, so the program ran the old code. This happened more than once
- I tested empty input at the wrong place many times, sometimes at the menu and sometimes at the task number
- I renamed the function and the variable in the wrong direction. The function became `complete_task_number` and the variable stayed old
- I built filter with a normal loop first, so list comprehension was not practiced
- When I used list comprehension, I lost the original task number
- I wrapped the filtered list inside another list, making a list inside a list
- I added the task before asking for priority, when the `priority` variable did not exist yet
- I validated priority after adding the task, so the wrong priority was stored
- I read priority with `single_task["priority"]`, which crashes on old tasks
- I deleted the same number twice. The second time, the task that shifted into that number also got deleted

## Bugs Fixed

| Bug | Cause | Fix |
| --- | --- | --- |
| Duplicate tasks appeared | Old tasks were loaded from file and I added them again | Understood load behavior and deleted duplicates |
| Search printed not found before finding the task | Not found message was inside the loop | Used a `found` flag and printed after the loop |
| Search printed not found two times | Message printed once for every task | Printed only once after the full loop |
| Empty search matched a task | Empty word exists inside every word | Added empty check before searching |
| Program behaved like old code | File was not saved with Ctrl + S | Saved the file before running again |
| Edit printed invalid message two times | Helper printed it and edit function printed it again | Removed the extra else block from edit |
| Same prompt for complete, delete, and edit | Helper used one default prompt everywhere | Passed a different prompt from each caller |
| Filter showed wrong number | New filtered list started numbering from 1 | Kept number and task as a pair |
| Filter stayed silent when nothing matched | Empty filtered list was not checked | Added empty check with a message |
| List inside a list | Chosen list was wrapped in square brackets | Removed the outer brackets |
| Priority variable error | Task was added before priority was asked | Asked priority before adding the task |
| Wrong priority got stored | Validation happened after append | Moved validation before append |
| Old tasks could crash the program | Old tasks had no priority key | Read priority with `.get("priority", "medium")` |
| Sort showed nothing on screen | Sorted list was not printed | Added a message and called `view_tasks` after sorting |

## Next Step

- Read this summary before starting Day 6
- The task part of Zeno looks complete for now
- The next brick will be decided on Day 6
- Remember the working order: change code, press Ctrl + S, test, commit, push