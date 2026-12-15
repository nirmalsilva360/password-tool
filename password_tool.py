import random

lowercase = "abcdefghijklmnopqrstuvwxyz"
uppercase = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
digits = "0123456789"
symbols = "!@#$%^&*"

print("\n")
print("█▀█ ▄▀█ █▀ █▀ █░█░█ █▀█ █▀█ █▀▄   ▀█▀ █▀█ █▀█ █░░")
print("█▀▀ █▀█ ▄█ ▄█ ▀▄▀▄▀ █▄█ █▀▄ █▄▀   ░█░ █▄█ █▄█ █▄▄")
print("--------------------------------------------------------")
print("1.Check Password Strength")
print("2.Generate a Password")
print("--------------------------------------------------------")
choice = input("Select Option: ")

if choice == "1":
    password = input("Enter a password to check: ")

    has_lower = False
    has_upper = False
    has_digit = False
    has_symbol = False

    for char in password:
        if char in lowercase:
            has_lower = True
        elif char in uppercase:
            has_upper = True
        elif char in digits:
            has_digit = True
        elif char in symbols:
            has_symbol = True

    score = 0
    if len(password) >= 8:
        score = score + 1
    if has_lower:
        score = score + 1
    if has_upper:
        score = score + 1
    if has_digit:
        score = score + 1
    if has_symbol:
        score = score + 1

    print("Score:", score, "/ 5")
    if score <= 2:
        print("Strength: Weak")
    elif score <= 4:
        print("Strength: Medium")
    else:
        print("Strength: Strong")

elif choice == "2":
    length = int(input("How many characters? (e.g. 12): "))
    all_chars = lowercase + uppercase + digits + symbols

    password = ""
    for i in range(length):
        password = password + random.choice(all_chars)

    print("Password Generated!\n>>> ",password)

else:
    print("Invalid Choice..")
