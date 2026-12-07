AGE_LIMIT = 18


def can_enter(age):
    if age >= AGE_LIMIT:
        return True
    else:
        return False


def main():
    friends = int(input("How many friends? "))
    count_in = 0
    for i in range(friends):
        name = input("Name: ")
        age = int(input("Age: "))

        if can_enter(age):
            print(f"Come on in, {name}!")
            count_in = count_in + 1
        else:
            print(f"Sorry, {name}, maybe next year.")
    print(f"{count_in} of {friends} got into the show.")


if __name__ == "__main__":
    main()