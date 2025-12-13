"""Expense Manager Application.

This program is meant to help keep track of money coming in and going
out. It provides a menu-driven command‑line interface to perform crud
operations and data analysis on transactions.

Each transaction has basic details: when it happened, how much it was
for, what category it belongs to (like groceries, salary,
transportation), and a short description. Program supports creating,
updating, deleting, and viewing them in table. The program stores these
transactions in both CSV and JSON files, lets you look at them in different
ways, and shows summaries like monthly reports and category breakdowns.

The program is built around a ``Transaction`` class, which is a way of
keeping all the details of one financial entry together. The program
can turn these transactions into dictionaries for saving to a JSON file, and it
can turn them back into objects when loading them again.
"""
# =============================================================================)
# =========================Expense Manager Application=========================
# =============================================================================

# ==================================Imports====================================
from uuid import uuid4
from datetime import date
from csv import writer, reader, Error
from json import JSONDecodeError, dump, loads


# ==================================Class=====================================
class Transaction:
    """Class to represent a financial transaction"""
    def __init__(self, identifier, t_date, amount, category, description):
        """Initialize a Transaction object with given details
        Args:
            identifier (str): Unique identifier for the transaction
            t_date (date): Date of the transaction
            amount (float): Amount of the transaction (positive for income,
                            negative for expense)
            category (str): Category of the transaction
            description (str): Description of the transaction
        """
        # Each transaction is stored as an object with its own details
        self.identifier = identifier
        self.t_date = t_date
        self.amount = amount
        self.category = category
        self.description = description

    def to_dict(self):
        """Convert the transaction from class object into a dictionary

        Converted dictionary will have the transaction's identifier,
        ISO‑formatted transaction date, amount, category, description.
        If any attribute is missing or invalid, an error message is printed.

        Returns:
            dict: Dictionary form of transaction object
        """
        # I want to use it when saving to JSON file
        try:
            return {
                "identifier": self.identifier,
                "t_date": self.t_date.isoformat(),
                "amount": self.amount,
                "category": self.category,
                "description": self.description
            }
        except (AttributeError, TypeError, ValueError):
            print("Failed to convert transaction to dictionary")

    @staticmethod  # That helps function to work without self
    def from_dict(t):
        """Convert the transaction from dictionary into class object

        The dictionary must have all the keys: "identifier",
        "t_date", "amount", "category", and "description".
        The transaction date must be an ISO‑formatted string.

        Args:
            t (dict): Dictionary form of transaction

        Returns:
            Transaction: Transaction object from the dictionary form

        Raises:
            ValueError: If the dictionary is missing required keys or has
                        invalid data
        """
        # I want to use it when fetching from JSON file
        try:
            return Transaction(
                    identifier=t["identifier"],
                    t_date=date.fromisoformat(t["t_date"]),
                    amount=float(t["amount"]),
                    category=t["category"],
                    description=t["description"]
                )
        except KeyError:
            raise ValueError("Dictionary is missing required keys")
        except Exception:
            raise ValueError("Invalid data in dictionary")


# ===========================Additional Functions=============================`
def unique_identifier():
    """Return an 8‑character hexadecimal unique identifier

    Identifier is generated using uuid4 value. Hexadecimal format takes away
    its hyphens, and the first 8 characters are converted to string.

    Returns:
        str: short, unique identifier
    """

    # I want to use it when updating, deleting transactions
    return str(uuid4().hex[:8])  # 8 characters are enough for low collision
    # probability and short enough to use easily. Storing it in string format
    # instead of uuid makes it easier to compare with user input.


def remove_blank(instruction):
    """Get an input and remove whitespace from both ends

    Ask the user to input value with the instruction given, and
    input is returned with blank space deleted from both ends.
    If user types EOF or interrupts, function returns "q".

    Args:
        instruction (str): Instruction message for user input

    Returns:
        str: input without whitespace
    """

    # I want to avoid whitespace confusion when getting input
    try:
        return input(instruction).strip()
    except (EOFError, KeyboardInterrupt):
        return "q"  # I treat it like typing q to stop


