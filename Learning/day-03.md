# Day 3: Task List Menu

## What I Built

Today I upgraded Zeno from a simple program into a small menu-based task manager.

The program can:

- Add a task
- View all tasks in a numbered list
- Complete a task and remove it from the list
- Handle an invalid task number
- Handle an invalid menu choice
- Exit when the user chooses option 4

## Concepts Learned

### List

A list stores multiple values in one variable.

```python
task = []
```

### append()

`append()` adds a new item at the end of a list.

```python
task.append(T)
```

### Index

List counting starts from 0. The first task is at index 0, the second task is at index 1.

Because users see task numbers starting from 1, I used `i + 1` while printing the list.

### len()

`len()` tells the total number of items in a list.

```python
print(len(task))
```

### For Loop and range()

A `for` loop repeats the same work multiple times.

```python
for i in range(len(task)):
    print(f"{i+1}. {task[i]}")
```

`range(3)` gives 0, 1, and 2. It does not include 3.

### pop()

`pop()` removes an item from a list using its index and returns the removed item.

```python
removed_task = task.pop(index)
```

If the user selects task number 2, the Python index is 1, so I used:

```python
index = completed_task - 1
```

### Validation

Before removing a task, the program checks whether the task number is valid.

```python
if completed_task >= 1 and completed_task <= len(task):
```

This prevents the program from crashing when the user enters a wrong number like 0 or 10.

### While Loop Menu

`while True` keeps the menu running again and again.

`break` stops the loop when the user chooses Exit.

The menu choice is stored as a string, so the program compares it with `"1"`, `"2"`, `"3"`, and `"4"`.

## Mistakes I Made

- I selected the old code, pressed Ctrl + / to comment it, and then pressed Enter. The selected code disappeared. I recovered it with Ctrl + Z.
- I first wrote `completed_task > 1`, which made task number 1 invalid. I fixed it to `completed_task >= 1`.
- I printed the remaining tasks before the completed message. I fixed the order.

## Git

Today I practiced the full Git flow slowly:

- `git status` to see changed files
- `git add zeno.py` to prepare the file for commit
- `git commit -m "Day 3: Add task list menu"` to create a save point
- `git push` to upload the commit to GitHub

Commit: `771fe99`

## Next Step

On Day 4, I will continue improving Zeno step by step and learn the next Python concept through the project.