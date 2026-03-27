#  if elif else

number = int(input("Enter a number: "))

if number % 3 == 0 and number % 5 == 0:
    print("Fizz Buzz")
elif number % 3 == 0:
    print("Fizz")
elif number % 5 == 0:
    print("Buzz")
else:
    print(number)

# # Second challenge
# for number in range(1, 51, 1):
#     if number % 2 ==0 and number % 7 == 0:
#         print("even lucky")
#     elif number % 2 == 0:
#         print("even")
#     elif number % 7 == 0:
#         print("lucky")
#     else:
#         print(number)

# 12 months of the year
def year():
    months = ["January", "February", "March", "April","May", "June", "July", "August", "September", "October", "November", "December"]
    for month in months:
        print(month)
year()