def get_input(instruction):
    """Make the user write something

    Ask the user to write something in a loop until user does and
    user remove_blank so cannot be fooled with blank input.
    Typing q will halt the process and returns None,
    otherwise the input is returned

    Args:
        instruction (str): Instruction message for user input

    Returns:
        str | None: Trimmed user input or None when user aborts
    """
    # I want to prevent any TypeError, ValueError by getting valid input each
    # time so it never stores empty nothing
    while True:
        user_input = remove_blank(instruction)
        if user_input == "q":
            print("Abort")
            # User can always stop everything by this feature
            return None
        if user_input:
            return user_input
        print("You must write something")


def get_float(instruction):
    """Make the user enter valid float convertable number

    Ask the user to write float convertable number in a loop until user
    enters either floating point number or integer. If user enters special
    float values function refuses to engage. Typing q will halt the
    process and returns None. Input is converted to float. If conversion
    fails, user is asked again.

    Args:
        instruction (str): Instruction message for user input

    Returns:
        float | None: Converted float or None when user aborts
    """
    banned = {"inf", "-inf", "+inf",
              "infinity", "-infinity", "+infinity",
              "nan", "-nan", "+nan"}
    # Stops any funky business with special float values shenanigans

    while True:
        user_input = get_input(instruction)
        if user_input is None:
            return None

        if user_input:

            if user_input.strip().lower() in banned:
                print("Nice try, but that's not a number")
                continue

            try:
                return float(user_input)
            except ValueError:
                print("Enter a valid number. For example: 37.19")


def convert_date(user_input):
    """Convert ISO style date string into date object

    Input must be string and in YYYY-MM-DD.
    Date object is generated from that input

    Args:
        user_input (str): A date string in "YYYY-MM-DD" fashion

    Returns:
        date: date object generated from user input
    """
    return date.fromisoformat(user_input)


def get_date(instruction):
    """Make user enter valid ISO style date string

    Ask the user to write date string in a loop until user convert date
    function doesn't fail. Typing q will halt the process and returns None.
    Input is converted to date object and checked to not be in future or
    before year 2000. If checks fail, user is asked again. Otherwise,
    date object is returned.

    Args:
        instruction (str): Instruction message for user input

    Returns:
        date | None: date object generated from user input or
        None when user aborts
    """
    while True:
        user_input = get_input(instruction)
        if user_input is None:
            return None
        try:
            if convert_date(user_input) > date.today():
                print("Date cannot be in the future")
                continue
                # Avoids getting future dates which do not make sense
            if convert_date(user_input) < date(2000, 1, 1):
                print("Date cannot be before year 2000")
                continue
                # Avoids getting too old dates. 2000 is bold choice, but
                # I had to cut off at some point.
            return convert_date(user_input)
        except ValueError:
            print("Enter a valid date in the format YYYY-MM-DD")
            # I need this specific format so that I can use fromisoformat


# ======================Create, Read, Update, Delete===========================
def add_transaction(transactions):
    """Add new transaction to transactions list

    Ask the user to write each attribute. Generate new transaction object
    with all entered details and append transactions list. Typing q will
    halt the process and prevents adding anything to transactions list

    Args:
        transactions (list): List of existing Transaction objects
    """
    print("Enter details")
    instruction = ("Enter amount (positive for income, negative for expense "
                   "e.g. 100 for salary and -100 for shopping): ")
    # That is one of the pillars of my analysis toolbox
    attributes = {
        "t_date": (get_date, "Enter date in YYYY-MM-DD: "),
        "amount": (get_float, instruction),
        "category": (get_input, "Enter category: "),
        "description": (get_input, "Enter description: ")
    }
    # Dictionary maps attribute names to (function, prompt) pairs
    # That way I can use loop instead of repeated code

    parameters = {}
    for attribute, (function, instruction) in attributes.items():
        value = function(instruction)
        if value is None:
            return
        parameters[attribute] = value

    transaction = Transaction(
        unique_identifier(),
        parameters["t_date"],
        parameters["amount"],
        parameters["category"],
        parameters["description"]
    )
    transactions.append(transaction)
    save_csv(transactions, "transactions.csv")
    save_json(transactions, "transactions.json")
    print("Transaction is added")


def get_transaction(transactions, identifier):
    """Extract transaction object from transactions list

    Transactions in Transactions list is checked one-by-one in linear fashion
    against given identifier. When found, transaction is returned. Otherwise,
    message is printed and None is returned.

    Args:
        transactions (list): List of existing Transaction objects
        identifier (str): Unique identifier of the transaction to find

    Returns:
        Transaction | None: Matching transaction, or None not found
    """

    # Gets the transaction for update and delete functions
    for transaction in transactions:
        if transaction.identifier == identifier:
            return transaction
    print("Transaction is not found")
    return None


