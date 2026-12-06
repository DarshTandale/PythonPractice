# What it is for: Checks if a year is a leap year
# What the function is used for: Checks leap year rules using and/or

def is_leap(y):
    return (y % 4 == 0 and y % 100 != 0) or (y % 400 == 0)

year = int(input("Year? "))
print(is_leap(year))
