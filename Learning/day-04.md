# Day 4: Functions and JSON Storage

## What I Built

Zeno is now a proper task manager. It cleans input, does not crash on wrong input, marks tasks done, and saves tasks in a JSON file so they come back after restarting the program.

## Concepts Learned

- `.strip()` removes extra spaces from both ends of a string
- Empty input check with `if T == ""`
- `try-except` with `ValueError` stops crashes on wrong input
- Dictionary stores task title and done status together
- Changing `done` from `False` to `True` marks a task complete
- Functions with `def`, parameter, call and `return`
- `json.dump()` saves data to a file, `json.load()` reads it back
- `FileNotFoundError` handling when the file does not exist yet
- `.gitignore` keeps personal data files out of GitHub

## One Mistake

I forgot the validation `else` twice, so wrong task numbers printed nothing. I also placed save after viewing tasks instead of after completing a task.

## Next Step

Continue improving Zeno with the next Python concept, one brick at a time.