def confirmation():
    """Ask the user for confirmation to proceed

    User is asked to confirm by entering y or n. If user enters y,
    function returns True. If user enters n, function returns False.
    Any other input will prompt the user again.

    Returns:
        bool: True if user confirms, False otherwise
    """

    # Prevents accidental updates or deletions
    while True:
        instruction = "Action cannot be undone. Still Proceed? (Y/N): "
        user_input = remove_blank(instruction).upper()  # accepts any case
        if user_input == "Y":
            return True
        elif user_input == "N":
            return False
        else:
            print("Please enter 'Y' for yes or 'N' for no.")


def update_transaction(transactions, identifier):

    """ Update details existing transaction in transactions list
    Function asks the user to enter identifier of the transaction to be
    updated. If found, user is asked to enter new details one-by-one. User
    can press Enter to leave detail as it is, type q at any point to quit.
    After all details are entered, the transaction is saved with new details.

    Args:
        transactions (list): List of existing Transaction objects
        identifier (str): Unique identifier of the transaction to update
    """
    transaction = get_transaction(transactions, identifier)
    if not transaction:
        return
    print("Press Enter to leave detail as it is")

    banned = {
        "inf", "-inf", "+inf",
        "infinity", "-infinity", "+infinity",
        "nan", "-nan", "+nan"
    }

    temp = {}  # Temporary storage for new values until confirmed

    # I could not find a way to use my own get_input, get_date, get_float
    # in a bug-free way, I also could not find way to use loop without bugs,
    # so I had to resort to the most basic approach possible
    while True:
        user_input = remove_blank("Enter date in YYYY-MM-DD: ")

        if user_input == "":
            break
        if user_input == "q":
            print("Abort")
            return

        try:
            new_date = date.fromisoformat(user_input)
            if new_date > date.today():
                print("Date cannot be in the future")
                continue
            if new_date < date(2000, 1, 1):
                print("Date cannot be before year 2000")
                continue

            temp["t_date"] = new_date
            break

        except ValueError:
            print("Enter a valid date in YYYY-MM-DD format")
    while True:
        user_input = remove_blank("Enter amount: ")

        if user_input == "":
            break
        if user_input == "q":
            print("Abort")
            return

        if user_input.lower() in banned:
            print("Nice try, but that's not a number")
            continue

        try:
            temp["amount"] = float(user_input)
            break
        except ValueError:
            print("Enter a valid number")
    while True:
        user_input = remove_blank("Enter category: ")

        if user_input == "":
            break
        if user_input == "q":
            print("Abort")
            return

        temp["category"] = user_input
        break
    while True:
        user_input = remove_blank("Enter description: ")

        if user_input == "":
            break
        if user_input == "q":
            print("Abort")
            return

        temp["description"] = user_input
        break

        # ---- CONFIRM ----
    if not confirmation():
        print("Update is cancelled")
        return

    for attr, value in temp.items():
        setattr(transaction, attr, value)

    save_csv(transactions, "transactions.csv")
    save_json(transactions, "transactions.json")
    print("Transaction is updated")


def delete_transaction(transactions, identifier):
    """Delete existing transaction from transactions list

    Function asks the user to enter identifier of the transaction to be
    deleted. It uses get_transaction function to find. If found, transaction
    is removed from transactions list. Updated list is then saved to CSV and
    JSON files. If not found, it prints a message and exits.

    Args:
        transactions (list): List of existing Transaction objects
        identifier (str): Unique identifier of the transaction to delete
    """
    transaction = get_transaction(transactions, identifier)
    if not transaction:
        return

    confirm = confirmation()
    if confirm:
        transactions.remove(transaction)
        save_csv(transactions, "transactions.csv")
        save_json(transactions, "transactions.json")
        print("Transaction is deleted")
    else:
        print("Deletion is cancelled")
        return


