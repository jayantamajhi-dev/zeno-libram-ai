# Day 2: Zeno Study Planner

## What I Built
Today Zeno became smarter. It now asks daily study hours and study days, calculates total study hours, and gives a suggestion based on daily hours.

## Concepts Learned

### Numbers and Calculation
Numbers are stored without quotes. Quotes make the value text, not a number. Python calculates the right side first, then stores the answer in the left variable. Multiply uses the * symbol.

### Number Input with int()
input() always gives text, even when the user types a number. int() converts that text into a real whole number so calculation works correctly.

### If-Else Decision
If-else checks a condition. If the condition is true, the if block runs. If false, the else block runs. Indent means the line is inside the block. Colon is required after the condition.

### Elif and Multiple Levels
Elif checks more conditions one by one. Python stops at the first true condition. Order matters, so bigger values should be checked first. The and operator needs both conditions to be true.

### Commenting Code for Testing
Ctrl + / comments selected lines in VS Code. Commented code is ignored by Python. This helps test a new feature without answering old questions again and again.

## Why This Matters for Zeno
A real assistant should not only print fixed lines. It should take user data, calculate, and give a useful suggestion. This is the first small decision engine of Zeno. Later the same logic will help in planning, routing, tool selection, and confidence checks.

## Bugs I Fixed
- I used total_study_hours in place of daily_study_hours, so output showed 28 hours daily. I fixed the variable name.
- I learned that hardcoded values make the planner fixed for everyone. User input makes it personal.
- I learned that extra conditions with and can be correct but not always needed when elif order already handles it.

## Test Results
- 7 hours: Excellent plan suggestion
- 5 hours: Strong plan suggestion
- 3 hours: Good start suggestion
- 1 hour: Too slow suggestion
- 5 hours for 6 days: 30 total hours

## Next Step
Next I will learn lists so Zeno can store and show multiple study tasks.