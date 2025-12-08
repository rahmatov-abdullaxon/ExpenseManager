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
    return str(identifier)


def find_transaction(transactions, identifier):
    for transaction in transactions:
        if transaction.identifier == identifier:
            return transaction
    return None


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


def update_transaction(transactions, identifier):
    transaction = find_transaction(transactions, identifier)
    date = input("Enter transaction date: ")
    transaction.date = date
    amount = float(input("Enter amount: "))
    transaction.amount = amount
    category = input("Enter category: ")
    transaction.category = category
    description = input("Enter description: ")
    transaction.description = description
    print("Done")


def delete_transaction(transactions, identifier):
    transaction = find_transaction(transactions, identifier)
    transactions.remove(transaction)
    print("Done")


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

        if action == "Update transactions":
            identifier = input("Enter transaction identifier: ")
            update_transaction(transactions, identifier)

        if action == "Delete transactions":
            identifier = input("Enter transaction identifier: ")
            delete_transaction(transactions, identifier)


if __name__ == "__main__":
    main()
