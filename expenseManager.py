import csv
from uuid import uuid4
from datetime import date


class Transaction:
    def __init__(
            self,
            identifier,
            transaction_date,
            amount,
            category,
            description
    ):
        self.identifier = identifier
        self.transaction_date = transaction_date
        self.amount = amount
        self.category = category
        self.description = description


def unique_identifier():
    identifier = uuid4()
    return str(identifier)


def remove_blank(instruction):
    return input(instruction).strip()


def get_input(instruction):
    while True:
        user_input = remove_blank(instruction)
        if user_input:
            return user_input
        print("You must write something")


def get_float(instruction):
    while True:
        user_input = get_input(instruction)
        if user_input:
            try:
                return float(user_input)
            except ValueError:
                print("Enter a valid number. For example: 37.19")


def convert_date(user_input):
    return date.fromisoformat(user_input)


def get_date(instruction):
    while True:
        user_input = get_input(instruction)
        try:
            return convert_date(user_input)
        except ValueError:
            print("Enter a valid date in the format YYYY-MM-DD")


def add_transaction(transactions):

    print("Enter details")
    identifier = unique_identifier()
    transaction_date = get_date("Enter transaction date in YYYY-MM-DD: ")
    amount = get_float("Enter amount: ")
    category = get_input("Enter category: ")
    description = get_input("Enter description: ")
    transaction = Transaction(
        identifier,
        transaction_date,
        amount,
        category,
        description
    )
    transactions.append(transaction)
    print("Transaction is added")


def view_transaction(transactions):
    if not transactions:
        print("There are no transactions")
        return
    for transaction in transactions:
        print(
            f"Identifier: {transaction.identifier}, "
            f"Date: {transaction.transaction_date}, "
            f"Amount: {transaction.amount}, "
            f"Category: {transaction.category}, "
            f"Description: {transaction.description}, "
        )
    print("End")


def find_transaction(transactions, identifier):
    for transaction in transactions:
        if transaction.identifier == identifier:
            return transaction
    return None


def get_transaction(transactions, identifier):
    transaction = find_transaction(transactions, identifier)
    if not transaction:
        print("Transaction is not found")
        return None
    return transaction


def update_transaction(transactions, identifier):

    transaction = get_transaction(transactions, identifier)
    if not transaction:
        return
    transaction_date = get_date("Enter transaction date in YYYY-MM-DD: ")
    transaction.transaction_date = transaction_date
    amount = get_float("Enter amount: ")
    transaction.amount = amount
    category = get_input("Enter category: ")
    transaction.category = category
    description = get_input("Enter description: ")
    transaction.description = description
    print("Transaction is updated")


def delete_transaction(transactions, identifier):
    transaction = get_transaction(transactions, identifier)
    if not transaction:
        return
    transactions.remove(transaction)
    print("Transaction is deleted")


def save_transactions(transactions, filename):
    try:
        with open(filename, "w", newline="", encoding="utf-8") as csvfile:
            writer = csv.writer(csvfile)
            writer.writerow((
                "identifier",
                "transaction_date",
                "amount", "category",
                "description"
            ))
            for transaction in transactions:
                writer.writerow([
                    transaction.identifier,
                    transaction.transaction_date,
                    transaction.amount,
                    transaction.category,
                    transaction.description
                ])
            print("Transactions are saved")
    except Exception as e:
        print(e)


def main():

    print("Welcome to Expense Manager")
    transactions = []

    while True:

        print("1. View transactions")
        print("2. Add transaction")
        print("3. Update transaction")
        print("4. Delete transaction")
        print("5. Save transactions")
        print("6. Exit")

        action = input("What do you want to do? Just enter the number: ")

        if action == "1":
            view_transaction(transactions)

        elif action == "2":
            add_transaction(transactions)

        elif action == "3":
            identifier = input("Enter transaction identifier: ")
            update_transaction(transactions, identifier)

        elif action == "4":
            identifier = input("Enter transaction identifier: ")
            delete_transaction(transactions, identifier)

        elif action == "5":
            save_transactions(transactions, "data.csv")

        elif action == "6":
            break

        else:
            print("Invalid action")


if __name__ == "__main__":
    main()
