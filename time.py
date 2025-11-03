# Created on iPad.

F = int(input("What time is it? "))

if 5 <= F < 12:
    print("Morning")
elif 12 <= F < 17:
    print("Afternoon'") 
elif 17 <= F < 21:
    print("Evening")
elif 21 <= F < 24:
    print("Night")
elif 0<=F<=4:
    print("Night")