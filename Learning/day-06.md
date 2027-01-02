# Day 6 Summary

## What We Built

- Moved the whole menu loop into a `main()` function and started it with the `if __name__ == "__main__":` guard.
- Made the program survive a corrupted `tasks.json` file instead of crashing.
- Added a due date to tasks. It is stored as text in `YYYY-MM-DD` format, or `None` when there is no due date.
- Added an overdue filter: tasks whose due date has passed and which are not done yet.
- Added a today filter: tasks due today which are still pending.
- Added sort by due date, with a choice between priority sort and due date sort. Tasks without a due date go to the end.
- Tested that the old priority sort still works after the change. This is called a regression test.

## What We Learned

- Defining a function and calling a function are two different things. Python never runs a function on its own.
- The `if __name__ == "__main__":` guard is the entry point. It runs `main()` only when the file is run directly, not when it is imported.
- `try` and `except` let the program handle a known problem, like a missing file or broken JSON, and keep running with a safe fallback.
- Dates should be stored in one fixed format. `YYYY-MM-DD` text can be converted back into a real date with `date.fromisoformat()`.
- Old saved data may not have a new key. Using `.get("due_date")` avoids a crash when the key is missing.
- Comparing dates works like comparing numbers. `<` means before, `==` means same day.
- `sort(key=...)` takes a function and calls it on every item to decide the order. The function name is written without brackets.
- `date.max` is the biggest date Python knows. Returning it for missing dates pushes those items to the end of a sort.

## Implementation

These recipes use a library book example, so the same pattern can be reused anywhere.

### 1. Entry point with main()

```python
def main():
    print("Welcome")
    while True:
        choice = input("Enter your choice: ").strip()
        if choice == "9":
            break

if __name__ == "__main__":
    main()
```

Keep the loop inside `main()`. Call `main()` only inside the guard at the bottom.

### 2. Safe JSON loading

```python
import json

def load_books():
    try:
        with open("books.json", "r") as file:
            return json.load(file)
    except FileNotFoundError:
        return []
    except json.JSONDecodeError:
        print("Error: books.json is corrupted. Starting with an empty list.")
        return []
```

Recipe: try to open and load. If the file does not exist, return an empty list. If the JSON is broken, warn the user and return an empty list. The program keeps running either way.

### 3. Taking and validating a date

```python
from datetime import date

return_date_input = input("Enter return date (YYYY-MM-DD) or leave blank: ").strip()
if return_date_input:
    try:
        date.fromisoformat(return_date_input)
        return_date = return_date_input
    except ValueError:
        print("Invalid date format. Please use YYYY-MM-DD.")
        return
else:
    return_date = None
```

Recipe: blank input means no date, store `None`. If the user typed something, test it with `date.fromisoformat()`. If it raises `ValueError`, stop and warn. Store the original text, because JSON cannot store a date object directly.

### 4. Showing a date that may be missing

```python
return_date = book.get("return_date")
return_text = return_date if return_date else "No return date"
print(f"{book['title']} - Return: {return_text}")
```

Recipe: always read a possibly missing key with `.get()`. Then pick display text with a one line if else.

### 5. Filtering by date

```python
overdue = []
for number, book in enumerate(books, start=1):
    return_date = book.get("return_date")
    if return_date:
        try:
            return_date_obj = date.fromisoformat(return_date)
            if return_date_obj < date.today() and not book["returned"]:
                overdue.append((number, book))
        except ValueError:
            print(f"Invalid date for '{book['title']}'. Skipping.")
```

Recipe: loop with `enumerate(..., start=1)` so the original number is saved with the item as a pair. Convert the stored text back into a date. For overdue use `< date.today()`. For due today use `== date.today()`. In both cases add `and not book["returned"]`, because finished work should not appear in a pending list.

### 6. Sorting by date

```python
def return_date_key(book):
    return_date = book.get("return_date")
    if return_date:
        try:
            return date.fromisoformat(return_date)
        except ValueError:
            return date.max
    return date.max

books.sort(key=return_date_key)
```

Recipe: the key function takes one item and returns the value to sort by. Real dates return themselves. Missing or invalid dates return `date.max`, so they sink to the end. Write `key=return_date_key` without brackets, because sort will call the function itself for every item.

## Mistakes I Made

- I forgot to press Ctrl + S, so the program kept running the old code. The prompt still showed `undon` and the date did not appear, even though my edited code was correct.
- I wrote the due date sort function but never called it. The menu kept calling the old sort function, so only priority sort ever ran.
- I forgot the done check in the today filter, so a completed task due today would still show in the today list.
- I left a duplicate print line in the sort function, so the sorted message appeared twice.

## Bugs Fixed

- The program no longer crashes when `tasks.json` contains broken JSON. It warns and starts with an empty list.
- Old tasks without a `due_date` key no longer crash the display, because the date is read with `.get()`.
- Completed tasks no longer appear in the overdue filter.
- Completed tasks no longer appear in the today filter.
- Sort by due date now actually runs, because the sort menu asks for a choice and calls the due date sort function.
- Invalid stored dates are skipped safely in filters and treated as far future in sorting, instead of crashing.

## Next Step

Day 7 will introduce classes. The task dictionary will slowly turn into a proper `Task` class, so data and behaviour live together in one place.