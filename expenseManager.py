class Transaction:
    def __init__(self, identifier, date, amount, category, description):
        self.identifier = identifier
        self.date = date
        self.amount = amount
        self.category = category
        self.description = description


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