def view_transactions(transactions, sort=True):
    """" Display all transactions in a formatted table

    If transactions list is empty is prints a message and exits.
    Otherwise, Functions prints header row followed by each transaction's
    details. Function prints all transactions details in a tabular format.
    If sort is True, it sorts transactions by date in descending order. If
    sort is False, it displays transactions in their original order.

    Args:
        transactions (list): List of existing Transaction objects
        sort (bool): Whether to sort transactions by date in descending order
    """
    if not transactions:
        print("There are no transactions")
        return
    print(
        f"{'Identifier':12} | ",
        f"{'Date':12}| ",
        f"{'Amount':12}| ",
        f"{'Category':12}| ",
        f"{'Description'}")
    # f string and numbers help to align the table properly
    print("="*79)

    if sort:
        ordered = sorted(
            transactions, key=lambda t: t.t_date, reverse=True)
    # Making them appear in chronological order by default

    else:
        ordered = transactions
    for transaction in ordered:
        print(
            f"{transaction.identifier:12} | "
            f"{transaction.t_date.isoformat():12} | "
            f"{transaction.amount:12} | "
            f"{transaction.category:12} | "
            f"{transaction.description}"
        )


# ==============================Files=============================================
def save_csv(transactions, filename):
    """Save transactions list into CSV file
    
    Function opens ️CSV file in write mode so deletes the stored data. Then
    first writes the header row, and after that writes all transactions in
    transactions list into CSV file. Each transaction is expected to have
    every detail filled correctly. If file cannot be written, file path is a
    directory or csv specific error occurs, message is printed.
    
    Args:
        transactions (list): List of existing Transaction objects
        filename (str): Name of the CSV file to save transactions
    """
    try:
        with open(filename, "w", newline="", encoding="utf-8") as csvfile:
            pen = writer(csvfile)
            pen.writerow((
                "identifier",
                "t_date",
                "amount",
                "category",
                "description"
            ))
            for transaction in transactions:
                pen.writerow([
                    transaction.identifier,
                    transaction.t_date.isoformat(),
                    transaction.amount,
                    transaction.category,
                    transaction.description
                ])
    except PermissionError:
        print("Permission denied: Unable to write to the CSV file.")
    except IsADirectoryError:
        print("Invalid file path: Expected a file but found a directory.")
    except Error:
        print("An unexpected error occurred while writing to the CSV file.")


def save_json(transactions, filename):
    """Save transactions list into JSON file

    Function opens JSON file in write mode so deletes the stored data. Then
    writes all transactions in transactions list into JSON file as list of
    dictionaries. Each transaction is converted to a dictionary before being
    written and expected to have every detail filled correctly. If file cannot
    be written or file path is a directory message is printed.

    Args:
        transactions (list): List of existing Transaction objects
        filename (str): Name of the JSON file to save transactions
    """
    try:
        with open(filename, "w", encoding="utf-8") as jsonfile:
            dump(
                [transaction.to_dict() for transaction in transactions],
                jsonfile,
                indent=7  # pure choice of taste
            )
    except PermissionError:
        print("Permission denied: Unable to write to the JSON file.")
    except IsADirectoryError:
        print("Invalid file path: Expected a file but found a directory.")


def fetch_csv(filename):
    """Fetch transactions from CSV file

    Function opens CSV file in read mode and reads all transactions
    one-by-one. First line is skipped as it is header row. Each transaction
    is converted to Transaction object and appended to transactions list.
    If any row is corrupted, message is printed and row is skipped.
    If the file does not exist, file cannot be read, file path is a
    directory, message is printed and an empty list is returned.

    Args:
        filename (str): Name of the CSV file to fetch transactions from

    Returns:
        list: List of Transaction objects if file is found and read with
        success, otherwise empty list
    """
    try:
        with open(filename, "r", encoding="utf-8") as csvfile:
            line = reader(csvfile)
            next(line, None)
            transactions = []
            for row in line:
                try:
                    transactions.append(Transaction(
                        row[0],
                        date.fromisoformat(row[1]),
                        float(row[2]),
                        row[3],
                        row[4]
                    ))
                    # I want to try converting each row one-by-one to tolerate
                    # problematic rows
                except (ValueError, IndexError, TypeError):
                    print("Corrupted row in CSV file, skipping...")
            return transactions
    except FileNotFoundError:
        print("File is not found")
        return []
    except PermissionError:
        print("Permission denied: Unable to read the CSV file.")
        return []
    except IsADirectoryError:
        print("Invalid file path: Expected a file but found a directory.")
        return []


