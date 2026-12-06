# What it is for: Gives a letter grade from a score
# What the function is used for: Picks a letter grade using if/elif/else

def grade(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    else:
        return "F"

s = int(input("Score? "))
print(grade(s))
