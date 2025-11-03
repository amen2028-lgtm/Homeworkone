# Created on iPad.

# Created on iPad.
Z = int(input("Enter your age: "))

if 0 <= Z < 13:
    print("You're a child")
elif 12 < Z <= 17:
    print("You're a teenager")
elif 17 < Z <= 64:
    print("You're an Adult")
elif Z >= 65:
    print("You're a senior")
else:
    print("invalid")