def fetch_json(filename):
    """Fetch transactions from JSON file

    Function opens JSON file in read mode and reads all transactions
    one-by-one. Each transaction is converted to Transaction object using its
    dictionary form and appended to transactions list. If the file is empty,
    corrupted or does not exist, file path is directory, it does not
    have read access, message is printed and an empty list is
    returned.

    Args:
        filename (str): Name of the JSON file to fetch transactions from

    Returns:
        list: List of Transaction objects if file is found and read with
        success, otherwise empty list
    """

    try:
        with open(filename, "r", encoding="utf-8") as jsonfile:
            file = jsonfile.read().strip()
            if not file:
                print("JSON file is empty")
                return []

            transactions = []
            for transaction in loads(file):
                try:
                    transactions.append(Transaction.from_dict(transaction))
                    # I want to try converting each transaction one-by-one to
                    # tolerate problematic entries
                except (ValueError, TypeError, KeyError):
                    print("Corrupted entry in JSON file, skipping...")
            return transactions
    except FileNotFoundError:
        print("JSON file is not found")
        return []
    except PermissionError:
        print("Permission denied: Unable to read the JSON file.")
        return []
    except IsADirectoryError:
        print("Invalid file path: Expected a file but found a directory.")
        return []
    except JSONDecodeError:
        print("JSON file is corrupted")
        # Useful if the file is manually edited and has syntax errors e.g. []
        # is missing in empty JSON file
        return []


# ===============================Features======================================
def income_expense(transactions):
    """Separate transactions into income and expense lists

    Function iterates through transactions list and checks each transaction's
    amount. If amount is positive, transaction is appended to income list.
    If amount is negative or zero, transaction is appended to expense list.
    Finally, both lists are returned.

    Args:
        transactions (list): List of existing Transaction objects

    Returns:
        tuple: A tuple containing two lists - income and expense
    """

    # I want income and expenses separately for my analysis functions
    income = []
    expense = []
    for transaction in transactions:
        if transaction.amount > 0:
            income.append(transaction)
        else:
            expense.append(transaction)

    return income, expense


def category_breakdown(transactions, total):
    """Display category breakdown of transactions

    Function calculates the total amount for each category in transactions
    list. It first collects all unique categories, then calculates the
    total amounts for each category. If no categories exist, it prints a
    message and returns. Otherwise, it prints a formatted table showing each
    category, its total amount, percentage of the total, and a visual bar
    representation.

    Args:
        transactions (list): List of existing Transaction objects
        total (float): Total amount of all transactions
    """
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
    sorted_breakdown = sorted(breakdown.items(), key=lambda x: x[1])
    for category, amount in sorted_breakdown:
        percentage = 0
        if total:
            percentage = round(amount/total * 100, 2)
        line = "█" * round(percentage)
        print(f"{category:12} | {amount:12} | {percentage:12} % | {line}")
    print("\n")  # Extra line for better readability

    return None


def monthly_report(transactions):
    """Generate monthly report of income, expense, and net amount

    Function separates transactions into income and expense lists. It then
    calculates the total income and expense for the current month and year.
    It prints the total income, expense, and net amount (income + expense).
    Additionally, it provides a category breakdown for both income and expense.

    Args:
        transactions (list): List of existing Transaction objects
    """

    incomes, expenses = income_expense(transactions)

    income = 0
    expense = 0

    for transaction in incomes:
        if (
                transaction.t_date.month == date.today().month and
                transaction.t_date.year == date.today().year
        ):
            income += transaction.amount
    for transaction in expenses:
        if (
                transaction.t_date.month == date.today().month and
                transaction.t_date.year == date.today().year
        ):
            expense += transaction.amount

    print(f"Income: {income}")
    category_breakdown(incomes, income)
    print(f"Expense: {expense}")
    category_breakdown(expenses, expense)
    print(f"Net: {income + expense}")  # expenses are saved as negative values


def filter_category(category, transactions):
    """Filter transactions by category and display them

    Function iterates through transactions list and checks each transaction's
    category. If it matches the given category (case-insensitive), the
    transaction is appended to a new list. Finally, the filtered transactions
    are displayed using view_transactions function.

    Args:
        category (str): Category to filter transactions by
        transactions (list): List of existing Transaction objects
    """
    ls = []
    for transaction in transactions:
        if transaction.category.upper() == category.upper():  #
            # case-insensitive
            ls.append(transaction)
    view_transactions(ls)


