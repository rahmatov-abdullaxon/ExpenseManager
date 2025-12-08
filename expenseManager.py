def main():
    while True:
        print("Welcome to Expense Manager")
        print("Add transactions")
        print("View transactions")
        print("Update transactions")
        print("Delete transactions")
        print("Exit")

        action = input("What do you want to do?: ")

        if action == "Exit":
            break


if __name__ == "__main__":
    main()
