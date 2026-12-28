#day 1 code
name= input("What is your name? ")
city= input("What city do you live in? ")
goal= input("What is your goal? ")
print(f"My name is {name}. I live in {city}. My goal is to become an {goal}.")

#Study Planner Feature
daily_study_hours= int(input("How many hours do you plan to study daily? "))
study_days = int(input("How many days do you plan to study? "))
total_study_hours = daily_study_hours * study_days
print(f"zeno study plan: {daily_study_hours} hours daily for {study_days} days = {total_study_hours} hours of study in total.")


if daily_study_hours >= 6:
    print("Zeno Suggestion: Excellent plan! Take breaks to avoid burnout.")

elif daily_study_hours >= 4:
    print("Zeno Suggestion: Strong plan. Keep consistency.")
elif daily_study_hours >= 2:
    print("Zeno Suggestion: Good start. Try to increase your study time gradually.")
else:
    print("Zeno Suggestion: Too slow. Start with at least 2 hours daily to see progress.")