# if-elif-else statements
marks = 78

# if condition
if marks >= 0 and marks <= 30:
    print("You failed")
# elif condition 1
elif marks > 30 and marks <= 50:
    print("Below average")
# elif condition 2
elif marks >50 and marks <= 70:
    print("Average")
# elif condition 3
elif marks >70 and marks <= 90:
    print("Above average")
# elif condition 4
elif marks > 90 and marks <= 100:
    print("Excellent")
# else
else:
    print("invalid marks")