def filter_description(description, transactions):
    """Filter transactions by description and display them

    Function iterates through transactions list and checks each transaction's
    description. If it includes the given description (case-insensitive), the
    transaction is appended to a new list. Finally, the filtered transactions
    are displayed using view_transactions function.

    Args:
        description (str): Description to filter transactions by
        transactions (list): List of existing Transaction objects
    """
    ls = []
    for transaction in transactions:
        if description.upper() in transaction.description.upper():
            # makes it case-insensitive
            ls.append(transaction)
    view_transactions(ls)


def sort_transactions(transactions):
    """Sort transactions into income and expense lists and display them

    Function separates transactions into income and expense lists. It then
    sorts the income list in descending order based on amount and the expense
    list in ascending order based on amount. Finally, it displays both sorted
    lists in table using view_transactions function.

    Args:
        transactions (list): List of existing Transaction objects
    """
    incomes, expenses = income_expense(transactions)
    print("Incomes:")
    ls_incomes = sorted(incomes, key=lambda t: t.amount, reverse=True)
    # Higher incomes first
    view_transactions(ls_incomes, sort=False)
    print("\nExpenses:")  # \n to separate Income from Expense
    ls_expenses = sorted(expenses, key=lambda t: t.amount)
    # Higher expenses first
    view_transactions(ls_expenses, sort=False)


# =================================Main========================================
def main():
    """Main function to run the Expense Manager application

    Function initializes the Expense Manager application. It tries to load
    transactions from JSON first and from CSV if JSON fails or has no entry.
    If transactions are found, it informs the user about the source file.  If
    no transactions are found, it notifies the user. Then, it starts an
    interactive loop that presents a menu of choices to the user, allowing
    them to add, update, delete, view transactions, generate
    monthly reports, filter by category, sort by amount, or exit the program.
    It only stops if user chooses to exit.
    """

    print("="*79)
    print("Expense Manager")
    transactions = fetch_json("transactions.json")
    if transactions:
        print("Transactions are fetched from JSON file")
    else:
        transactions = fetch_csv("transactions.csv")
        if transactions:
            print("Transactions are fetched from CSV file")
        else:
            print("There are no transactions")

    while True:

        print("\n1. Add transaction")  # \n to separate from previous output
        print("2. Update transaction")
        print("3. Delete transaction")
        print("4. View transactions")
        print("5. Monthly report")
        print("6. Filter by category")
        print("7. Filter by description")
        print("8. Filter by both category and description")
        print("9. Sort by amount")
        print("10. Exit")

        action = get_input("What do you want to do? Just enter the number: ")
        print("")

        if action == "1":

            print("You can always abort by typing q \n")
            add_transaction(transactions)

        elif action == "2":
            print("You can always abort by typing q \n")
            identifier = get_input("Enter transaction identifier: ")
            if identifier is None:
                # skips and does not engage with function
                continue
            update_transaction(transactions, identifier)

        elif action == "3":
            print("You can always abort by typing q \n")
            identifier = get_input("Enter transaction identifier: ")
            if identifier is None:
                # skips and does not engage with function
                continue
            delete_transaction(transactions, identifier)

        elif action == "4":
            view_transactions(transactions)

        elif action == "5":
            monthly_report(transactions)

        elif action == "6":
            print("You can always abort by typing q \n")
            category = get_input("Enter transaction category: ")
            if category is None:
                # skips and does not engage with function
                continue
            filter_category(category, transactions)

        elif action == "7":
            print("You can always abort by typing q \n")
            instruction = "Write something that was in description: "
            description = get_input(instruction)
            if description is None:
                # skips and does not engage with function
                continue
            filter_description(description, transactions)

        elif action == "8":
            print("You can always abort by typing q \n")
            category = get_input("Enter transaction category: ")
            if category is None:
                # skips and does not engage with function
                continue
            instruction = "Write something that was in description: "
            description = get_input(instruction)
            if description is None:
                # skips and does not engage with function
                continue
            ls = []

            for transaction in transactions:
                i = (transaction.category.upper() == category.upper())
                # case-insensitive check to match category
                j = (description.upper() in transaction.description.upper())
                # case-insensitive check to search in description
                if i and j:
                    ls.append(transaction)
            view_transactions(ls)

        elif action == "9":
            sort_transactions(transactions)

        elif action == "10" or action is None:
            save_json(transactions, "transactions.json")
            save_csv(transactions, "transactions.csv")
            print("Thank you for your time")
            break
        else:
            print("Invalid action")


if __name__ == "__main__":
    main()

# ================================End=========================================
