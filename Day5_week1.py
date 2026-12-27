skills = {
    "Python": 70,
    "Logical Thinking": 65,
    "Data Literacy": 80,
    "Problem Solving": 60
}

total = sum(skills.values())
average = total / len(skills)

print("--- Skill Assessment Report ---")

for skill, score in skills.items():
    if score >= 75:
        level = "Strong"
    elif score >= 60:
        level = "Average"
    else:
        level = "Needs Improvement"

    print(skill, ":", score, "-", level)

print("\nOverall Average:", average)

with open("learning_report.txt", "w") as file:
    file.write("Week 1 Baseline Report\n")

    for skill, score in skills.items():
        file.write(f"{skill}: {score}\n")

    file.write(f"Overall Average: {average}\n")

print("\nReport saved successfully!")
