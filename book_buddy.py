import math
name = input("What's your name? ")
book = input("What are you reading? ")
total = int(input("How many pages does it have? "))
page = int(input("What page are you on? "))
left = total - page
dailypage = int(input("How many pages do you read per day? "))
if dailypage == 0:
    print("That's not possible silly! You have to read at least one page a day!")
elif page>= total:
    print("You already finished the book!")
else:
    days = math.ceil(left / dailypage)
    print("Hi", name + "! You have", left,"pages left in",book,"You'll finish in",days,"days")
input("Press Enter to close ")
