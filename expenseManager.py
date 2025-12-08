import uuid


class Transaction:
    def __init__(self, identifier, date, amount, category, description):
        self.identifier = identifier
        self.date = date
        self.amount = amount
        self.category = category
        self.description = description


def unique_identifier():
    identifier = uuid.uuid4()
    return identifier


def add_transaction(transactions):

    print("Enter details")
    identifier = unique_identifier()
    date = input("Enter transaction date: ")
    amount = float(input("Enter amount: "))
    category = input("Enter category: ")
    description = input("Enter description: ")
    transaction = Transaction(identifier, date, amount, category, description)
    transactions.append(transaction)
    print("Done")


def view_transaction(transactions):
    for transaction in transactions:
        print(f"{transaction.identifier}, {transaction.date}, {transaction.amount}, {transaction.category}, {transaction.description}")
    print("End")


def main():

    transactions = []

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

        if action == "Add transactions":
            add_transaction(transactions)

        if action == "View transactions":
            view_transaction(transactions)


if __name__ == "__main__":
    main()
