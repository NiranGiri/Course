pin = "1234"
tries = 0
while tries < 3:
    guess = input("PIN: ")
    tries += 1
    if guess == pin:
        print("Welcome!")
        break
    print("Wrong PIN")
else:
    print("Card blocked")