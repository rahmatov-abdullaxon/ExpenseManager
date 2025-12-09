import csv
import json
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

    def to_dict(self):
        return {
            "identifier": self.identifier,
            "transaction_date": self.transaction_date.isoformat(),
            "amount": self.amount,
            "category": self.category,
            "description": self.description
        }

    @staticmethod
    def from_dict(transaction):
        return Transaction(
            identifier=transaction["identifier"],
            transaction_date=date.fromisoformat(transaction["transaction_date"]),
            amount=float(transaction["amount"]),
            category=transaction["category"],
            description=transaction["description"]
        )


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


def view_transactions(transactions):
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


def save_csv(transactions, filename):
    try:
        with open(filename, "w", newline="", encoding="utf-8") as csvfile:
            writer = csv.writer(csvfile)
            writer.writerow((
                "identifier",
                "transaction_date",
                "amount",
                "category",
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
            print("Transactions are saved to csv")
    except Exception as e:
        print(e)


def save_json(transactions, filename):
    try:
        with open(filename, "w", encoding="utf-8") as jsonfile:
            json.dump([
                transaction.to_dict() for transaction in transactions],
                jsonfile,
                indent=4
            )
            print("Transactions are saved to json")
    except Exception as e:
        print(e)


def fetch_csv(filename):
    try:
        with open(filename, "r", encoding="utf-8") as csvfile:
            reader = csv.reader(csvfile)
            next(reader, None)
            transactions = []
            for row in reader:
                transactions.append(Transaction(
                    row[0],
                    date.fromisoformat(row[1]),
                    float(row[2]),
                    row[3],
                    row[4]
                ))
            return transactions
    except FileNotFoundError:
        print("File is not found")
        return []


def fetch_json(filename):
    try:
        with open(filename, "r", encoding="utf-8") as jsonfile:
            transactions = []
            for transaction in json.load(jsonfile):
                transactions.append(Transaction.from_dict(transaction))
            return transactions
    except FileNotFoundError:
        print("File is not found")
        return []


def main():

    print("Welcome to Expense Manager")
    transactions = []

    while True:

        print("1. Add transaction")
        print("2. Update transaction")
        print("3. Delete transaction")
        print("4. View transactions")
        print("5. Save transactions")
        print("6. Fetch transactions")
        print("7. Exit")

        action = get_input("What do you want to do? Just enter the number: ")

        if action == "1":
            add_transaction(transactions)

        elif action == "2":
            identifier = get_input("Enter transaction identifier: ")
            update_transaction(transactions, identifier)

        elif action == "3":
            identifier = get_input("Enter transaction identifier: ")
            delete_transaction(transactions, identifier)

        elif action == "4":

            view_transactions(transactions)

        elif action == "5":
            save_csv(transactions, "transactions.csv")
            save_json(transactions, "transactions.json")

        elif action == "6":
            transactions = fetch_json("transactions.json")
            if not transactions:
                transactions = fetch_csv("transactions.csv")
            if not transactions:
                print("There are no transactions")

        elif action == "7":
            break

        else:
            print("Invalid action")


if __name__ == "__main__":
    main()
