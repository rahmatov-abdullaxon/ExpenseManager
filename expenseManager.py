import uuid
from datetime import date


class Transaction:
    def __init__(self, identifier, transaction_date, amount, category,
                 description):
        self.identifier = identifier
        self.transaction_date = transaction_date
        self.amount = amount
        self.category = category
        self.description = description


def unique_identifier():
    identifier = uuid.uuid4()
    return str(identifier)


def remove_blank():
    return input().strip()


def mandatory_input():
    while True:
        user_input = remove_blank()
        if user_input:
            return user_input
        print("Enter an input")


def get_float():
    while True:
        user_input = remove_blank()
        if user_input:
            try:
                return float(user_input)
            except ValueError:
                print("Enter a valid number. For example: 37.19")


def convert_date(user_input):
    return date.fromisoformat(user_input)


def get_date():
    while True:
        user_input = remove_blank()
        try:
            return convert_date(user_input)
        except ValueError:
            print("Enter a valid date in the format YYYY-MM-DD")


def find_transaction(transactions, identifier):
    for transaction in transactions:
        if transaction.identifier == identifier:
            return transaction
    return None


def add_transaction(transactions):

    print("Enter details")
    identifier = unique_identifier()
    print("Enter transaction date")
    transaction_date = get_date()
    print("Enter amount")
    amount = get_float()
    print("Enter category")
    category = mandatory_input()
    print("Enter description")
    description = mandatory_input()
    transaction = Transaction(
        identifier,
        transaction_date,
        amount,
        category,
        description
    )
    transactions.append(transaction)
    print("Done")


def view_transaction(transactions):
    for transaction in transactions:
        print(
            f"{transaction.identifier}, "
            f"{transaction.transaction_date}, "
            f"{transaction.amount}, "
            f"{transaction.category}, "
            f"{transaction.description}"
        )
    print("End")


def update_transaction(transactions, identifier):

    transaction = find_transaction(transactions, identifier)
    print("Enter transaction date")
    transaction_date = get_date()
    transaction.transaction_date = transaction_date
    print("Enter amount")
    amount = get_float()
    transaction.amount = amount
    print("Enter category")
    category = mandatory_input()
    transaction.category = category
    print("Enter description")
    description = mandatory_input()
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
