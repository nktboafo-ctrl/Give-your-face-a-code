# Grade checker
# Takes scores for three courses, prints each letter grade and pass or fail,
# then prints the average and an overall verdict.

print("=== Grade Checker ===")


score1 = float(input("Enter score for MATH121: "))
score2 = float(input("Enter score for CS111: "))
score3 = float(input("Enter score for FDE 1: "))

print()
print("--- Results ---")

#  course 1 grade and pass/fail
if score1 >= 80:
    grade1 = "A"
elif score1 >= 70:
    grade1 = "B"
elif score1 >= 60:
    grade1 = "C"
elif score1 >= 50:
    grade1 = "D"
else:
    grade1 = "F"

if score1 >= 50:
    result1 = "Pass"
else:
    result1 = "Fail"

print("MATH121:", score1, "Grade:", grade1, result1)

#  course 2 grade and pass/fail
if score2 >= 80:
    grade2 = "A"
elif score2 >= 70:
    grade2 = "B"
elif score2 >= 60:
    grade2 = "C"
elif score2 >= 50:
    grade2 = "D"
else:
    grade2 = "F"

if score2 >= 50:
    result2 = "Pass"
else:
    result2 = "Fail"

print("CS111:", score2, "Grade:", grade2, result2)

#course 3 grade and pass/fail
if score3 >= 80:
    grade3 = "A"
elif score3 >= 70:
    grade3 = "B"
elif score3 >= 60:
    grade3 = "C"
elif score3 >= 50:
    grade3 = "D"
else:
    grade3 = "F"

if score3 >= 50:
    result3 = "Pass"
else:
    result3 = "Fail"

print("FDE 1:", score3, "Grade:", grade3, result3)

# Average
average = (score1 + score2 + score3) / 3

print()
print("Average:", round(average, 2))

# Step 6: overall verdict
if score1 >= 50 and score2 >= 50 and score3 >= 50:
    print("Verdict: You passed all three courses. Well done!")
elif average >= 50:
    print("Verdict: Your average is a pass, but you failed at least one course.")
else:
    print("Verdict: Overall fail. Your average is below 50.")