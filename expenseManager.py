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
    return str(uuid4().hex[:8])


def remove_blank(instruction):
    return input(instruction).strip()


def get_input(instruction):
    while True:
        user_input = remove_blank(instruction)
        if user_input == "q":
            print("Abort")
            return None
        if user_input:
            return user_input
        print("You must write something")


def get_float(instruction):
    while True:
        user_input = get_input(instruction)
        if user_input is None:
            return None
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
        if user_input is None:
            return None
        try:
            return convert_date(user_input)
        except ValueError:
            print("Enter a valid date in the format YYYY-MM-DD")


def add_transaction(transactions):

    print("Enter details")
    attributes = {
        "transaction_date": (get_date, "Enter date in YYYY-MM-DD: "),
        "amount": (get_float, "Enter amount: "),
        "category": (get_input, "Enter category: "),
        "description": (get_input, "Enter description: ")
    }

    parameters = {}
    for attribute, (function, instruction) in attributes.items():
        value = function(instruction)
        if value is None:
            return
        parameters[attribute] = value

    transaction = Transaction(
        unique_identifier(),
        parameters["transaction_date"],
        parameters["amount"],
        parameters["category"],
        parameters["description"]
    )
    transactions.append(transaction)
    print("Transaction is added")


def get_transaction(transactions, identifier):
    for transaction in transactions:
        if transaction.identifier == identifier:
            return transaction
    print("Transaction is not found")
    return None


def update_transaction(transactions, identifier):

    transaction = get_transaction(transactions, identifier)
    if not transaction:
        return
    print("Press Enter to leave detail as it is")

    attributes = {
        "transaction_date": (convert_date, "Enter date in YYYY-MM-DD: "),
        "amount": (float, "Enter amount: "),
        "category": (str, "Enter category: "),
        "description": (str, "Enter description: ")
    }

    for attribute, (function, instruction) in attributes.items():
        while True:
            user_input = remove_blank(instruction)
            if not user_input:
                break
            if user_input == "q":
                return
            try:
                value = function(user_input)
                setattr(transaction, attribute, value)
                break
            except ValueError:
                print("Invalid input, try again.")


def delete_transaction(transactions, identifier):
    transaction = get_transaction(transactions, identifier)
    if not transaction:
        return
    transactions.remove(transaction)
    print("Transaction is deleted")


def view_transactions(transactions, sort=True):
    if not transactions:
        print("There are no transactions")
        return
    print(
          f"{"Identifier":12} | ",
          f"{"Date":12}| ",
          f"{"Amount":12}| ",
          f"{"Category":12}| ",
          f"{"Description"}"
    )
    print("="*79)

    if sort:
        ordered = sorted(
            transactions, key=lambda item: item.transaction_date, reverse=True)
    else:
        ordered = transactions
    for transaction in ordered:
        print(
            f"{transaction.identifier:12} | "
            f"{transaction.transaction_date.isoformat():12} | "
            f"{transaction.amount:12} | "
            f"{transaction.category:12} | "
            f"{transaction.description}"
        )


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
                    transaction.transaction_date.isoformat(),
                    transaction.amount,
                    transaction.category,
                    transaction.description
                ])
    except Exception as e:
        print(e)


def save_json(transactions, filename):
    try:
        with open(filename, "w", encoding="utf-8") as jsonfile:
            json.dump(
                [transaction.to_dict() for transaction in transactions],
                jsonfile,
                indent=4
            )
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


def income_expense(transactions):
    income = []
    expense = []
    for transaction in transactions:
        if transaction.amount > 0:
            income.append(transaction)
        else:
            expense.append(transaction)

    return income, expense


def category_breakdown(transactions, total):
    categories = set()
    for transaction in transactions:
        categories.add(transaction.category)
    if not categories:
        print("There are no categories")
        return None
    breakdown = {category: 0 for category in categories}
    for transaction in transactions:
        if transaction.category in categories:
            breakdown[transaction.category] += transaction.amount

    print("Category breakdown")
    print("="*79)
    for category, amount in breakdown.items():
        percentage = 0
        if total:
            percentage = round(amount/total * 100, 2)
        line = "█" * round(percentage)
        print(f"{category:12} | {amount:12} | {percentage:12} % | {line}")
    print("\n")

    return None


def monthly_report(transactions):

    incomes, expenses = income_expense(transactions)

    income = 0
    expense = 0

    for transaction in incomes:
        if (
                transaction.transaction_date.month == date.today().month and
                transaction.transaction_date.year == date.today().year
        ):
            income += transaction.amount
    for transaction in expenses:
        if (
                transaction.transaction_date.month == date.today().month and
                transaction.transaction_date.year == date.today().year
        ):
            expense += transaction.amount

    print(f"Income: {income}")
    category_breakdown(incomes, income)
    print(f"Expense: {expense}")
    category_breakdown(expenses, expense)
    print(f"Net: {income + expense}")


def filter_transactions(category, transactions):
    ls = []
    for transaction in transactions:
        if transaction.category.upper() == category.upper():
            ls.append(transaction)
    view_transactions(ls)


def sort_transactions(transactions):
    incomes, expenses = income_expense(transactions)
    print("Incomes:")
    ls_incomes = sorted(incomes, key=lambda item: item.amount, reverse=True)
    view_transactions(ls_incomes, sort=False)
    print("\nExpenses:")
    ls_expenses = sorted(expenses, key=lambda item: item.amount)
    view_transactions(ls_expenses, sort=False)


def main():

    print("="*79)
    print("Expense Manager")
    transactions = fetch_json("transactions.json")
    if not transactions:
        transactions = fetch_csv("transactions.csv")
    if not transactions:
        print("There are no transactions")
    else:
        print("Transactions are fetched")

    while True:

        print("\n1. Add transaction")
        print("2. Update transaction")
        print("3. Delete transaction")
        print("4. View transactions")
        print("5. Monthly report")
        print("6. Filter by category")
        print("7. Sort by amount")
        print("8. Exit")

        action = get_input("What do you want to do? Just enter the number: ")
        print("")

        if action == "1":
            add_transaction(transactions)
            save_csv(transactions, "transactions.csv")
            save_json(transactions, "transactions.json")

        elif action == "2":
            identifier = get_input("Enter transaction identifier: ")
            update_transaction(transactions, identifier)
            save_csv(transactions, "transactions.csv")
            save_json(transactions, "transactions.json")

        elif action == "3":
            identifier = get_input("Enter transaction identifier: ")
            delete_transaction(transactions, identifier)
            save_csv(transactions, "transactions.csv")
            save_json(transactions, "transactions.json")

        elif action == "4":
            view_transactions(transactions)

        elif action == "5":
            monthly_report(transactions)

        elif action == "6":
            category = get_input("Enter transaction category: ")
            if category is None:
                continue
            filter_transactions(category, transactions)

        elif action == "7":
            sort_transactions(transactions)

        elif action == "8":
            print("Thank you for your time")
            break

        else:
            print("Invalid action")


if __name__ == "__main__":
    main()
