import random


# Define your four functions here.
def no_param_no_return():
    print("Takes action and does work, but doesn’t return anything.")


def param_no_return(word):
    print(word * 3)


def param_and_return(num):
    return random.randint(0, num)


def no_param_return():
    return random.randint(1, 6)


# Build your menu loop here. These five lines belong inside it.
while True:
    print("1. No parameter, no return")
    print("2. Parameter, no return")
    print("3. Parameter and return")
    print("4. No parameter, return")
    print("Q. Quit")

    choice = input("Choose an option: ")
    if choice == "Q":
        print("Goodbye!")
        break

    elif choice == "1":
        no_param_no_return()

    elif choice == "2":
        short = input("Enter something short: ")
        param_no_return(short)

    elif choice == "3":
        num = int(input("Enter a number: "))
        result = param_and_return(num)
        print(f"Random number = {result}")

    elif choice == "4":
        result = no_param_return()
        print(f"Dice roll = {result}")
    else:
        print("Invalid choice")
